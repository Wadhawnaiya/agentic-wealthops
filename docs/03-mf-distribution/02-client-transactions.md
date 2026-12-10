# Chapter 11: MF Client Onboarding & Transaction Management

> Zero-touch eKYC, SIP bounce recovery, BSE StAR MF / MFU automation, and client servicing

## 1. Digital Onboarding (eKYC + Mandate Setup)
- **KRA Check First:** Query CVL/NDML/CAMS KRA by PAN. If `KYC Validated`, skip redundant uploads and go straight to **BSE StAR MF / MFU** UCC creation.
- **If `KYC Registered` or `On-Hold`:** Guide the investor via WhatsApp through Aadhaar OTP / DigiLocker re-KYC in plain language.
- **Mandate Health:** Prefer **UPI AutoPay** for SIPs up to the NPCI recurring limit (instant approval) and **e-NACH** for higher amounts.

## 2. SIP Lifecycle & Failed SIP Recovery (Top Quick Win)
A single missed SIP doesn't just lose one instalment—it can break a 10-year client habit and lose years of trail AUM.

| Trigger | Agent Action | Guardrail |
|---|---|---|
| **3 days before SIP date** | Predict low-balance risk on frequent bouncers; send gentle reminder | Never share raw bank numbers in WhatsApp |
| **SIP bounce detected** (from CAMS/KFintech feed) | Classify reason (`INSUFFICIENT_FUNDS`, `MANDATE_EXPIRED`, `BANK_HOLIDAY`) | Wait for official RTA/exchange feed confirmation |
| **Client outreach** | Send personalized WhatsApp with 1-tap UPI lumpsum catch-up link or mandate re-auth | Log all consent & opt-outs |
| **3 consecutive bounces** | Flag RM before exchange auto-cancels the SIP | Human calls high-AUM clients |

## 3. Lumpsum, Switch, STP & SWP Execution
- **Client request parsing:** Client emails or WhatsApps *"Switch 2L from HDFC Liquid to Flexi Cap"*.
- **Validation:** Deterministic check verifies folio balance, exit load impact, short-term capital gains warning, and EUIN tagging—then queues an order confirmation link (2FA/OTP) for the client to approve before hitting **BSE StAR MF / MFU**.

## 4. Client Servicing & Tax Reports
Auto-generate plain-English portfolio summaries, ELSS lock-in trackers, and capital-gains packs (LTCG/STCG split) during tax season without ops manually exporting 500 PDFs.

---

**Next:** [Commission and Brokerage](03-commission-brokerage.md)
