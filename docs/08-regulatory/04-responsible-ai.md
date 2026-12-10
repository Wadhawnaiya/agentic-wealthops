# Chapter 31: Responsible AI in Financial Services

> Explainability, fairness, human accountability, and keeping the "10% human" protected

## Four Pillars of Responsible WealthOps AI

1. **Explainability Over Black Boxes:**
   Every automated decision (e.g., why a KYC application was held or why a trade break was tagged as CCM) must include a plain-English reason, the exact data fields compared, and a confidence score. A compliance officer or SEBI inspector must be able to read the log 3 years later and understand it immediately.
2. **Zero Silent Automation:**
   Never auto-reject a claim, freeze a client account, or modify bank/nominee details silently. High-impact actions must route through transparent **maker-checker** queues with clear client communication.
3. **Bias & Fairness Checks:**
   Periodically audit KYC fuzzy-matching and risk-scoring logs across regions, languages, and Indian name formats (South Indian initials, single-word names, maiden/married surname transitions) so automated rules never unfairly penalize specific groups.
4. **Clear Advice vs Ops Boundary:**
   Operational AI makes back-offices faster and error-free; it should **never** cross the line into unverified financial or medical advice.

---

**Back to:** [README](../../README.md) | **Checklist:** [Production Guardrails Checklist](../../templates/guardrails-checklist.md)
