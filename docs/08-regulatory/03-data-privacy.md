# Chapter 30: Data Privacy & DPDPA 2023

> Handling PAN, Aadhaar, bank statements, and medical records responsibly under India's Digital Personal Data Protection Act

## Why DPDPA 2023 Changes How You Build AI Agents

Financial operations process India's most sensitive personal data: PAN, masked Aadhaar, bank account numbers, income proofs, demat holdings, and insurance medical reports. Under India's **DPDPA 2023** (alongside UIDAI Aadhaar norms and RBI/SEBI localization rules), sending raw customer files blindly into a public LLM endpoint is a serious compliance risk.

## Practical Privacy Architecture

| Principle | How to Implement in WealthOps |
|---|---|
| **Purpose Limitation & Notice** | Collect only documents needed for onboarding, servicing, or statutory KYC; record clear user consent. |
| **Data Minimization & Masking** | Strip or tokenize PAN, Aadhaar (always mask first 8 digits), and full bank account numbers *before* calling external LLMs whenever full digits aren't needed for reasoning. |
| **Zero-Retention / Residency** | Sign zero-data-retention (no model training) enterprise agreements with cloud AI providers, or run open-source models (Llama/Qwen/Mistral) inside your Indian VPC/on-prem servers for raw PII extraction. |
| **Access Control** | Restrict document buckets and audit logs by role; auto-expire temporary WhatsApp/onboarding media caches once verified into CKYC/DMS. |
| **Breach & Deletion Readiness** | Maintain a clear data inventory mapping every place client PII flows so statutory erasure requests (subject to SEBI/PMLA mandatory retention overrides) are clean and auditable. |

---

**Next:** [Responsible AI in Financial Services](04-responsible-ai.md)
