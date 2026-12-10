# Chapter 13: AMC & RTA Integration (CAMS / KFintech)

> Turning daily reverse feeds, scheme master updates, and messy circulars into clean, automated pipelines

## The Lifeblood: CAMS & KFintech Reverse Feeds

Every morning, MF distributors receive reverse feeds containing:
- **Transaction feeds** (all purchases, redemptions, switches, SIPs, rejections)
- **AUM / Closing balance feeds** (client folio holdings & market value)
- **Systematic feeds** (SIP/STP/SWP registrations & expiries)
- **Brokerage feeds** (trail/upfront payouts)

**Why ops teams spend 40% of their day here:** Files arrive via SFTP, email, or web portals in legacy `.dbf`, pipe-delimited text, or ZIP archives with passwords and occasional column shifts.

## 1. Automated Reverse-Feed ETL Pipeline
1. **Ingestion Agent:** Watches email/SFTP folders, unpacks archives, validates row counts and file dates (`T-1` completeness check).
2. **Deterministic Parser:** Maps CAMS (`WBR2`, `WBR9`, etc.) and KFintech feeds into a unified PostgreSQL schema.
3. **Anomaly Detector:** Alerts if a major AMC feed is missing by 9:30 AM or if AUM drops sharply due to an unparsed file rather than actual redemptions.

## 2. Scheme Master & AMC Circular Updates (Quick Win)
Whenever an AMC launches an **NFO**, merges two schemes, changes an **ISIN**, or updates a **Risk-o-Meter** or **IDCW (dividend)** record date, they send PDF circulars.
- **Email-to-Structured-Data Agent** extracts `AMC`, `Scheme Code`, `ISIN`, `Action Type`, and `Effective Date`, checks against AMFI master codes, and queues a 1-click update to the firm's scheme master.

## 3. CAS Reconciliation & Portfolio Clean-Up
When new HNI clients upload a **CAS (Consolidated Account Statement)** PDF, a parsing agent extracts external regular/direct holdings and prepares a clean migration/review pack for the advisor.

---

**Next:** [Distributor Enablement](05-distributor-enablement.md)
