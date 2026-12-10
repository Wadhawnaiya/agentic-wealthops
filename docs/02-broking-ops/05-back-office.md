# Chapter 8: Back-Office & Finance Operations

> Contract notes, client ledgers, running account settlements, DP operations, and tax compliance

## 1. Contract Note QA & Delivery
SEBI mandates sending accurate contract notes to clients within 24 hours of trade execution.
- **Where automation helps:** While templates generate PDFs, AI QA agents spot anomalies before dispatch (missing brokerage slab, abnormal STT/stamp duty, bounced emails) and automatically trigger backup WhatsApp/SMS delivery logs so proof of dispatch is 100% intact.

## 2. Client Ledger & Bank Reconciliation
Every broker reconciles client bank accounts (pooling, client bank, settlement accounts) against internal client ledgers daily.
- **Deterministic core:** Exact UTR/reference matching in Python/SQL.
- **AI layer:** Matches messy NEFT/IMPS narration strings (`"TRFR FROM SHARMA ENT"` or missing client codes) to the right UCC and queues unallocated credits for maker-checker confirmation.

## 3. Running Account Settlement
Under SEBI rules, unused client funds must be settled quarterly or monthly (first Friday/Saturday cycles).
- **Automated workflow:** Deterministic engine computes net payable considering T+1 obligations, F&O margin retention (`225%` / current exchange norms), and unbilled charges.
- **AI role:** Explains retention breakdowns clearly to clients who ask *"Why wasn't my full balance transferred?"*, reducing support tickets by 60%+.

## 4. Depository Participant (DP) Operations
- **DDPI & e-DIS:** Guides clients through digital **CDSL easi / e-DIS** or **NSDL SPEED-e** flows instead of error-prone physical DIS slips.
- **Pledge / Unpledge:** Matches collateral margin requests with depository confirmations and flags ISIN haircut changes from clearing corps.
- **Transmission / Nomination:** Assists ops with multi-document checklists for deceased-client transmission cases (100% human-reviewed).

## 5. GST, STT, Stamp Duty & TDS
Automated monthly tie-outs between contract note registers, GST invoices, and TDS returns—catching state-code or GSTIN mismatches before filing.

---

**Next:** [Franchisee and AP Management](06-franchisee-management.md)
