# Playbook: KYC Verification Agent

> **The headline number:** 30% of Indian brokerage and MF onboarding applications get rejected or delayed for fixable errors (blurry PAN, middle-name mismatch, invalid IFSC). A KYC verification agent cuts manual review by 80%+ and fixes issues *before* KRA submission.

---

## The Problem

Before activating a client's trading, demat, or mutual fund account, operations teams must verify and reconcile documents across multiple Indian registries:

| Step | System / Registry | What Ops Checks Manually |
|---|---|---|
| **Identity & Tax** | PAN Card + Income Tax / KRA (`CVL`, `NDML`, `CAMS KRA`, `KFintech KRA`) | PAN format (`AAAAA1234A`), photo clarity, name & DOB match |
| **Address & Identity** | Aadhaar (masked) / DigiLocker / CKYC (`CERSAI`) | Address completeness, DOB exact match, valid expiry (for passport/DL) |
| **Bank Proof** | Cancelled cheque / Bank statement + IMPS Penny-Drop | Account holder name vs PAN, account number, valid 11-char IFSC |
| **Verification** | IPV / Video KYC + eSign | Liveness check, geo-tag, Aadhaar eSign completion |

**Why human teams drown:**
- An ops team of 10–30 people processes 500–2,000 applications/day.
- 30% bounce back due to fixable issues: middle-name initials (`R. K. Sharma` vs `Ramesh Kumar Sharma`), glare on PAN, cropped bank IFSC, or missing nominee declaration.

---

## Architecture

```
[Client Upload: App / WhatsApp]
      |
      v
[1. Deterministic Pre-Checks (Free, <1 sec)]
  - Resolution & blur score (reject unreadable scans immediately)
  - PAN regex [A-Z]{5}[0-9]{4}[A-Z], IFSC [A-Z]{4}0[A-Z0-9]{6}
  - Aadhaar masking check (first 8 digits masked per UIDAI norms)
      |
      v
[2. Registry & API Checks]
  - KRA status fetch (KYC Validated / Registered / On-Hold)
  - DigiLocker / CKYC pull (if consented)
  - IMPS Penny-Drop bank account + name verification
      |
      v
[3. Vision + LLM Cross-Check Agent]
  - Extract Name, DOB, Father's Name, Address, IFSC
  - Cross-check consistency across PAN <-> Aadhaar <-> Bank
  - Classify discrepancies + assign confidence (0.0 - 1.0)
      |
      v
[4. Confidence & Risk Router]
  - Confidence >= 0.95 & KRA Validated & Low Risk -> Auto-approve to KRA/Back-office
  - Blurry / Missing Doc -> Auto-send friendly WhatsApp/App re-upload prompt
  - Minor Name Variation / Medium Risk / PEP / NRI -> Human Checker Queue (1-click)
```

---

## Verification Rules Engine

| Check | Deterministic Rule | LLM / Fuzzy Rule | Escalate to Human? |
|---|---|---|---|
| **PAN Number** | Exact 10-char regex + 4th char `P` (individual) | N/A | Always if invalid |
| **Date of Birth** | Exact `DD/MM/YYYY` match across PAN & Aadhaar | N/A | Always if mismatch |
| **Full Name** | Exact normalized match | Initials/middle-name expansion (`R K` vs `Ramesh Kumar`) | Yes if surname differs or confidence `< 0.95` |
| **Bank Account** | IFSC lookup + IMPS penny-drop | Fuzzy name match between bank response and PAN | Always if penny-drop fails or third-party account |
| **Risk / Compliance** | Age `< 18` (Minor), NRI flag, PEP/Sanctions list hit | N/A | Always route to specialized compliance desk |

See [examples/kyc_crosscheck_prompt.md](../examples/kyc_crosscheck_prompt.md) for the ready-to-use system prompt and JSON output contract.

---

## Exception Handling (Fix Before Rejection)

Instead of rejecting an application 2 days later, the agent replies within **15 seconds** of upload:
- **Glare on PAN:** *"Your PAN card photo has flash glare over the number. Please place it on a dark table without flash and retake."*
- **Cheque without printed name:** *"Your cancelled cheque doesn't show your printed name. Please upload Page 1 of your bank statement or passbook instead."*
- **Minor name variation:** Pre-fills a 1-click checker screen showing PAN, Aadhaar, and Penny-Drop side by side so the human reviewer approves in 5 seconds instead of 5 minutes.

---

## Guardrails (Non-Negotiable)

1. **Aadhaar Masking & DPDPA 2023:** Never store unmasked Aadhaar numbers or send raw Aadhaar images to external endpoints without explicit consent and zero-retention/India-residency controls. Mask first 8 digits before LLM extraction.
2. **Never Auto-Approve High-Risk Profiles:** Minors, NRIs, HUF/Corporate accounts, PEPs (Politically Exposed Persons), and sanctions hits always require human compliance sign-off.
3. **No Silent Profile Overwrites:** Existing client bank/nominee changes cannot rely on email documents alone—require 2FA + penny-drop + Aadhaar eSign + maker-checker.
4. **Audit Retention:** Store extracted JSON, confidence score, model version, and checker ID for SEBI-mandated retention (5–8+ years).

---

## ROI & Phased Rollout

| Phase | Scope | Success Target |
|---|---|---|
| **Weeks 1–2 (Shadow Mode)** | Run agent on all applications; human team approves everything | `>95%` agreement with human checkers |
| **Weeks 3–4 (Instant Re-Upload Bot)** | Agent catches blurry/missing docs in real time before ops sees them | `30–40%` drop in ops rejections |
| **Month 2+ (Straight-Through Processing)** | Auto-approve clean KRA-validated low-risk cases (`confidence >= 0.95`) | `70–85%` STP rate; onboarding time `< 10 mins` |

---

**Back to:** [README](../README.md) | **Related:** [Client Lifecycle Automation](../docs/02-broking-ops/02-client-lifecycle.md)
