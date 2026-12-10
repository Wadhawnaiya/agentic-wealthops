# Chapter 16: Insurance Policy Lifecycle Automation

> Quote aggregation, 9-portal proposal filling, pre-underwriting checks, endorsements, and 90-day renewal engines

## 1. Multi-Insurer Quote Aggregation
A corporate agent tied up with up to **9 insurers per line** (Life, Health, General) often logs into 5–9 separate portals to get quotes for one customer.
- **AI approach:** Collect client parameters once (age, city, sum insured, vehicle/medical profile) in a structured form; use insurer APIs (or **Bima Sugam** where live, with Playwright fallback for legacy portals) to fetch quotes and present a plain-English side-by-side comparison (including waiting periods, co-pay, and room-rent caps—not just premium!).

## 2. Universal Proposal Form Filling & Document Verification
- **Today:** Typing the same client's 60 fields into multiple insurer proposal portals leads to typos and underwriting delays.
- **AI approach:** Client shares PAN, Aadhaar, income proof, and medical reports on WhatsApp; Document AI extracts fields once, checks completeness, and pre-fills the insurer portal for human review before client OTP payment.

## 3. Pre-Underwriting Check
Before submitting a life or health proposal, an AI pre-underwriting checklist spots missing medical disclosures (e.g., high BMI, diabetes history mentioned in lab PDFs but missed on the form) so the policy isn't rejected or counter-offered 10 days later.

## 4. Endorsements & 90-Day Renewal Engine (Quick Win)
- **Endorsements:** Parses client requests (*"Add newborn baby"* / *"Update nominee"*) and checks insurer-specific document requirements upfront.
- **Renewals:** Instead of a panic call 3 days before lapse, an event-driven renewal agent starts at **T-90 days** (no-claim bonus review, sum-insured inflation check), **T-30 days** (payment link), and **T-7 days** (RM escalation) to protect **13th-month persistency**.

---

**Next:** [Claims Servicing](03-claims-servicing.md)
