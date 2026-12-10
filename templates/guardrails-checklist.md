# Template: Production Guardrails & Compliance Checklist

> Run this checklist before promoting any WealthOps AI agent out of Shadow Mode.

## 1. Access & Segregation Controls
- [ ] **Read/Write Segregation:** Agent uses a dedicated service account with read-only access to source systems (exchange files, RTA feeds, core ledgers) and write access only to staging/review queues.
- [ ] **No Direct Money Movement:** Agent cannot initiate NEFT/RTGS/IMPS/UPI payouts or place live exchange orders without explicit human maker-checker sign-off.
- [ ] **No Silent Profile Edits:** Bank account, nominee, mobile, email, and DDPI modifications require authenticated client 2FA + penny-drop/eSign + human verification.

## 2. Financial & Operational Circuit Breakers
- [ ] **Rupee Threshold Gate:** Hard-coded maximum rupee value per auto-resolved item (cannot be overridden by an LLM prompt).
- [ ] **Position Creation Gate:** Agent is blocked from auto-creating new client positions or holdings.
- [ ] **Daily QA Sampling:** At least 5% of auto-resolved cases are randomly sampled for human review every day.
- [ ] **Auto-Downgrade Trigger:** Rolling accuracy dropping below `98%` automatically switches the pipeline to `100% Human Review` mode and pages the ops lead.
- [ ] **Graceful Fallback:** LLM timeout or outage produces a clean manual exception CSV/report without dropping records.

## 3. Data Privacy & Regulatory Compliance (India)
- [ ] **DPDPA 2023 Consent & Minimization:** Only minimum required fields are sent to the model; PAN, Aadhaar, and bank account numbers are tokenized or masked where not strictly needed for extraction.
- [ ] **Data Residency & Vendor DPA:** Cloud LLM provider has zero-data-retention / no-training terms signed, or PII runs on-premise via open-source models.
- [ ] **Immutable Audit Log:** Every decision logs `timestamp`, `input_hash`, `model_version`, `prompt_version`, `confidence`, `reasoning`, `action_taken`, and `human_approver_id`.
- [ ] **Retention Policy:** Logs retained for SEBI/IRDAI-mandated periods (5–8+ years) in tamper-evident storage.
- [ ] **No Unlicensed Advice:** Client-facing outputs clearly separate factual operations updates from investment/insurance advice.
