# Chapter 22: Data Pipelines for Financial Ops

> Handling CMTRD files, CAMS reverse feeds, PDFs, and idempotent ETL before the LLM ever runs

## The Golden Rule of WealthOps Pipelines

**Never feed raw 200,000-row exchange or RTA files directly into an LLM.** Build a boring, rock-solid deterministic data pipeline first; invoke LLMs only on unstructured documents and ambiguous exceptions.

## End-to-End Pipeline Architecture

```
[Sources: NSE/BSE FTP | CAMS/KFintech | Gmail/Graph | Back-Office DB]
      |
      v
[1. Ingestion & Checksum Layer]
  - Verify file arrival by SLA cutoff (e.g., CMTRD by 6:00 PM)
  - Compute SHA-256 hash so duplicate runs are safely idempotent
      |
      v
[2. Deterministic Parsers & Schema Validation]
  - Fixed-width / pipe-delimited / DBF / Excel -> Pydantic-validated tables
  - Reject malformed rows into Dead-Letter Queue (DLQ) with alerts
      |
      v
[3. Deterministic Rules & Exact Matching (SQL / Pandas)]
  - Resolves 80-92% of rows in seconds at near-zero cost
      |
      v
[4. AI Enrichment & Exception Triage (Only on Remaining 8-20%)]
  - PDF/Image extraction + contextual exception matching
  - Strict JSON schema output + confidence score
      |
      v
[5. Immutable Audit Store (PostgreSQL + Object Storage)]
```

## Practical Engineering Lessons for Indian BFSI
- **Idempotency:** If a job re-runs at 7:30 PM because BSE re-issued a revised file, upsert by `(trade_date, exchange, trade_no)`—never double-count.
- **Password-protected files:** CAMS/KFintech and insurer attachments often arrive ZIP/PDF encrypted; store passwords in a secrets manager (Vault/AWS KMS), never in prompts or code.
- **Dead-letter fallback:** If a parser fails on a new AMC column format, route the raw file to a fallback queue immediately so ops never wakes up to silent data loss.

---

**Next:** [Implementation Prioritization](../06-implementation/01-prioritization.md)
