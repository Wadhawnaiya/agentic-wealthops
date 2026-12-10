# Template: WealthOps AI ROI Calculator

> Estimate whether an automation use case is a **Quick Win (< 6 months payback)** or a **Strategic Bet (6–18 months)** in simple INR numbers.

## Step 1: Monthly Cost Today (Manual Process)
| Item | Formula / Input | Your Number (₹) |
|---|---|---|
| People on this task (`P_before`) | Number of full-time ops staff | `e.g., 10` |
| Monthly loaded cost per person (`C_person`) | Salary + benefits + seat cost (e.g., ₹45,000) | `₹45,000` |
| **Total Monthly Cost Today** | `P_before × C_person` | **`₹4,50,000`** |

## Step 2: Monthly Cost After AI Agent
| Item | Formula / Input | Your Number (₹) |
|---|---|---|
| People retained for exception review (`P_after`) | Usually 10–20% of `P_before` | `e.g., 2` |
| Retained staff cost | `P_after × C_person` | `₹90,000` |
| Monthly LLM API + OCR cost | Rules handle ~70–85%; LLM handles exceptions | `₹25,000` |
| Cloud hosting / monitoring / WhatsApp API | Infra overhead | `₹15,000` |
| **Total Monthly Cost After** | Sum of above | **`₹1,30,000`** |

## Step 3: Savings & Payback Period
| Metric | Formula | Example Result |
|---|---|---|
| **Monthly Net Savings** | `Cost Today - Cost After` | `₹3,20,000 / month` |
| **Annual Net Savings** | `Monthly Savings × 12` | `₹38,40,000 / year` |
| **One-Time Build Cost** | Engineering + Integration + Testing + Training | `₹6,00,000` |
| **Payback Period (Months)** | `Build Cost ÷ Monthly Savings` | **`1.9 months` (Quick Win!)** |

## Non-Dollar Bonus Value (Often Larger Than Headcount)
- Avoided SEBI / exchange / IRDAI penalty for missed deadlines or wrong reporting
- Faster client onboarding = higher conversion (fewer drop-offs during KYC)
- Faster SIP bounce recovery = preserved trail AUM over 5–10 years
- Zero overtime burnout during market volatility or expiry days
