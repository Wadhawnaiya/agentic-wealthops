# Chapter 24: Build vs Buy vs Orchestrate

> When to use off-the-shelf SaaS, when to orchestrate frontier LLM APIs, and when to run open-source models on-prem

## The Three Approaches

| Approach | What It Means | Best For | Watch Out For |
|---|---|---|---|
| **Buy (SaaS)** | Use an existing fintech/ops vendor (KYC SaaS, MF back-office suite) | Standard commoditized steps (Aadhaar OCR, penny-drop, BSE StAR MF order routing) | Rigid workflows, slow customization for your edge cases |
| **Orchestrate (API + Code)** | Combine Python/MCP pipelines with Claude/Gemini/GPT APIs | Custom reconciliation, email triage, commission disputes, multi-system exception routing | Requires engineering discipline, PII masking, and vendor DPA |
| **Build On-Prem (Open Source)** | Self-host Llama/Qwen/Mistral + OCR inside your VPC/data center | Ultra-strict client PII residency or 500K+ documents/month where GPU cost beats tokens | Higher DevOps & GPU maintenance overhead |

## Simple Decision Matrix

1. **Does a regulated utility already solve it cleanly?** (e.g., DigiLocker/KRA APIs, IMPS penny-drop) → **Buy / Integrate API.**
2. **Does it glue together 4+ internal systems with firm-specific exceptions?** (e.g., 3-way trade recon, AMC commission disputes) → **Orchestrate.**
3. **Are you sending sensitive unmasked PAN/Aadhaar/bank statements at massive volume without cloud DPA?** → **Hybrid:** run open-source extraction on-prem, or mask PII before cloud reasoning.

## Typical Monthly Cost Reality (Mid-Size Indian Firm)
- **Deterministic Python/SQL matching:** `₹0` per row (runs on existing server).
- **Fast/tier-1 LLM (Haiku / Flash) for email & simple triage:** `~₹3,000–₹15,000/month` for 50K–100K items.
- **Frontier reasoning LLM (Sonnet / Pro) for hard exceptions:** `~₹15,000–₹40,000/month`.
- Compare against `₹4–8 lakh/month` in manual ops overtime—making **Orchestrate + Hybrid Routing** the highest-ROI choice for most firms.

---

**Next:** [Prompt Engineering for BFSI](03-prompt-engineering.md)
