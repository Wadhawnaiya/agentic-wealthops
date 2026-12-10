# Chapter 28: SEBI Guidelines on AI & Intermediary Operations

> What Indian securities regulators expect when stockbrokers and MF intermediaries deploy AI agents

*(Note: Regulatory circulars evolve frequently. Always verify current exchange/SEBI circulars with your Principal Compliance Officer before go-live.)*

## Core Regulatory Principles for SEBI-Regulated Entities

1. **Accountability Never Delegates to AI:** Whether an error comes from a human clerk or an AI agent, the SEBI-registered broker, DP, or distributor remains 100% legally accountable to clients and exchanges.
2. **AI/ML Reporting & Governance:** SEBI requires market intermediaries using AI/ML systems (especially in client-facing, order/risk, or advisory contexts) to maintain system documentation, validation records, and periodic reporting as prescribed by SEBI and exchanges (NSE/BSE).
3. **Outsourcing & Third-Party Cloud Risk:** Using external LLM APIs falls under **outsourcing and cyber-resilience** expectations:
   - Maintain vendor risk assessments and Data Processing Agreements (zero training on client data).
   - Ensure exit/fallback continuity (e.g., instant switch back to manual exception CSVs if an API fails).
4. **Algo & Investment Advice Boundaries:**
   - **Operational automation ≠ Algorithmic trading:** Keep recon/KYC/back-office agents strictly segregated from OMS order execution.
   - **Operations ≠ Investment Advice (IA):** Client-facing AI summaries must stick to factual portfolio/transaction status and never generate personalized buy/sell stock recommendations unless governed under SEBI Investment Adviser regulations.
5. **Record Retention & Auditability:** Maintain immutable logs of inputs, AI reasoning, confidence scores, and human approvals for **5–8+ years** so any SEBI/exchange inspection can trace *why* a decision was made.

---

**Next:** [IRDAI and AI in Insurance](02-irdai-ai.md)
