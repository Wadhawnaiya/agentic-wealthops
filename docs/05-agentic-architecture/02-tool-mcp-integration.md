# Chapter 20: Tool and MCP Integration

> Connecting AI agents safely to exchange files, RTA feeds, CRMs, and legacy portals

## Why MCP Matters in Indian BFSI

An Indian ops team touches 5–12 systems daily. Without a clean abstraction layer, every AI workflow hardcodes fragile API calls and database credentials. **Model Context Protocol (MCP)** provides a standardized, permission-scoped way for agents to read data and trigger safe actions.

## Read-Only vs Scoped-Write Tool Design

| Tool Category | Examples | Permission Rule |
|---|---|---|
| **Read-Only Connectors** | `get_cmtrd_trades`, `fetch_cams_feed`, `check_kra_status`, `query_client_ledger` | Safe for agents; mask Aadhaar/bank numbers in tool responses |
| **Staging / Queue Writes** | `create_recon_exception`, `draft_dispute_email`, `queue_kyc_review` | Safe for agents; writes only to review tables, never live ledgers |
| **Restricted Execution** | `submit_bse_star_order`, `update_bank_mandate`, `initiate_payout` | **Blocked from autonomous agent calls** — requires human maker-checker token |

## Key Indian BFSI Integration Patterns

1. **Exchange & Clearing Files (NSE/BSE/NSCCL/ICCL):** Scheduled SFTP/FTP ingestion into PostgreSQL/S3; agents query normalized SQL views rather than raw FTP servers.
2. **MF RTAs & Platforms (CAMS/KFintech/BSE StAR MF):** Deterministic parsers ingest reverse feeds; MCP tools expose clean portfolio, mandate, and SIP bounce queries.
3. **KYC Registries (KRA / CKYC / DigiLocker):** Wrap vendor APIs behind idempotent tools with strict timeout and retry handling.
4. **Legacy Portals Without APIs (Insurer Portals, Older Back-Offices):** Pair Playwright browser automation with deterministic selectors; reserve vision-based clicking strictly as a supervised fallback.
5. **Client Channels (WhatsApp Business API / IMAP / Graph API):** Restrict outbound tools to pre-approved WhatsApp templates and logged drafts.

## Security Rules for MCP Servers
- Never pass raw database credentials or FTP passwords into LLM context.
- Enforce row-level / tenant-level limits and rate caps inside the MCP server itself (code enforces safety, not prompts).
- Log every tool invocation with caller agent ID, arguments hash, and timestamp.

---

**Next:** [Human-in-the-Loop Design](03-human-in-loop.md)
