# Examples

Ready-to-run starter code, prompts, and JSON schemas grounded in Indian BFSI operations.

| File | What It Demonstrates | Requires API Key? |
|---|---|---|
| [trade_recon_starter.py](trade_recon_starter.py) | Deterministic 3-way matching (NSE CMTRD vs Back-Office), partial-fill aggregation, CCM 2-second fuzzy matching, and ₹10L HITL + Position Creation gates | **No** (runs locally with Python 3.9+) |
| [kyc_crosscheck_prompt.md](kyc_crosscheck_prompt.md) | Production system prompt + few-shot rules for PAN / Aadhaar / Bank cheque cross-verification | For LLM integration |
| [email_triage_schema.json](email_triage_schema.json) | Strict JSON Schema for classifying NSE/BSE circulars, AMC updates, commission statements, and client requests | For structured output |

## Quick Run

```bash
python3 examples/trade_recon_starter.py
```
