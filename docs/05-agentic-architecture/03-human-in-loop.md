# Chapter 21: Human-in-the-Loop (HITL) Design

> Designing approval queues so humans make fast judgments instead of redoing the AI's work

## Why Most HITL Queues Fail

If an AI flags an issue with *"Exception #4821 failed — please check"*, the human still spends 10 minutes opening 4 screens to investigate. Good HITL design turns 10 minutes of digging into a **10-second verification**.

## The Three-Tier Routing Model

```
[Agent Analysis + Confidence Score]
   |
   +--> Tier 1: Auto-Execute (Confidence >= 0.95 AND Below Rupee Cap AND Reversible)
   |      -> Executed + Logged + 5% Random Daily QA Audit
   |
   +--> Tier 2: 1-Click Maker-Checker (Confidence 0.70 - 0.94 OR Sensitive Field)
   |      -> Queued with Evidence Card -> Human clicks Approve / Edit / Reject
   |
   +--> Tier 3: Mandatory Escalation (Confidence < 0.70 OR > Rupee Cap OR Position Creation)
          -> Immediate Alert to Senior Ops / Compliance / RMS
```

## Anatomy of a Great 1-Click Review Card

Every item in the human approval queue should display on one screen:
1. **What the AI wants to do** (1 plain-English sentence + rupee impact)
2. **Side-by-side evidence** (e.g., NSE trade row vs Back-office row, or PAN vs Aadhaar vs Penny-Drop name)
3. **Why the AI flagged it** (concise reasoning + confidence score)
4. **Three crisp actions:** `Approve`, `Reject with Reason` (feeds back into golden test set), or `Escalate to Compliance`.

## Hard-Coded Rules That Bypass Confidence
Even if an LLM claims `0.99` confidence, code must force human approval for:
- Trade breaks above `₹10,00,000` (or firm's configured cap)
- Any resolution that creates a net-new client position
- Bank account, nominee, mobile/email, or DDPI changes
- PEP / NRI / Minor onboarding and disputed insurance claims
- Regulatory filings on SEBI/IRDAI/Exchange portals

---

**Next:** [Data Pipelines for Ops](04-data-pipelines.md)
