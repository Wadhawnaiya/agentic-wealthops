# Playbook: Commission Reconciliation Agent

> **The headline number:** Mutual fund distributors and corporate insurance agents spend 4–7 days every month matching payouts across 30–44 AMCs or 9+ insurers. This agent parses every statement overnight, catches missed trail & unfair clawbacks, and prepares dispute drafts by 9:00 AM.

---

## The Problem

Distributors earn revenue from dozens of product manufacturers, and **every single one sends payouts differently**:

| Ecosystem | Sources | File Chaos | Common Leaks & Errors |
|---|---|---|---|
| **Mutual Funds** | CAMS, KFintech, 44+ AMCs | PDFs, password-protected Excels, DBF/CSV reverse feeds | Missed B-30/trail slabs, wrong scheme category, unfair exit-load clawbacks, unmapped folios |
| **Insurance** | Up to 9 insurers per line (Life, Health, General) | Portal downloads, GST invoices, Excel annexures | Missing renewal commissions, policy endorsement mismatches, GST TDS variance, PoSP split errors |

**Why it hurts:** Small underpayments (0.05% trail missing on a few crore AUM) silently compound into lakhs of lost revenue every year because ops teams don't have time to reconcile line by line.

---

## Architecture

```
[1. Statement Collector (Monthly / Weekly)]
  - Pull CAMS/KFintech brokerage feeds + AMC/Insurer emails & portals
  - Decrypt PDFs/Excels using vault passwords (never hardcoded)
      |
      v
[2. Multi-Format Parser]
  - Deterministic parsers (pandas/openpyxl) for known CSV/Excel formats
  - Vision/Document LLM for messy PDF tables -> normalized JSON schema
      |
      v
[3. Expected Commission Calculator (100% Deterministic Python/SQL)]
  - Compute expected payout from internal AUM/policy book + rate cards
  - Apply slab rules, trail days, clawback windows, and GST/TDS
      |
      v
[4. Matching & Dispute Detection Engine]
  - Match by Folio/Policy No + Month + Scheme/Plan
  - Flag variance > Rs 100 or > 1%
      |
      v
[5. AI Dispute Analyst + Sub-Broker/PoSP Payout Draft]
  - Classify root cause (rate mismatch, missing folio, clawback error)
  - Draft evidence-backed dispute email to AMC/Insurer RM (human sends)
  - Prepare sub-distributor / PoSP payout sheet for finance maker-checker
```

---

## Deterministic Matching Snippet (Python)

```python
from dataclasses import dataclass

@dataclass
class CommissionRow:
    folio_or_policy: str
    scheme_code: str
    expected_inr: float
    received_inr: float

def detect_variances(rows: list[CommissionRow], abs_tol: float = 50.0, pct_tol: float = 0.01):
    """Identify underpayments or missing payouts before calling an LLM."""
    disputes = []
    for r in rows:
        diff = round(r.expected_inr - r.received_inr, 2)
        pct = abs(diff) / max(r.expected_inr, 1.0)
        if abs(diff) > abs_tol and pct > pct_tol:
            disputes.append({
                "id": r.folio_or_policy,
                "scheme": r.scheme_code,
                "expected_inr": r.expected_inr,
                "received_inr": r.received_inr,
                "shortfall_inr": diff,
                "status": "MISSING_PAYOUT" if r.received_inr == 0 else "RATE_OR_AUM_MISMATCH",
            })
    return disputes
```

---

## Dispute Detection & Resolution Workflow

| Variance Type | How Agent Diagnoses It | Action |
|---|---|---|
| **Missing folio/policy payout** | Active AUM/policy in internal book, `₹0` received | Drafts dispute table with folio, date, investment value, and expected trail |
| **Trail rate lower than rate card** | AUM matches, rate applied is lower than AMC/insurer agreement | Attaches rate-card effective date & slab proof for RM escalation |
| **Wrong clawback** | Redemption occurred *after* clawback window (e.g., >365 days) | Flags wrongful recovery with purchase/redemption timestamps |
| **Sub-distributor / PoSP split** | Computes exact net payout after GST/TDS | Generates Excel + GST summary for finance checker approval |

---

## Guardrails

1. **Never Compute Commission Math in an LLM:** All AUM averages, trail days, GST (18%), and TDS (Section 194H / 194D) must run in deterministic Python/SQL.
2. **Human Approval for Payouts & External Emails:** Finance team approves final sub-broker/PoSP bank payouts via maker-checker; RM/Ops reviews dispute emails before sending to AMCs/insurers.
3. **Rate Card Versioning:** Store historical commission slabs by effective date so backdated reconciliations use the right rate.

---

## ROI Calculation

| Metric | Manual Process | With AI Agent |
|---|---|---|
| Time to reconcile monthly payouts | 4–7 days (3–8 staff) | Overnight batch + 2 hours review |
| Revenue leakage recovered | Often missed (`<20%` disputed) | `95%+` shortfalls caught within 48 hours |
| Payback period | — | **2–3 months** |

---

**Back to:** [README](../README.md) | **Related:** [Commission & Brokerage (MF)](../docs/03-mf-distribution/03-commission-brokerage.md)
