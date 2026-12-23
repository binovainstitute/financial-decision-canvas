# Financial Metrics, Benchmarks & 2026 Indonesia Anchors

> Publisher: Binova Institute (PT Inovasi Berdampak Besar) | License: CC BY-SA 4.0

## 1. Core Operating & Liquidity Metrics (Mid-Market & SME Standard)

### Greg Crabtree Operating Benchmarks
- **Core Capital Target:** `2.0 x Monthly Operating Expenses` (pure cash + unused line of credit discipline, ideally held as unrestricted cash before taking owner distributions or funding expansion).
  - Note: Binova's **Financial Decision Canvas Gate 1** requires `>= 3.0 months` of mandatory monthly fixed costs remaining *after* capital outflow for strategic commitments.
- **Pre-Tax Profit Floor (The 10% New Breakeven):**
  - `<= 5%` Pre-Tax Profit: Survival / life-support zone (no margin for shocks; freeze non-essential expansion).
  - `10%` Pre-Tax Profit: **New Breakeven** (healthy minimum baseline to absorb tax, debt principal, and modest reinvestment).
  - `>= 15%` Pre-Tax Profit: Strong operating engine (ready for disciplined capital allocation).
- **Labor Efficiency Ratios (LER):**
  - **Gross Margin (Contribution) Basis:** `Gross Margin = Revenue - COGS (non-labor materials & direct pass-through)`.
  - **Direct Labor Efficiency Ratio (`dLER`):** `Gross Margin / Direct Labor Cost`
    - Rule of thumb: Services/Agencies typically target `>= 2.0x` to `2.5x`; Manufacturing/Distribution varies by automation, but falling `dLER` signals pricing erosion or labor bloat.
  - **Management Labor Efficiency Ratio (`mLER`):** `Contribution Margin (after Direct Labor) / Management & Admin Labor Cost`
    - Rule of thumb: Healthy mid-market firms typically target `>= 4.0x` to `5.0x` (avoid adding senior overhead before contribution margin supports it).

### Working Capital & Cash Conversion Cycle (CCC)
- `DSO (Days Sales Outstanding) = (Accounts Receivable / Annual Credit Sales) * 365`
- `DIO (Days Inventory Outstanding) = (Inventory / Annual COGS) * 365`
- `DPO (Days Payable Outstanding) = (Accounts Payable / Annual COGS) * 365`
- `CCC = DSO + DIO - DPO`
- **Interpretation:** Every additional day in CCC locks up `Daily Revenue (or COGS)` in cash. Growing revenue with a long positive CCC (e.g., DSO > 75 days) can bankrupt a profitable company ("growing broke").

### Capital Allocation & Earnings Quality (Buffett, Mauboussin, Damodaran)
- **Owner Earnings:** `Net Income + Depreciation & Amortization - Maintenance CapEx - Incremental Working Capital Required`
- **Quality of Income (`QoI`):** `Operating Cash Flow (OCF) / Net Income`
  - `>= 1.0x` (with positive Net Income): Healthy cash conversion.
  - `< 0.8x`: Paper profit warning (cash stuck in receivables/inventory).
  - Positive OCF with Negative Net Income: Screen immediately for the **Fake Cash Trap** (one-off receivables collection or asset liquidation masking operating losses).
- **Value Spread:** `ROIC (or ROE) - WACC`
  - Positive spread `> +2.0%`: Value-creating growth.
  - Spread `<= 0.0%`: Growth destroys shareholder value; fix margins or asset turns before scaling.

## 2. Standard 3-Scenario Stress-Test Multipliers

When running sensitivity analysis (default in `scripts/fdc_calc.py` unless the user specifies custom stress parameters):

| Scenario | Monthly Revenue | Gross Margin (GPM) | Capital Outlay (`investmentCost`) | Incremental Net Lift |
| :--- | :--- | :--- | :--- | :--- |
| **Bear (Downside)** | `-20%` | `-3.0 percentage points` | `+15%` (cost overrun) | `-40%` |
| **Base (Plan)** | `0%` (as stated) | `0.0 pp` (as stated) | `0%` (as stated) | `0%` (as stated) |
| **Bull (Upside)** | `+15%` | `+2.0 percentage points` | `0%` (disciplined) | `+25%` |

**Decision Rule on Scenarios:** A **One-Way Door** commitment should ideally survive the **Bear** scenario without breaching `1.5 months` of cash runway. If Bear pushes post-decision cash below `1.5 months` (or negative), redesign into a **Two-Way Door** pilot or **HOLD / REJECT**.

## 3. Indonesia 2026 Regulatory, Tax & Banking Anchors

Apply these verified Indonesian baseline anchors ONLY when the user's business operates in Indonesia (or uses IDR). Always state the reference date (`Dec 2026`) and recommend live verification if market rates have shifted since then.

### Interest Rates & Cost of Debt (Bank Indonesia & OJK, Dec 2026)
- **BI-Rate (Benchmark Policy Rate):** `6.25%` (as of 16 Dec 2026; raised from `6.00%` in Nov 2026 and `5.75%` in Oct 2026).
- **SBDK (Suku Bunga Dasar Kredit / Prime Lending Rate):** Headline average around `9.08%` (`HPDK ~3.48%` + `OHC ~3.66%` + `margin ~1.80% to 2.10%`).
- **Actual Effective Lending Rate (`SBK`):** `SBK = SBDK + Risk Premium`. Mid-market and SME working capital or investment loans typically price in the `10.5% to 14.5%` range depending on collateral and credit profile.
- **WACC / Hurdle Rate Sanity Check (Indonesia IDR):**
  - Do not accept a `6% to 8%` WACC for a private Indonesian SME when risk-free SBN yields sit near `6.5% to 7.2%` and bank borrowing costs exceed `10%`.
  - Practical private mid-market IDR hurdle rate: typically `12% to 16%` (higher for early-stage or uncollateralized ventures).

### Tax Transition & Cash-Flow Timing (DJP / Ministry of Finance, 2026)
- **UMKM Final Tax to Corporate Income Tax Transition (`PP No. 20 Tahun 2026`):**
  - Effective 22 April 2026 (amending `PP 55/2022`), governing the `0.5%` Final Income Tax regime for taxpayers with gross annual turnover `<= IDR 4.8 Billion`.
  - **Cliff Risk Check:** When a business crosses `IDR 4.8 Billion` annual revenue (or its statutory time window expires), it transitions to regular **Corporate Income Tax (`PPh Badan`)** at the `22%` statutory rate, with the **Article 31E (`Pasal 31E`)** 50% rate reduction (effective `11%` on the taxable income proportion corresponding to the first `IDR 4.8B` of gross turnover, for companies with total gross turnover `<= IDR 50B`).
  - **Decision Impact:** Always check whether a proposed expansion pushes a company across the `IDR 4.8B` PKP / Corporate Tax threshold, requiring formal bookkeeping, monthly `PPh 25` installments, and VAT compliance.
- **Value Added Tax (`PPN`) & Coretax Timing (`PMK 131/2024` & `PMK 11/2025`):**
  - Statutory VAT rate is `12%`, applied to `11/12` of the tax base (`DPP Nilai Lain`) for non-luxury B2B/general goods and services, resulting in an **effective VAT rate of `11%`** (luxury goods taxed at full `12%`).
  - **Cash-Flow Trap:** Under Coretax administration, Output VAT (`PPN Keluaran`) is often due before slow B2B customers (e.g., 60 to 90 day DSO) settle invoices. Treat Output VAT collected as **restricted cash**, never as unrestricted operating runway.

## 4. Live-Search Freshness Trigger

If the user asks for current central bank rates, bond yields, stock/sector WACC, or recent tax rule changes in any country outside the verified December 2026 Indonesian anchors above (or after December 2026), run live web search to verify current figures and cite the retrieved source date explicitly.
