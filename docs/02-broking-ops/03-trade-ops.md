# Chapter 6: Trade Operations Automation

> Order management, T+1 settlement, corporate actions, and reconciliation — keeping market-close chaos calm

## Why Trade Ops Breaks Under Scale

At market close (3:30 PM), a mid-size broker handles tens of thousands of trades across NSE, BSE, and MCX. Under India's **T+1** (and optional **T+0**) settlement cycle, every trade break, short delivery, or corporate action adjustment must be resolved before the next morning's clearing window.

## 1. Order Management Exceptions
While OMS/EMS platforms route standard orders automatically, ops teams still handle exceptions manually:
- **Rejected orders:** Margin insufficiency, freeze-quantity breaches, illiquid scrip ASM/GSM restrictions.
- **Client Code Modification (CCM):** Post-trade UCC corrections within the exchange-permitted window.
- **AI approach:** Event-driven agent reads exchange rejection codes, explains the exact reason to the RM/client in plain English, and flags unauthorized CCM patterns for compliance review.

## 2. Clearing & Settlement (NSCCL / ICCL)
| Step | Manual Effort Today | Agentic AI Approach |
|---|---|---|
| **Obligation verification** | Download NSCCL/ICCL files at 6:30 PM, verify in Excel | Auto-ingest via FTP, deterministic tie-out against back-office |
| **Pay-in / Pay-out** | Compute net bank obligations & initiate transfers | Auto-calculate net fund obligation; prepare payment batch for finance maker-checker |
| **Short delivery & auctions** | Match exchange auction trades manually against failed deliveries | Link auction trades to original delivery failure and compute client penalty |
| **MTF & SLBM** | Track funded positions and stock-lending returns separately | Dedicated deterministic sub-ledger reconciliation with AI exception summaries |

## 3. Three-Way Trade Reconciliation
Every day, ops verifies that **Exchange (`CMTRD`/BSEFTP)** = **Clearing Corp (`NSCCL`/`ICCL`)** = **Back-Office (`Odin`/`NEST`)**.
- Deterministic rules resolve `85–92%` of matches and trivial rounding (`±₹0.05`).
- LLM triage classifies the remaining exceptions (partial fills, CCM, late sync) while enforcing the **₹10L financial gate** and **Position Creation Gate**.
- See the complete code and rollout plan in [Trade Reconciliation Playbook](../../playbooks/trade-reconciliation-agent.md).

## 4. Corporate Actions Processing
When a company announces a dividend, bonus, split, or rights issue:
1. **Email Agent** parses NSE/BSE/CDSL corporate action notices into a structured calendar (ISIN, ex-date, record date, ratio).
2. **Position Engine** identifies affected demat/MTF/pledged holdings deterministically.
3. **Client Comms Agent** sends clear WhatsApp/email updates explaining how the adjustment affects their holdings.

---

**Next:** [Risk and Compliance](04-risk-compliance.md)
