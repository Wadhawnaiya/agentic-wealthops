# Template: Agent Design Brief (1-Page Spec)

> Fill this out before writing a single line of code. It takes 15 minutes and prevents 90% of failed automation projects.

## 1. Plain-English Summary
- **Agent Name:** `[e.g., Failed SIP Recovery Agent]`
- **Domain:** `[Broking / Mutual Fund Distribution / Insurance Distribution]`
- **What problem does it solve today?** `[e.g., 2 ops staff spend 3 hours every morning calling clients whose monthly SIP bounced]`
- **Who benefits?** `[Clients, Ops team, Relationship Managers]`

## 2. Inputs & Systems Touched
| Source / Target System | Access Type | Format |
|---|---|---|
| `[e.g., CAMS / KFintech Reverse Feed]` | `Read-Only` | `CSV / SFTP` |
| `[e.g., WhatsApp Business API]` | `Send Template Only` | `REST API` |
| `[e.g., Internal CRM / Ticket Queue]` | `Read + Create Ticket` | `PostgreSQL / API` |

## 3. Agent Pattern & Model Routing
- **Primary Pattern:** `[Single-Purpose / Sequential Pipeline / Supervisor-Worker / HITL / Event-Driven]`
- **Step 1 (Deterministic Rules — Free & Exact):** `[What SQL/Python/regex handles before AI is even called]`
- **Step 2 (Fast/Cheap Model — e.g., Haiku / Flash):** `[Simple classification or extraction]`
- **Step 3 (Reasoning Model — e.g., Sonnet / Pro):** `[Complex exception analysis]`

## 4. Guardrails & Human-in-the-Loop (HITL)
- **Financial Auto-Action Cap:** `₹[Amount — e.g., 0 for fund moves, ₹50,000 for fee adjustments]`
- **Confidence Threshold for Auto-Action:** `[e.g., >= 0.95]`
- **What ALWAYS goes to a human?** `[e.g., Bank detail changes, complaints, high-value discrepancies, confidence < 0.95]`
- **PII Handling (DPDPA 2023):** `[Masked PAN/Aadhaar before cloud LLM OR on-prem open-source model]`
- **Fallback if AI API is down:** `[e.g., Export raw exception CSV to ops email by 7:00 AM]`

## 5. Success Metrics & Rollout
| Metric | Current Baseline | Target After AI |
|---|---|---|
| Time per task | `[e.g., 4 hours/day]` | `[e.g., 15 mins review]` |
| Error / miss rate | `[e.g., 4%]` | `[e.g., <0.5%]` |
| **Shadow Mode Duration** | `2 weeks (no live writes)` | `>95% match with human team` |
