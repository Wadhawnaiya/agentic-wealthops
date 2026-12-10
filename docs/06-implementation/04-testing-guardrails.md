# Chapter 26: Testing, Evaluation & Guardrails

> How to prove an agent is 99%+ accurate before touching a single live client record

## Build a Golden Dataset First

Before choosing prompts or models, pull **100–300 real historical cases** from the last 3 months of ops logs (masked for PII):
- 70% normal cases (standard KYC, exact/simple trades, routine circulars)
- 20% messy cases (blurry PAN, partial fills, CCMs, password-protected AMC PDFs)
- 10% dangerous edge cases (₹25L break, minor/NRI onboarding, spoofed bank-change email)

Have two senior ops leads label the "gold standard" answer for each case. Every prompt or model upgrade must pass this regression suite automatically before deployment.

## Key Evaluation Metrics

| Metric | Target | Why It Matters |
|---|---|---|
| **Precision on Auto-Actions** | `>= 99.0%` | A false auto-approval is far worse than escalating to a human |
| **Critical Escalation Recall** | `100%` | Zero missed high-value breaks, PEP hits, or bank-change attempts |
| **Schema Validity Rate** | `99.9%+` | Output must parse cleanly into JSON every time |
| **Latency (Email/KYC)** | `< 15 sec` | Real-time WhatsApp KYC feedback keeps user drop-off low |

## Mandatory Circuit Breakers
- **Daily 5% Human QA Sample:** Randomly pick 5% of auto-resolved items every day for human verification.
- **Auto-Downgrade Switch:** If rolling 7-day accuracy dips below `98%`, automatically disable auto-resolution and route `100%` of items to the human review queue until fixed.
- **Template Checklist:** Run [templates/guardrails-checklist.md](../../templates/guardrails-checklist.md) before launch.

---

**Next:** [Production Deployment](05-production-deployment.md)
