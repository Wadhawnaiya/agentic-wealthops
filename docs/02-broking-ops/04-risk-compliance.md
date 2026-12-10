# Chapter 7: Risk, Surveillance & Compliance Automation

> Peak margin alerts, exchange surveillance triage, SEBI SCORES, and audit readiness without burning out your compliance desk

## 1. Real-Time Margin & RMS Monitoring
SEBI's **peak margin** rules require brokers to collect upfront and intraday margins—not just end-of-day balances.
- **Current pain:** RMS teams monitor flashing terminals, manually call clients on shortfall, and scramble before auto-square-off cutoffs.
- **AI approach:** Event-driven agent watches deterministic RMS shortfall triggers, sends personalized multi-channel alerts (WhatsApp + SMS + email with instant UPI/netbanking pay-in link), and logs every timestamped attempt for exchange audit proof.
- **Guardrail:** Actual order square-off execution remains governed by hard RMS rules—never delegated to an LLM.

## 2. Exchange Surveillance Alert Triage
NSE/BSE and internal surveillance tools generate hundreds of alerts daily (circular trading, illiquid option jumps, synchronized trades, front-running).
- **Current pain:** Compliance analysts spend hours pulling client KYC, income profile, IP logs, and order history just to write a basic closure note.
- **AI approach:** **Research & Evidence Agent** automatically assembles a 1-page investigation dossier:
  - Client profile (declared income vs trade size)
  - Historical trading pattern in that scrip
  - Order-placement IP / dealer terminal correlation
  - Suggested classification (`LIKELY_BENIGN` vs `ESCALATE_STR`)
- **Human owns the decision:** Compliance officer reviews the dossier and signs off or files an STR (Suspicious Transaction Report) with FIU-IND.

## 3. SEBI SCORES & Grievance Redressal
Under SEBI **SCORES** timelines, brokers must acknowledge and resolve investor complaints within strict SLAs.
- **AI approach:** Classifies incoming complaints, pulls exact contract notes/ledger lines/call recordings, drafts a factual, empathetic response citing dates and rupee figures, and routes to Compliance for approval before uploading on SCORES.

## 4. Regulatory Filings & Inspection Prep
- **40+ monthly/quarterly filings:** Automated snapshot collection and tie-out checks (see [Regulatory Filing Playbook](../../playbooks/regulatory-filing-agent.md)).
- **SEBI / Exchange Inspections:** When an inspector requests 50 random KYC files, margin logs, and contract-note delivery proofs, an audit-pack agent compiles the indexed PDF bundle in minutes instead of 4 days.

---

**Next:** [Back-Office and Finance](05-back-office.md)
