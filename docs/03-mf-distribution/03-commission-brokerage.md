# Chapter 12: MF Commission & Brokerage Reconciliation

> Catching missed trail payouts, clawback errors, and automating sub-distributor splits

## Why Commission Ops Leaks Money

Mutual fund distributors earn **trail commission** (typically `0.3%–1.0%` p.a. of AUM, paid monthly) across 30–44 AMCs. Because every AMC sends statements in different PDF/Excel/DBF formats, most firms only spot-check totals—missing subtle folio omissions or wrongful clawbacks.

## 1. Multi-Format Statement Ingestion
- Pull monthly brokerage feeds from **CAMS WealthServ** and **KFintech** plus AMC email attachments.
- Use deterministic Python (`pandas`, `openpyxl`) for structured feeds and Document AI/LLM table extraction only for unstructured PDF statements.
- Normalize every row into one canonical schema: `(AMC, Folio, ISIN, Scheme, Avg_AUM, Rate_Applied, Gross_Brokerage, GST, TDS, Net_Paid)`.

## 2. Expected vs Actual Matching Engine
Deterministic Python computes expected trail daily/monthly from the firm's internal AUM book and AMC rate cards:
- **Exact match (`±₹50` or `±1%`):** Auto-cleared.
- **Shortfall / Missing folio:** Flagged with exact rupee gap and root cause (`RATE_MISMATCH`, `MISSING_FOLIO`, `CLAWBACK_DISPUTE`, `ARN_TAGGING_ISSUE`).
- **Dispute drafting:** AI drafts a clean email to the AMC relationship manager with the exact folio table attached; Ops approves and sends.

See the full blueprint in [Commission Reconciliation Playbook](../../playbooks/commission-reconciliation-agent.md).

## 3. Sub-Distributor / IFA Payouts & GST
For national distributors managing hundreds of sub-IFAs:
- Compute multi-tier trail splits deterministically.
- Track GST invoicing & Section 194H TDS compliance automatically.
- Provide an IFA self-serve Q&A bot (*"Show my February trail breakdown for HDFC Mid-Cap"*).

---

**Next:** [AMC and RTA Integration](04-amc-rta-integration.md)
