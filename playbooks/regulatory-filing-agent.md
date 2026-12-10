# Playbook: Regulatory Filing Agent

> **The headline number:** A mid-size Indian broker or corporate agent prepares 40+ recurring filings every month across SEBI, NSE/BSE, CDSL/NSDL, AMFI, and IRDAI. This agent compiles, cross-checks, and prepares submission-ready drafts while keeping 100% human Compliance sign-off.

---

## The Problem

Indian financial intermediaries juggle overlapping compliance calendars:
- **Broking:** Weekly/monthly client fund & securities reporting, peak margin reporting, running account settlement proofs, cyber-security/AI-ML quarterly returns, SCORES complaint summaries, SEBI SI Portal updates.
- **Mutual Funds:** AMFI ARN/EUIN disclosures, risk-o-meter / suitability logs, commission disclosure reports.
- **Insurance:** IRDAI periodic business & persistency returns, PoSP training/licensing trackers, grievance turnaround reports.

**Why it is dangerous:** Data lives in 5–10 different systems. One typo between the back-office ledger and the exchange submission triggers inspection observations or financial penalties.

---

## Architecture (Maker-Checker by Design)

```
[Compliance Calendar Trigger (T-5 days before deadline)]
      |
      v
[1. Data Aggregation Agent (Read-Only Connectors)]
  - Pull SQL snapshots from Back-office, DP (CDSL/NSDL), Bank, CRM
  - Freeze timestamped "As-Of" data snapshot (reproducible for audits)
      |
      v
[2. Deterministic Cross-Check Engine]
  - Verify totals tie across systems (e.g., Client Ledger == Bank + Exchange Collateral)
  - Validate schema, mandatory columns, PAN/UCC/ISIN formats
      |
      v
[3. Template Auto-Fill & Narrative Drafter]
  - Populate Exchange/SEBI/IRDAI Excel/XML/CSV templates
  - Draft plain-English commentary for any variance vs previous month
      |
      v
[4. Compliance Maker-Checker Sign-Off (Mandatory HITL)]
  - Compliance Officer reviews side-by-side summary + evidence pack
  - Human clicks "Approve & Submit" (Agent NEVER submits regulatory portals autonomously)
      |
      v
[5. Immutable Evidence Vault]
  - Archive raw snapshot, generated filing, checker approval, and portal acknowledgment receipt
```

---

## Pre-Submission Validation Checks

Before a human ever opens the draft filing, deterministic scripts verify:
1. **Cross-System Tie-Out:** Sum of client-level rows equals aggregate summary row to the exact paisa (`₹0.00` tolerance).
2. **Month-over-Month Anomaly Check:** Any line item jumping `>20%` vs prior period gets highlighted with an AI-generated explanation from underlying transactions.
3. **Identifier Integrity:** Zero null PANs, malformed UCCs, invalid ISINs, or duplicate folio entries.
4. **SLA Countdown Alerts:** Automated Slack/Teams/WhatsApp escalations at `T-5 days`, `T-2 days`, and `T-24 hours`.

---

## Non-Negotiable Guardrails

1. **Human Submits, Never the Agent:** Final submission on SEBI SI Portal, NSE ENIT, BSE BeFS, or IRDAI BAP must always be executed or explicitly signed off by the designated Compliance Officer / Principal Officer.
2. **Snapshot Reproducibility:** Every number in a regulatory filing must trace back to an immutable timestamped query/CSV so an inspector 3 years later can reproduce the exact figure.
3. **No Hallucinated Explanations:** If a variance cannot be explained from retrieved ledger/trade rows, the agent must state `"ROOT_CAUSE_UNVERIFIED — INSPECT MANUALLY"`.
4. **Retention:** Archive all supporting evidence packs for 5–8+ years per SEBI/IRDAI rules.

---

## Phased Rollout

- **Phase 1 (Calendar + Data Prep):** Auto-collect snapshots and highlight missing data 5 days early.
- **Phase 2 (Draft Generation + Cross-Checks):** Auto-fill templates + run tie-out checks; human reviews and uploads.
- **Phase 3 (Audit-Ready Evidence Packs):** One-click inspection binder linking every filing back to underlying logs.

---

**Back to:** [README](../README.md) | **Related:** [SEBI Guidelines](../docs/08-regulatory/01-sebi-guidelines.md)
