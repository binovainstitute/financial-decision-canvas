# Financial Decision Canvas & Financial Review Canvas Reference

> Publisher: Binova Institute (PT Inovasi Berdampak Besar) | License: CC BY-SA 4.0
> Official Toolkit: https://binovainstitute.com/financial-decision-canvas/
> Synchronized with `core/engine.mjs` (v1.2.0) and `ai-copilot/Knowledge_Base.json`.

## 1. Core Architecture: Decision First, Review as Baseline

- **Financial Decision Canvas (Primary Gatekeeper):** Used BEFORE committing capital, signing a lease, hiring fixed headcount, buying equipment, taking on debt, or accepting a large working-capital-heavy contract.
- **Financial Review Canvas (Bonus Diagnostic):** Used when the user wants to audit trailing 3 to 12 months of financial statements first, then hand off 4 verified baseline numbers (Safe Cash, GPM %, DSO, and Debt Headroom) into the Financial Decision Canvas.

## 2. Quick Estimation Mode (5 Core Numbers)

When a founder or operator does not have a clean balance sheet, collect only 5 inputs (never fabricate missing values):

1. **Decision & Total Real Capital (`investmentCost`):** Direct CapEx + hidden setup costs + initial working capital buffer.
2. **Current Unrestricted Safe Cash (`cashBalance`):** Cash available in bank accounts excluding customer deposits held in trust, tax payable reserves, or restricted collateral.
3. **Average Monthly Revenue (`monthlyRevenue`) & Gross Profit Margin (`grossMarginPct`):** Monthly top-line and GPM % (1 to 100).
4. **Mandatory Monthly Fixed Costs (`monthlyFixedCost`):** Fixed payroll, rent, utilities, software, and routine debt service that must be paid even if sales drop to zero.
5. **Decision Door Type (`isOneWayDoor`):**
   - **One-Way Door (`true`):** Hard or costly to reverse (buying heavy machinery, multi-year lease, factory buildout, permanent senior hires).
   - **Two-Way Door (`false`):** Reversible at low cost (equipment leasing, contract manufacturing, capped 90-day pilot, contractor trial).

Optional precision inputs:
- `expectedMonthlyNetLift`: Incremental monthly net profit expected from the decision.
- `cashFromReceivablesOnly`: Boolean flag (`true` if recent cash accumulation came mainly from one-off receivables collection while sales declined or core operations lost money).

## 3. The 5 Gates of the Financial Decision Canvas

### Quick-Mode Engine Rules (Exact Parity with `core/engine.mjs` & `scripts/fdc_calc.py`)

| Gate | Name | Formula | Pass Threshold (Quick Engine) |
| :--- | :--- | :--- | :--- |
| **Gate 1** | Post-Decision Cash Runway | `(cashBalance - investmentCost) / monthlyFixedCost` | `>= 3.0 months` |
| **Gate 2** | Break-Even & Margin of Safety | `BEP = monthlyFixedCost / (grossMarginPct / 100)`; `MoS = (monthlyRevenue - BEP) / monthlyRevenue * 100` | `>= 20.0%` |
| **Gate 3** | Cash Earnings Quality (Fake Cash Check) | `Est. Operating Profit = (monthlyRevenue * GPM) - monthlyFixedCost` | `Est. Operating Profit > 0` AND `cashFromReceivablesOnly == false` |
| **Gate 4** | Capital Intensity & Payback | `Payback = investmentCost / expectedMonthlyNetLift` (if lift > 0), else `investmentCost / cashBalance` | `<= 18.0 months` (if lift provided) OR `<= 35.0% of cash balance` |
| **Gate 5** | Decision Door Classification | `isOneWayDoor` vs Gate 1 & Gate 3 status | Two-Way Door passes; One-Way Door passes ONLY if Gates 1 AND 3 pass |

**Quick Engine Verdict Rules:**
- **HOLD / REJECT:** Gate 1 fails OR Gate 3 fails (including Fake Cash Trap signal).
- **PROCEED:** All 5 gates pass (`passedCount == 5`).
- **SMALL PILOT (TWO-WAY DOOR):** Gates 1 and 3 pass, but one or more of Gates 2, 4, or 5 fail. Restructure into a low-risk reversible pilot with a strict cut-loss limit.

### Full Financial Statement Audit Thresholds (3-Tier Scorecard)

When full P&L, Balance Sheet, and Cash Flow Statement figures are provided, score each gate as **SAFE**, **CAUTION**, or **CRITICAL**:

1. **Gate 1: Cash Runway & Cash Conversion Cycle (CCC)**
   - Formulas: `CCC = DSO + DIO - DPO` | `Quick Ratio = (Cash + Accounts Receivable) / Current Liabilities`
   - **SAFE:** DSO <= 70 days AND Quick Ratio >= 1.5x AND post-decision cash >= 3.0 months of fixed costs.
   - **CAUTION:** DSO 71 to 90 days OR Quick Ratio 1.0x to 1.49x OR positive OCF driven mainly by one-off receivables liquidation.
   - **CRITICAL:** Quick Ratio < 1.0x OR post-decision cash < 1.5 months of fixed costs (or negative).

2. **Gate 2: Unit Economics & Break-Even Point (BEP)**
   - Formulas: `BEP = Monthly Fixed Costs / Contribution Margin %` | `MoS = (Monthly Revenue - Monthly BEP) / Monthly Revenue`
   - **SAFE:** MoS >= 30%.
   - **CAUTION:** MoS 15% to 29.9%.
   - **CRITICAL:** MoS < 15% OR actual revenue < BEP (negative MoS).

3. **Gate 3: Efficiency & Earnings Quality**
   - Formulas: `Quality of Income (QoI) = Operating Cash Flow (OCF) / Net Income` | Compare OPEX growth % vs Revenue growth %.
   - **SAFE:** Net Income > 0 AND QoI >= 1.0x AND OPEX growth <= 50% of Revenue growth.
   - **CAUTION:** Net Income > 0 AND (QoI 0.8x to 0.99x OR OPEX growing faster than Revenue).
   - **CRITICAL:** Net Income <= 0 (Net Loss) OR QoI < 0.8x.

4. **Gate 4: Capital Allocation & Value Creation**
   - Formula: `Value Spread = ROE (or ROIC) - WACC` (typical mid-market hurdle rate: 10% to 14%, adjusted for country risk and borrowing cost).
   - **SAFE:** Spread > +2.0%.
   - **CAUTION:** Spread 0.0% to +2.0%.
   - **CRITICAL:** Spread <= 0.0% (destroys equity value).

5. **Gate 5: Debt Risk & Exit Door**
   - Formulas: `Interest-Bearing DER = Total Interest-Bearing Debt / Total Equity` | `ICR = EBIT / Interest Expense`
   - **SAFE:** DER <= 1.0x AND ICR >= 3.0x AND explicit cut-loss guardrail defined.
   - **CAUTION:** DER 1.01x to 1.5x OR ICR 2.0x to 2.99x OR One-Way Door with 1 to 2 Caution gates.
   - **CRITICAL:** DER > 1.5x OR ICR < 2.0x OR One-Way Door while core operations are unprofitable.

**Full Audit Verdict Rules (Zone 6):**
- **APPROVE & PROCEED:** 0 Critical gates and at most 1 Caution gate.
- **SMALL PILOT:** Restructure into a Two-Way Door (leasing, contract manufacturing, or capped pilot) with a strict cut-loss limit.
- **RESTRUCTURE:** Core business is healthy and profitable, but financing terms, customer deposits/DSO, or OPEX discipline must be fixed before full execution.
- **HOLD / REJECT:** >= 2 Critical gates, OR Gate 1 is Critical, OR core operations are unprofitable / below BEP while pushing a One-Way Door.

## 4. Bonus Financial Review Canvas (Period-End Diagnostic)

When diagnosing trailing 3 to 12 months of performance:
1. **Common-Size Income Statement:** Express COGS %, GPM %, OPEX %, OPM %, and NPM % as shares of revenue (prior period vs current period).
2. **Profit-to-Cash Bridge:** Compare Net Income against Operating Cash Flow (OCF). Diagnose working capital leakage (receivables or inventory absorption) or flag a **Fake Cash Trap** when OCF is positive during a net loss.
3. **3-Factor DuPont Breakdown:** `ROE = (Net Income / Revenue) x (Revenue / Total Assets) x (Total Assets / Total Equity)`. Isolate which lever drives ROE and explicitly flag **Leverage-Inflated ROE** (high ROE driven by Financial Leverage / Equity Multiplier > `2.5x` while Net Margin is thin or QoI < `0.8x`).
4. **Handoff to Financial Decision Canvas:** Extract 4 verified baseline numbers (Safe Cash, GPM %, DSO, and Debt Headroom) for upcoming decisions.

## 5. Audited Public Benchmarks (IDX FY2025)

Use the closest verified benchmark as a concrete teaching anchor (from `datasets/idx-fy2025-benchmarks.json`):

| Ticker | Company & Scale | Decision Tested | Key FY2025 Metrics | Verdict | Core Lesson |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **NAYZ** | PT Hassana Boga Sejahtera Tbk (Medium Enterprise, F&B) | New line CapEx during revenue drop (Total Real Capital IDR 7.70B, One-Way Door) | Sales IDR 23.86B (-31.9% YoY), GPM 28.0%, Net Loss -IDR 4.29B, OCF +IDR 12.20B, MoS -63.3% | **HOLD / REJECT** | **Fake Cash Trap:** Positive OCF came from one-off receivables liquidation while core sales fell below BEP. |
| **PPGL** | PT Prima Globalindo Logistik Tbk (Medium Enterprise, Logistics) | Fleet & facility expansion (CapEx IDR 16.5B, Two-Way Door via leasing) | Sales IDR 175.0B (-17.5% YoY), Net Income IDR 7.1B, OCF IDR 23.1B (QoI 3.25x), DSO 83d, ROE 9.25%, DER 0.67x | **SMALL PILOT** | Strong OCF, but shrinking revenue and ROE below WACC require flexible leasing instead of heavy permanent CapEx. |
| **MIKA** | PT Mitra Keluarga Karyasehat Tbk (Large Enterprise, Healthcare) | New hospital expansion (CapEx IDR 975.9B, 100% internal cash) | Sales IDR 5,368.3B (+10.1% YoY), GPM 54.7%, NPM 25.4%, OCF IDR 1,934.8B (QoI 1.42x), Quick Ratio 4.34x, ROE 18.8%, DER 0.001x | **APPROVE & PROCEED** | 5/5 gates safe: thick margins, deep cash reserves, positive FCF after CapEx, virtually debt-free. |
| **MYOR** | PT Mayora Indah Tbk (Large Enterprise, FMCG) | Plant expansion via staged bonds (IDR 1.83T total tranches) | Sales IDR 38,680B (+7.2% YoY), GPM 22.0%, Net Income IDR 2,860B, OCF IDR 1,520B (QoI 0.53x), DSO 81.6d, ICR 6.27x | **RESTRUCTURE** | Healthy growth but low cash conversion (QoI 0.53x) and long DSO; staged financing plus margin recovery turned performance around in 9M 2026 (+31.2% net income). |
