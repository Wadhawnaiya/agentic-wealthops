<div align="center">

<img src="assets/banner.svg" alt="Agentic WealthOps Banner" width="100%" />

<br/><br/>

**Turn messy financial paperwork into safe, automated workflows — explained in plain English, ready for AI agents.**

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Ready%20(SKILL.md)-10B981?style=for-the-badge)](SKILL.md)
[![Use Cases](https://img.shields.io/badge/Use%20Cases-52%20Mapped-38BDF8?style=for-the-badge)](#all-52-use-cases--complete-map)
[![India BFSI](https://img.shields.io/badge/Built%20For-India%20BFSI-F59E0B?style=for-the-badge)](GLOSSARY.md)
[![License](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-64748B?style=for-the-badge)](LICENSE.md)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-22C55E?style=for-the-badge)](CONTRIBUTING.md)

[Read in 30 Seconds](#-what-is-this-in-30-seconds) • [Install as AI Skill](#-two-ways-to-use-this) • [All 52 Use Cases](#-all-52-use-cases--complete-map) • [7 Quick Wins](#-7-quick-wins-you-can-start-next-week) • [Plain-English Glossary](GLOSSARY.md)

</div>

---

## 💡 What Is This? (In 30 Seconds)

Every time someone in India buys a stock, starts a Mutual Fund SIP, or renews an insurance policy, **hundreds of back-office staff spend hours doing copy-paste work**—reading emails, checking scanned PAN/Aadhaar photos, matching Excel spreadsheets, and logging into 5 to 12 different portals.

**Agentic WealthOps** shows how to hand that repetitive 80–90% to AI safely, while keeping humans firmly in charge of money, judgment, and customer relationships.

It gives you **two things in one repo**:

1. **A Plain-English Playbook** — 30+ easy-to-read chapters, 5 step-by-step agent blueprints, an ROI calculator, and a complete 52-task automation map.
2. **An Installable AI Skill ([`SKILL.md`](SKILL.md))** — Drop it into your AI coding assistant (Claude Code, Gemini CLI, Codex, Antigravity, Cursor) and it instantly understands Indian systems (`SEBI`, `NSE`, `BSE`, `CDSL`, `CAMS`, `KFintech`, `BSE StAR MF`, `IRDAI`, `DPDPA 2023`) and financial safety guardrails.

---

## 🔍 A Real-Life Example: Before vs After

> **Scenario:** It is 5:30 PM after the stock market closes. A broker has 50,000 trades to check before tomorrow's settlement.

| Without AI (Today) | With Agentic WealthOps |
|---|---|
| 10 people stay until 11:00 PM matching exchange files against back-office spreadsheets by hand. | Deterministic Python checks 90% of exact matches in **2 minutes** (free, zero AI errors). |
| Tired humans miss 2–5% of subtle mismatches or spend hours chasing partial fills. | An AI agent reads the remaining messy exceptions, explains *why* each broke, and queues only risky items for a **1-click human check**. |
| Same pattern repeats in **KYC onboarding** (30% rejected for blurry photos) and **MF commissions** (5 days checking AMC PDFs). | AI catches blurry PAN photos in **15 seconds** on WhatsApp and reconciles AMC payouts **overnight**. |

---

## ⚙️ How It Works Safely (Visual Overview)

```mermaid
flowchart LR
    A["📥 Everyday Inputs<br/>Emails, Scanned KYC PDFs,<br/>NSE/BSE Files, CAMS Feeds"] --> B["🧮 Step 1: Exact Code & Rules<br/>(Free, Fast, Zero Guessing)<br/>Matches 80–90% automatically"]
    B --> C["🤖 Step 2: AI Agent Triage<br/>Reads messy PDFs, compares names,<br/>explains why something failed"]
    C --> D{"🛡️ Safety Gate<br/>High confidence &<br/>low rupee risk?"}
    D -- "Yes (Routine)" --> E["✅ Auto-Cleared<br/>+ 5% daily human audit"]
    D -- "No (Risky / High Value)" --> F["👤 1-Click Human Approval<br/>Shows side-by-side proof"]
    E --> G["🔒 5-Year Audit Log<br/>SEBI • IRDAI • DPDPA Ready"]
    F --> G
```

---

## 🚀 Two Ways to Use This

### Way 1: Read It Like a Guidebook (Zero Coding Needed)

| If you are a... | Start here | What you will get |
|---|---|---|
| 🏢 **Business Owner / Founder** | [Operations Landscape](docs/01-foundations/01-ops-landscape.md) & [ROI Calculator](templates/roi-calculator.md) | Clear numbers on where ops time goes and what pays back in `< 3 months` |
| 📋 **Operations Manager** | [Broking](docs/02-broking-ops/01-overview.md) • [Mutual Funds](docs/03-mf-distribution/01-overview.md) • [Insurance](docs/04-insurance-distribution/01-overview.md) | Every daily task mapped with what AI can handle vs what stays human |
| 💼 **MF Advisor (IFA) / Insurance Agent** | [Quick Wins](#-7-quick-wins-you-can-start-next-week) & [MF Client Ops](docs/03-mf-distribution/02-client-transactions.md) | Practical ways to recover bounced SIPs, automate renewals, and track commissions |
| 💻 **Developer / AI Builder** | [5 Deep Playbooks](playbooks/trade-reconciliation-agent.md) & [`examples/`](examples/README.md) | Working Python starter code, JSON schemas, prompts, and MCP patterns |
| 🌱 **New to Finance or AI?** | [Plain-English Glossary](GLOSSARY.md) | Every term (`SIP`, `KYC`, `CDSL`, `CAMS`, `AI Agent`, `HITL`) explained simply |

---

### Way 2: Use It as an AI Agent Skill (Plug & Play)

Install this repository directly into your AI assistant so it automatically follows Indian BFSI architecture, compliance rules, and safety gates:

```bash
# Install via the open Agent Skills CLI
npx skills add Wadhawnaiya/agentic-wealthops -g -y
```

Or clone directly into your local skills folder (`~/.agents/skills/` or `~/.claude/skills/`):

```bash
git clone https://github.com/Wadhawnaiya/agentic-wealthops.git ~/.agents/skills/agentic-wealthops
```

#### Try Asking Your AI Assistant Right After Installing:
- *"Design a safe failed-SIP recovery workflow for my mutual fund distribution firm using CAMS feeds and WhatsApp."*
- *"Build a KYC document verification pipeline for Indian broking onboarding with DigiLocker and penny-drop checks."*
- *"Audit my trade reconciliation script against SEBI rules, ₹10L thresholds, and DPDPA 2023 privacy."*

---

## 📊 All 52 Use Cases — Complete Map

Across India's wealth ecosystem, teams can typically reduce manual back-office effort by **65–85%** while improving accuracy and audit readiness:

| Vertical | Use Cases Mapped | Typical Ops Team Today | After AI + Humans | Typical Payback | Deep Dive |
|---|:---:|:---:|:---:|:---:|---|
| 📈 **Stockbroking** | **22** | 55–160 staff | 15–25 staff (`75–85%` less manual work) | 1–4 months | [Broking Overview](docs/02-broking-ops/01-overview.md) |
| 💰 **Mutual Fund Distribution** | **16** | 30–90 staff | 8–15 staff (`70–80%` less manual work) | 1–3 months | [MF Overview](docs/03-mf-distribution/01-overview.md) |
| 🛡️ **Insurance Distribution** | **14** | 25–75 staff | 8–15 staff (`65–75%` less manual work) | 2–4 months | [Insurance Overview](docs/04-insurance-distribution/01-overview.md) |

<details>
<summary><strong>📈 Click to view all 22 Stockbroking Use Cases</strong></summary>

| # | Use Case | Plain-English Description | AI Potential | Complexity | Payback | Priority |
|---:|---|---|:---:|:---:|:---:|:---:|
| 1 | **KYC document verification** | Auto-read PAN, Aadhaar, and bank proof; catch blurry scans in 15 sec | 95% | Medium | 3 mos | Phase 2 |
| 2 | **Account opening form processing** | Auto-fill back-office, KRA, CKYC, and CDSL/NSDL demat forms | 95% | Medium | 3 mos | Phase 2 |
| 3 | **Client data modification** | Route address/nominee/bank requests safely with 2FA + penny-drop | 90% | Low | 2 mos | Phase 1 |
| 4 | **Trade reconciliation (3-way match)** | Match NSE/BSE files, NSCCL/ICCL obligations, and back-office daily | 95% | Medium | 2 mos | Phase 2 |
| 5 | **Margin shortfall monitoring** | Send instant WhatsApp/UPI top-up nudges before RMS square-off | 90% | Medium | 3 mos | Phase 2 |
| 6 | **Contract note QA & dispatch** | Check fees/STT accuracy and ensure 100% delivery within 24 hrs | 95% | Low | 1 mo | Phase 1 |
| 7 | **Fund pay-in / pay-out settlement** | Compute daily clearing bank obligations and prepare payment batches | 80% | Medium | 4 mos | Phase 2 |
| 8 | **Client ledger & bank reconciliation** | Match messy NEFT/IMPS narrations to the right client UCC | 90% | Medium | 3 mos | Phase 2 |
| 9 | **Running account settlement** | Calculate quarterly/monthly fund returns and explain retentions | 90% | Medium | 3 mos | Phase 2 |
| 10 | **Corporate actions processing** | Parse dividend, bonus, and split notices and update calendars | 90% | Low | 2 mos | Phase 1 |
| 11 | **Auction & short-delivery matching** | Link exchange auction trades back to original delivery shortfalls | 85% | Medium | 3 mos | Phase 2 |
| 12 | **Exchange circular parsing** | Turn daily NSE/BSE/SEBI emails into compliance tasks | 95% | Low | 1 mo | Phase 1 |
| 13 | **DP operations (DDPI / Pledge)** | Track pledge/unpledge requests and corporate action demat updates | 85% | Medium | 3 mos | Phase 2 |
| 14 | **Surveillance alert triage** | Build 1-page investigation packs for circular/unusual trade alerts | 80% | High | 5 mos | Phase 3 |
| 15 | **SEBI SCORES complaint drafting** | Pull trade/ledger evidence and draft clear replies within SLA | 85% | Medium | 3 mos | Phase 2 |
| 16 | **Monthly & quarterly regulatory returns** | Aggregate snapshots and pre-fill 40+ exchange/SEBI templates | 85% | Medium | 3 mos | Phase 2 |
| 17 | **SEBI / Exchange audit pack prep** | Compile KYC, margin, and contract-note proof bundles in minutes | 90% | Low | 2 mos | Phase 1 |
| 18 | **GST, STT & TDS reconciliation** | Tie contract-note taxes cleanly to GST/TDS filings | 90% | Low | 2 mos | Phase 2 |
| 19 | **Account closure automation** | Check open positions/balances and settle accounts cleanly | 85% | Low | 2 mos | Phase 1 |
| 20 | **AP / Franchisee onboarding** | Validate NISM certificates, PAN, and exchange registration docs | 90% | Low | 2 mos | Phase 1 |
| 21 | **AP brokerage split & Q&A** | Compute revenue shares and answer sub-broker payout questions | 90% | Medium | 3 mos | Phase 2 |
| 22 | **AP marketing compliance scan** | Catch banned "guaranteed return" language before ads go live | 95% | Low | 1 mo | Phase 1 |

</details>

<details>
<summary><strong>💰 Click to view all 16 Mutual Fund Distribution Use Cases</strong></summary>

| # | Use Case | Plain-English Description | AI Potential | Complexity | Payback | Priority |
|---:|---|---|:---:|:---:|:---:|:---:|
| 23 | **Client onboarding (eKYC + KRA)** | Check KRA status first; guide Aadhaar/DigiLocker eKYC on WhatsApp | 95% | Low | 2 mos | Phase 1 |
| 24 | **SIP registration & mandate setup** | Set up UPI AutoPay / e-NACH mandates with zero form typos | 90% | Low | 2 mos | Phase 1 |
| 25 | **CAMS / KFintech reverse feed ETL** | Auto-download, decrypt, validate, and load daily RTA files | 95% | Low | 1 mo | Phase 1 |
| 26 | **Failed SIP tracking & recovery** | Spot bounced SIPs fast and send 1-tap UPI catch-up links | 90% | Low | 1 mo | Phase 1 |
| 27 | **Commission reconciliation** | Match monthly trail payouts across 44 AMCs; catch shortfalls | 90% | Medium | 3 mos | Phase 2 |
| 28 | **Clawback & dispute drafting** | Flag unfair exit-load clawbacks and draft AMC RM dispute emails | 90% | Medium | 3 mos | Phase 2 |
| 29 | **Sub-distributor / IFA payouts** | Compute multi-tier trail splits, GST, and TDS accurately | 90% | Medium | 3 mos | Phase 2 |
| 30 | **Scheme master & NFO updates** | Parse AMC merger, ISIN, IDCW, and NFO circulars automatically | 95% | Low | 1 mo | Phase 1 |
| 31 | **Lumpsum, Switch & STP/SWP parsing** | Turn client email/WhatsApp requests into 2FA-approved BSE StAR orders | 85% | Medium | 3 mos | Phase 2 |
| 32 | **CAS PDF parsing for new prospects** | Extract external MF holdings from CAS PDFs into clean review sheets | 95% | Low | 1 mo | Phase 1 |
| 33 | **Client query & status bot** | Answer *"Where is my redemption?"* and *"Share my tax report"* 24/7 | 90% | Low | 2 mos | Phase 1 |
| 34 | **Quarterly portfolio review packs** | Generate plain-English XIRR and goal-progress summaries in seconds | 85% | Medium | 3 mos | Phase 3 |
| 35 | **Capital gains & ELSS tax packs** | Auto-prepare LTCG/STCG and Section 80C summaries every March | 95% | Low | 1 mo | Phase 1 |
| 36 | **SIP stoppage & step-up nudges** | Flag clients at risk of stopping SIPs or ready for annual step-ups | 85% | Low | 2 mos | Phase 2 |
| 37 | **ARN / EUIN / NISM renewal tracking** | Prevent order rejections by tracking advisor license expiries early | 95% | Low | 1 mo | Phase 1 |
| 38 | **AMFI suitability & mis-selling QA** | Check client communications for risk disclosures and suitability | 90% | Medium | 3 mos | Phase 2 |

</details>

<details>
<summary><strong>🛡️ Click to view all 14 Insurance Distribution Use Cases</strong></summary>

| # | Use Case | Plain-English Description | AI Potential | Complexity | Payback | Priority |
|---:|---|---|:---:|:---:|:---:|:---:|
| 39 | **Proposal form filling (up to 9 portals)** | Enter client details once; auto-fill across multiple insurer systems | 90% | Medium | 3 mos | Phase 2 |
| 40 | **Multi-insurer quote comparison** | Compare premiums, waiting periods, and co-pays side by side | 90% | Medium | 3 mos | Phase 2 |
| 41 | **Lead qualification & routing** | Score inbound inquiries and match clients to the right advisor | 85% | Low | 2 mos | Phase 1 |
| 42 | **Document collection & verification** | Collect ID, income, and medical docs via WhatsApp with instant checks | 90% | Low | 2 mos | Phase 1 |
| 43 | **Pre-underwriting health/risk check** | Spot missing lab disclosures before submission to avoid delays | 85% | Medium | 3 mos | Phase 3 |
| 44 | **90-day renewal management** | Start helpful renewal reminders at 90/30/7 days to protect persistency | 95% | Low | 2 mos | Phase 1 |
| 45 | **Policy endorsement automation** | Parse nominee/address/sum-insured changes and check required docs | 85% | Low | 2 mos | Phase 1 |
| 46 | **Commission reconciliation** | Match insurer PDF/Excel payout statements against issued policies | 90% | Medium | 3 mos | Phase 2 |
| 47 | **PoSP payout & TDS processing** | Calculate advisor commissions accurately across life/health/motor | 90% | Medium | 3 mos | Phase 2 |
| 48 | **Claim document completeness check** | Check hospital bills & discharge summaries before TPA submission | 90% | Low | 2 mos | Phase 1 |
| 49 | **TPA query decoding & response prep** | Translate cryptic TPA deficiency letters into clear action items | 85% | Medium | 3 mos | Phase 2 |
| 50 | **Proactive claim status updates** | Poll insurer/TPA portals and send reassuring client updates | 90% | Low | 2 mos | Phase 1 |
| 51 | **PoSP 15-hr training & license tracker** | Monitor IRDAI certifications and product eligibility automatically | 95% | Low | 1 mo | Phase 1 |
| 52 | **IRDAI returns & mis-selling QA** | Audit sales calls/chats for false guarantees; prep IRDAI filings | 85% | Medium | 3 mos | Phase 3 |

</details>

---

## ⚡ 7 Quick Wins You Can Start Next Week

If you want fast results with low risk and payback in **1–2 months**, start here:

1. **Email-to-Structured-Data** — Automatically read NSE/BSE/AMC circulars and update your team's calendar ([Playbook](playbooks/email-to-structured-data.md)).
2. **Contract Note QA** — Check 100% of daily contract notes for tax/brokerage mistakes instead of random spot checks.
3. **Friendly Client Reminders** — Automate margin alerts, SIP due reminders, and 90-day insurance renewal nudges.
4. **Failed SIP Recovery** — Detect bounced SIPs the same morning and send a 1-tap UPI catch-up link.
5. **CAMS / KFintech Reverse Feeds** — Auto-download, decrypt, and load morning mutual fund feeds before 9:30 AM.
6. **KYC Pre-Check Bot** — Tell clients in 15 seconds if their PAN photo is blurry *before* it enters your ops queue ([Playbook](playbooks/kyc-verification-agent.md)).
7. **Scheme Master & CAS Parsing** — Stop manually typing NFO/merger PDFs and new client CAS statements.

---

## 🛡️ Safety First: What AI Must NEVER Do Alone

AI is your fastest junior clerk—**never** your final decision-maker on high-stakes actions:

| Rule | Why It Protects Your Firm & Clients |
|---|---|
| 💰 **Hard Rupee Caps** | High-value breaks (e.g., `> ₹10 lakh` trade recon or `> ₹1 lakh` ledger adjustment) always require human sign-off. |
| 🏦 **No Email-Only Bank Changes** | Never change bank details, nominees, or DDPI from an email—require 2FA, IMPS penny-drop, eSign, and maker-checker. |
| 🚫 **Never Create New Positions Silently** | If an unmatched trade would create a new client holding, block auto-resolution and escalate immediately. |
| 🔍 **5% Daily Human QA + Auto-Fallback** | Audit 5% of auto-resolved cases daily; if accuracy drops below `98%`, pause automation automatically. |
| 🔐 **DPDPA 2023 Privacy** | Mask PAN/Aadhaar before cloud LLMs (or run open-source models on-prem) and keep 5–8+ year SEBI/IRDAI audit logs. |
| 🤝 **Empathy & Judgment Stay Human** | Disputed health claims, top client relationships, and SEBI inspection defenses belong to people. |

---

## 🗂️ Explore the Repository

```text
agentic-wealthops/
├── SKILL.md ........................... Installable AI Agent Skill (rules, localization & router)
├── README.md .......................... You are here — start here
├── GLOSSARY.md ........................ Every finance & AI term explained in plain English
├── CONTRIBUTING.md .................... How to improve this project
├── LICENSE.md ......................... Creative Commons CC BY-NC-SA 4.0
│
├── playbooks/ ......................... 5 end-to-end implementation blueprints
│   ├── trade-reconciliation-agent.md .. 3-way match, CCM, auctions + Python code
│   ├── kyc-verification-agent.md ...... PAN/Aadhaar/KRA/DigiLocker + penny-drop
│   ├── email-to-structured-data.md .... Circulars, corporate actions & client emails
│   ├── commission-reconciliation-agent.md Multi-AMC/insurer trail & clawback recon
│   └── regulatory-filing-agent.md ..... SEBI/IRDAI/Exchange returns with maker-checker
│
├── templates/ ......................... Ready-to-use planning & safety worksheets
│   ├── agent-design-brief.md .......... 1-page plain-English project spec
│   ├── guardrails-checklist.md ........ Pre-launch safety & compliance checklist
│   └── roi-calculator.md .............. Simple INR savings & payback calculator
│
├── examples/ .......................... Working starter code, prompts & schemas
│   ├── trade_recon_starter.py ......... Runnable Python demo (zero API keys needed)
│   ├── kyc_crosscheck_prompt.md ....... Production KYC prompt & JSON contract
│   └── email_triage_schema.json ....... Strict JSON Schema for BFSI email triage
│
└── docs/ .............................. 31 chapters across 7 core modules
    ├── 01-foundations/ ................ Landscape, why agentic AI now, Claude/Gemini/GPT/OSS
    ├── 02-broking-ops/ ................ Client lifecycle, trade ops, RMS, back-office, APs
    ├── 03-mf-distribution/ ............ Transactions, commissions, CAMS/KFintech, IFAs
    ├── 04-insurance-distribution/ ..... Proposals, 9-portal ops, claims, IRDAI/Bima Sugam
    ├── 05-agentic-architecture/ ....... 6 agent patterns, MCP tools, HITL, data pipelines
    ├── 06-implementation/ ............. Prioritization, build vs buy, prompts, testing, rollout
    └── 08-regulatory/ ................. SEBI, IRDAI, DPDPA 2023, Responsible AI
```

---

## 🤝 Contributing & License

- **Want to add an edge case or playbook?** Read [CONTRIBUTING.md](CONTRIBUTING.md) and open a PR or Issue.
- **License:** [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](LICENSE.md).
- **Attribution:** Originally created in [`balabommablock-cpu/agentic-wealthops`](https://github.com/balabommablock-cpu/agentic-wealthops) and adapted/expanded with an installable AI Agent Skill (`SKILL.md`), completed playbooks, templates, runnable examples, and plain-English documentation.

---

<div align="center">

**⭐ Star this repository if it helps your team save hours of manual operations work every week.**

</div>
