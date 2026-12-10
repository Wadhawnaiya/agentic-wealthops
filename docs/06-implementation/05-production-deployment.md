# Chapter 27: Production Deployment & Rollout

> Going from Shadow Mode to production safely without disrupting daily settlement or client trust

## The 4-Stage Rollout Playbook

| Stage | Timeline | Mode | Exit Criteria to Advance |
|---|---|---|---|
| **0. Shadow Mode** | Weeks 1–2 | Agent runs silently in parallel; zero writes to live systems | `>95%` agreement with manual ops decisions; zero crashes |
| **1. Assistive Mode** | Weeks 3–4 | Agent drafts classifications, KYC flags & emails; human approves 100% | Ops review time drops `>50%`; checker feedback captured |
| **2. Bounded Auto-Action** | Month 2 | Auto-resolve only low-risk high-confidence cases (`>=0.95` & below cap) | Zero false auto-resolutions; daily 5% QA `>=98%` |
| **3. Scaled Production** | Month 3+ | Expand exception types & multi-vertical workflows | Full SLA adherence + automated fallback verified |

## Day-2 Operations Runbook

1. **Scheduled Health Checks:** Alert on Slack/Teams if NSE CMTRD or CAMS feeds haven't arrived by cutoff.
2. **Fallback Drill:** Once a quarter, simulate an LLM API outage—verify the system cleanly drops into deterministic matching + raw exception CSV export with zero lost records.
3. **Human Upskilling:** Transition displaced data-entry staff into **Exception Analysts, QA Auditors, and HNI Relationship Associates**—ops teams adopt AI fastest when they see it removes 10 PM overtime, not their careers.

---

**Next:** [SEBI Guidelines](../08-regulatory/01-sebi-guidelines.md)
