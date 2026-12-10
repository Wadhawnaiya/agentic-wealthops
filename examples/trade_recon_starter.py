"""
Starter Trade Reconciliation Engine (Deterministic First + AI Triage Queue).

Demonstrates the core Agentic WealthOps pattern:
1. Exact trade-number matching between Exchange (NSE CMTRD) and Back-Office.
2. Deterministic exception rules BEFORE invoking any LLM:
   - Price rounding within +/- Rs 0.05
   - Partial fill aggregation by order_number
   - Client Code Modification (CCM) fuzzy match within 2 seconds
3. Non-negotiable guardrails:
   - Financial threshold gate (Rs 10,00,000) -> always escalate to human
   - Position creation gate -> never auto-resolve net-new client positions

Run with zero external dependencies:
    python3 examples/trade_recon_starter.py
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime
from typing import List, Dict, Any

PRICE_TOLERANCE_INR = 0.05
MAX_AUTO_RESOLVE_VALUE_INR = 1_000_000.0  # Rs 10 Lakh hard gate
CCM_TIME_WINDOW_SECONDS = 2


@dataclass
class TradeRecord:
    trade_no: str
    order_no: str
    symbol: str
    side: str  # "BUY" or "SELL"
    qty: int
    price: float
    client_code: str
    trade_time: str  # ISO timestamp e.g. "2026-03-10T14:22:01"

    @property
    def value(self) -> float:
        return round(self.qty * self.price, 2)


def reconcile_trades(
    exchange_trades: List[TradeRecord],
    backoffice_trades: List[TradeRecord],
) -> Dict[str, Any]:
    """Run deterministic 2-way match + safe exception classification."""
    bo_by_trade_no = {t.trade_no: t for t in backoffice_trades}
    matched: List[Dict[str, Any]] = []
    auto_resolved: List[Dict[str, Any]] = []
    human_review_queue: List[Dict[str, Any]] = []
    llm_triage_queue: List[Dict[str, Any]] = []

    matched_bo_nos = set()

    # Pass 1: Direct Trade Number Match
    unmatched_ex: List[TradeRecord] = []
    for ex in exchange_trades:
        bo = bo_by_trade_no.get(ex.trade_no)
        if not bo:
            unmatched_ex.append(ex)
            continue

        matched_bo_nos.add(bo.trade_no)
        price_diff = abs(ex.price - bo.price)
        if ex.qty == bo.qty and ex.client_code == bo.client_code and ex.side == bo.side:
            if price_diff == 0:
                matched.append({"trade_no": ex.trade_no, "status": "EXACT_MATCH"})
            elif price_diff <= PRICE_TOLERANCE_INR and ex.value <= MAX_AUTO_RESOLVE_VALUE_INR:
                auto_resolved.append({
                    "trade_no": ex.trade_no,
                    "reason": "PRICE_ROUNDING_WITHIN_TOLERANCE",
                    "diff_inr": round(price_diff, 4),
                    "confidence": 0.99,
                })
            else:
                human_review_queue.append({
                    "trade_no": ex.trade_no,
                    "reason": "PRICE_OR_VALUE_THRESHOLD_EXCEEDED",
                    "exchange_value": ex.value,
                    "backoffice_value": bo.value,
                })
        else:
            human_review_queue.append({
                "trade_no": ex.trade_no,
                "reason": "TRADE_NO_MATCHED_BUT_FIELDS_DIFFER",
                "exchange": asdict(ex),
                "backoffice": asdict(bo),
            })

    unmatched_bo = [t for t in backoffice_trades if t.trade_no not in matched_bo_nos]

    # Pass 2: Partial Fill Aggregation by Order Number
    ex_by_order: Dict[str, List[TradeRecord]] = {}
    still_unmatched_ex: List[TradeRecord] = []
    for ex in unmatched_ex:
        ex_by_order.setdefault(ex.order_no, []).append(ex)

    bo_by_order: Dict[str, List[TradeRecord]] = {}
    for bo in unmatched_bo:
        bo_by_order.setdefault(bo.order_no, []).append(bo)

    resolved_orders = set()
    for order_no, ex_fills in ex_by_order.items():
        bo_fills = bo_by_order.get(order_no, [])
        if not bo_fills:
            still_unmatched_ex.extend(ex_fills)
            continue

        ex_qty = sum(t.qty for t in ex_fills)
        bo_qty = sum(t.qty for t in bo_fills)
        ex_vwap = sum(t.value for t in ex_fills) / ex_qty
        bo_vwap = sum(t.value for t in bo_fills) / bo_qty
        total_val = sum(t.value for t in ex_fills)

        if ex_qty == bo_qty and abs(ex_vwap - bo_vwap) <= PRICE_TOLERANCE_INR:
            if total_val > MAX_AUTO_RESOLVE_VALUE_INR:
                human_review_queue.append({
                    "order_no": order_no,
                    "reason": "PARTIAL_FILL_EXCEEDS_RS_10L_CAP",
                    "total_value": round(total_val, 2),
                })
            else:
                auto_resolved.append({
                    "order_no": order_no,
                    "reason": "PARTIAL_FILL_AGGREGATION",
                    "fills_count": len(ex_fills),
                    "qty": ex_qty,
                    "confidence": 0.98,
                })
            resolved_orders.add(order_no)
        else:
            still_unmatched_ex.extend(ex_fills)

    remaining_bo = [t for t in unmatched_bo if t.order_no not in resolved_orders]

    # Pass 3: Client Code Modification (CCM) 2-Second Fuzzy Match + Hard Gates
    final_unmatched_bo = list(remaining_bo)
    for ex in still_unmatched_ex:
        ex_dt = datetime.fromisoformat(ex.trade_time)
        candidates = [
            bo for bo in final_unmatched_bo
            if bo.symbol == ex.symbol
            and bo.side == ex.side
            and bo.qty == ex.qty
            and abs(bo.price - ex.price) <= PRICE_TOLERANCE_INR
            and abs((datetime.fromisoformat(bo.trade_time) - ex_dt).total_seconds()) <= CCM_TIME_WINDOW_SECONDS
        ]
        if len(candidates) == 1:
            bo = candidates[0]
            final_unmatched_bo.remove(bo)
            if ex.value > MAX_AUTO_RESOLVE_VALUE_INR:
                human_review_queue.append({
                    "trade_no": ex.trade_no,
                    "reason": "CCM_DETECTED_ABOVE_RS_10L_GATE",
                    "from_ucc": bo.client_code,
                    "to_ucc": ex.client_code,
                    "value": ex.value,
                })
            else:
                auto_resolved.append({
                    "trade_no": ex.trade_no,
                    "reason": "CCM_UNIQUE_2SEC_MATCH",
                    "from_ucc": bo.client_code,
                    "to_ucc": ex.client_code,
                    "confidence": 0.96,
                })
        else:
            # Position Creation Gate: never auto-create missing trade; route to LLM triage + human
            llm_triage_queue.append({
                "trade_no": ex.trade_no,
                "reason": "UNMATCHED_EXCHANGE_TRADE_REQUIRES_CONTEXT",
                "guardrail": "POSITION_CREATION_GATE_ACTIVE",
                "exchange_record": asdict(ex),
            })

    for bo in final_unmatched_bo:
        llm_triage_queue.append({
            "trade_no": bo.trade_no,
            "reason": "UNMATCHED_BACKOFFICE_TRADE",
            "backoffice_record": asdict(bo),
        })

    return {
        "summary": {
            "total_exchange": len(exchange_trades),
            "exact_matched": len(matched),
            "deterministic_auto_resolved": len(auto_resolved),
            "human_review_escalations": len(human_review_queue),
            "llm_triage_queue": len(llm_triage_queue),
        },
        "matched": matched,
        "auto_resolved": auto_resolved,
        "human_review_queue": human_review_queue,
        "llm_triage_queue": llm_triage_queue,
    }


if __name__ == "__main__":
    sample_exchange = [
        TradeRecord("T1001", "O101", "RELIANCE", "BUY", 100, 2850.00, "UCC001", "2026-03-10T10:15:00"),
        TradeRecord("T1002", "O102", "TCS", "SELL", 50, 3910.03, "UCC002", "2026-03-10T11:00:00"),
        TradeRecord("T1003A", "O103", "INFY", "BUY", 40, 1600.00, "UCC003", "2026-03-10T12:05:01"),
        TradeRecord("T1003B", "O103", "INFY", "BUY", 60, 1600.00, "UCC003", "2026-03-10T12:05:02"),
        TradeRecord("T1004", "O104", "HDFCBANK", "BUY", 2000, 1500.00, "UCC009", "2026-03-10T14:10:01"),
        TradeRecord("T1005", "O105", "SBIN", "BUY", 500, 780.00, "UCC010", "2026-03-10T15:25:00"),
    ]
    sample_backoffice = [
        TradeRecord("T1001", "O101", "RELIANCE", "BUY", 100, 2850.00, "UCC001", "2026-03-10T10:15:00"),
        TradeRecord("T1002", "O102", "TCS", "SELL", 50, 3910.00, "UCC002", "2026-03-10T11:00:00"),
        TradeRecord("BO-900", "O103", "INFY", "BUY", 100, 1600.00, "UCC003", "2026-03-10T12:05:02"),
        TradeRecord("T1004-OLD", "O104-BO", "HDFCBANK", "BUY", 2000, 1500.00, "UCC004", "2026-03-10T14:10:02"),
    ]

    report = reconcile_trades(sample_exchange, sample_backoffice)
    print(json.dumps(report, indent=2))
