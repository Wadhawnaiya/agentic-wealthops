---
name: agentic-wealthops
description: Use when designing, auditing, prompting, or automating Indian financial operations across stockbroking, mutual fund distribution, or insurance distribution, or when integrating AI agents with SEBI, IRDAI, AMFI, or DPDPA-regulated workflows.
---

# Agentic WealthOps

Design and audit AI agents for Indian stockbroking, mutual fund distribution, and insurance distribution.

**Core principle:** Deterministic code handles math and hard rules; AI handles unstructured documents, fuzzy matching, and exception triage; humans own judgment, approvals, and regulatory sign-off.

## Mandatory Indian BFSI Localization

Never use US/EU defaults (SEC, FINRA, DTCC, ACH, 401k). Ground every design in Indian systems:

- **Broking:** NSE (`CMTRD`, NEAT+), BSE (`BOLT+`, BSEFTP), NSCCL/ICCL, CDSL (`easi`/`e-DIS`), NSDL (`SPEED-e`), Odin/NEST, KRA/CKYC/DigiLocker, DDPI, SEBI SI Portal & SCORES, T+1/T+0 settlement.
- **Mutual Funds:** BSE StAR MF, MFU, NSE NMF II, CAMS WealthServ & KFintech reverse feeds, NACH / UPI AutoPay, AMFI (ARN/EUIN/NISM V-A), CAS.
- **Insurance:** Corporate Agents (max 9 insurers/line), IRDAI, PoSPs, IMFs, TPA portals, Bima Sugam.
- **Compliance:** SEBI AI/ML & 5–8+ yr retention, IRDAI suitability, DPDPA 2023 (consent, PII masking, residency).

See [GLOSSARY.md](GLOSSARY.md) for plain-English definitions.

## Non-Negotiable Safety & Guardrail Rules

Every architecture, prompt, or code change **MUST** enforce:

1. **Deterministic First, Hybrid LLM Second:** Run Pandas/SQL matching and tolerances (`±₹0.05` or `0.01%`) before calling an LLM. Route simple triage to fast models (Haiku/Flash) and complex reasoning to frontier models (Sonnet/Pro).
2. **Hard Human-in-the-Loop (HITL) Gates (enforced in code, never prompt-only):**
   - **Financial cap:** Never auto-resolve above firm thresholds (e.g., `₹10,00,000` recon break or `₹1,00,000` ledger adjustment).
   - **Position creation gate:** Never auto-resolve if it creates a net-new client position.
   - **Sensitive profile edits:** Never update bank details, nominees, or DDPI from email alone—require 2FA portal, IMPS penny-drop, Aadhaar eSign, and maker-checker sign-off.
3. **Read/Write Segregation:** Read source files freely; write only to staging/review queues—never directly to client ledgers, OMS execution, or bank payouts.
4. **Abstention & Circuit Breaker:** Return JSON with `confidence` (`0.0–1.0`); auto-act only on low-risk items `>=0.95`. Audit 5% daily samples; auto-downgrade to 100% human review if accuracy drops `<98%`. Always provide a manual CSV fallback.
5. **Shadow Mode First:** Run 1–2 weeks in read-only Shadow Mode before enabling any auto-actions.

## Reference Router (Load Only Needed Files)

| Topic | Path |
|---|---|
| **Playbooks (Trade Recon, KYC, Email, Commission, Filings)** | `playbooks/*.md` |
| **Broking / MF / Insurance Deep Dives (52 Use Cases)** | `docs/02-broking-ops/`, `docs/03-mf-distribution/`, `docs/04-insurance-distribution/` |
| **Agent Patterns, MCP Tools, HITL & Data Pipelines** | `docs/05-agentic-architecture/` |
| **Prioritization, Build-vs-Buy, Prompts, Testing, Rollout** | `docs/06-implementation/` |
| **SEBI, IRDAI, DPDPA 2023 & Responsible AI** | `docs/08-regulatory/` |
| **Design Brief, Guardrails Checklist & ROI Worksheet** | `templates/*.md` |
| **Python Recon Starter, KYC Prompt & Triage Schema** | `examples/` |

## Red Flags — STOP and Redesign

- Replacing 100% of ops staff or removing human maker-checker sign-off
- Sending unmasked PAN, Aadhaar, or bank numbers to external LLMs without consent/DPA checks
- Letting an LLM perform arithmetic reconciliation instead of Pandas/SQL
- Skipping Shadow Mode or automated daily QA sampling
