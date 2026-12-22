# Binova AI Prompt Playbook: Smart Financial Decision Kit (FDC + FRC 2027)

A curated set of **7 copy-paste prompts** for **Gemini, ChatGPT, Claude, and DeepSeek**. Designed so business owners, executives, and finance teams can run structured stress-tests using **Binova Institute's 5-Gate Financial Decision Canvas** and **Bonus Financial Review Canvas**.

> **Language Tip:** All prompts below default to English. You can also reply or paste data in any language (including Bahasa Indonesia) and the AI Copilot will automatically match your language.
> **Quick Privacy Tip:** Before pasting figures or uploading PDF/Excel statements to a public AI chat, mask specific bank names, account numbers, tax IDs, and client or employee names (use labels like "Client A" or "Supplier B" and rounded currency units).

## Prompt 1: 5-Minute Quick Estimation Mode (No Full Balance Sheet Needed)
*Best for founders and SMEs without a clean Balance Sheet who want to stress-test 1 decision today.*

```text
Act as a senior CFO advisor using the Binova Financial Decision Canvas (FDC) framework. I do not have a complete Balance Sheet yet, so use Quick Estimation Mode (5 Core Numbers).

Here is my business data and the decision I want to test:
1. Business decision: [e.g., Buy a new machine / Open a 2nd branch / Accept a 60-day payment-term PO]
2. Total real capital required (including hidden costs & initial working capital): [amount]
3. Current unrestricted safe cash balance: [amount]
4. Average monthly revenue: [amount] | Estimated Gross Profit Margin (GPM): [%]
5. Mandatory monthly fixed costs (payroll, rent, utilities, routine installments): [amount]
6. Decision door type: [One-Way Door (hard to reverse) / Two-Way Door (can lease or run a small pilot)]

Your tasks:
1. Calculate Monthly Break-Even Point (BEP), Margin of Safety (%), and post-decision cash runway (in months).
2. Assign a sharp status (SAFE / CAUTION / CRITICAL) for cash runway, break-even safety, and exit-door risk.
3. Lock 1 decisive verdict: APPROVE & PROCEED, SMALL PILOT, RESTRUCTURE, or HOLD / REJECT.
4. If it is not ready for full execution, propose 2 ways to convert this into a cash-light Two-Way Door pilot with 1 measurable cut-loss trigger.
```

## Prompt 2: Full 5-Gate Financial Decision Canvas Audit (CapEx / Expansion / Debt)
*Best for mid-sized and large companies with Income Statement, Cash Flow, and Balance Sheet data.*

```text
Act as a senior CFO applying the 5-Gate Binova Financial Decision Canvas (FDC). Do not be overly polite; stress-test my decision strictly and objectively.

ZONE 0 - DECISION:
- Plan: [describe decision]
- Headline CapEx / Initial Outlay: [amount] | Hidden Costs & Working Capital: [amount]
- Funding Source: [Internal Cash / Bank Loan / Leasing / Investor]
- Door Type: [One-Way Door / Two-Way Door]

LATEST FINANCIAL DATA (Period: [specify period]):
- Revenue: [amount] (Prior period: [amount])
- COGS: [amount] | OPEX (Fixed / Operating Expenses): [amount]
- Operating Profit (EBIT): [amount] | Interest Expense: [amount] | Net Income: [amount]
- Operating Cash Flow (OCF): [amount]
- Cash & Equivalents: [amount] | Accounts Receivable: [amount] | Inventory: [amount] | Accounts Payable: [amount]
- Current Liabilities: [amount] | Total Interest-Bearing Debt: [amount] | Total Equity: [amount]
- Benchmark Cost of Capital (WACC): [e.g., 12%]

Your tasks:
1. Calculate mandatory metrics per gate: G1 (DSO, DIO, DPO, CCC, Quick Ratio), G2 (GPM, BEP, Margin of Safety), G3 (NPM, Quality of Income = OCF/Net Income, OPEX discipline), G4 (ROE & Value Spread vs WACC), G5 (Interest-Bearing DER & Interest Coverage Ratio).
2. Display a 5-Gate Scorecard Table (SAFE / CAUTION / CRITICAL).
3. Lock 1 Final Verdict (APPROVE & PROCEED / SMALL PILOT / RESTRUCTURE / HOLD / REJECT) and explain which gate drove the decision.
4. List 3 mandatory conditions to complete over the next 30 days before committing full capital.
```

## Prompt 3: Bonus Financial Review Canvas Diagnostic (Common-Size, Profit-to-Cash & DuPont)
*Best for quarterly reviews or year-end closing before setting next year's budget.*

```text
Run a period-end financial diagnostic using the Binova Financial Review Canvas (FRC) on my business data below:

- Prior Period (Last Year): Revenue [X], COGS [X], OPEX [X], Net Income [X], OCF [X], Total Assets [X], Equity [X].
- Current Period (This Year): Revenue [Y], COGS [Y], OPEX [Y], Net Income [Y], OCF [Y], Receivables [Y], Cash [Y], Interest-Bearing Debt [Y], Total Assets [Y], Equity [Y].

Present your analysis in 4 concise sections:
1. Common-Size & Leakage Detection: Calculate shifts in COGS% and OPEX% of revenue in both currency and percentage terms. Where is the largest margin leak?
2. Profit-to-Cash Bridge: Compute Quality of Income (OCF / Net Income). If OCF trails Net Income, trace whether cash is stuck in receivables or inventory. If OCF is positive while the business is losing money (like the NAYZ Fake Cash Trap), issue a hard warning.
3. 3-Factor DuPont Breakdown (ROE = NPM x Asset Turnover x Leverage): Which lever is pulling ROE down?
4. Handoff Box to Financial Decision Canvas: Summarize 4 baseline numbers (Safe Cash, GPM%, DSO, and Debt Headroom) to test next year's expansion plans.
```

## Prompt 4: Fake Cash Trap Detector (Inspired by the NAYZ Case)
*Use when your bank balance looks comfortable, yet sales are slowing or margins are thinning.*

```text
My business cash balance looks thick enough to fund expansion or new assets, but I am concerned about falling into a "Fake Cash Trap" (similar to the audited NAYZ case where OCF was +IDR 12.2B from one-off receivables collection even though revenue dropped -31.9% and net income was -IDR 4.29B).

Here is my situation over the past 6 months:
- 6-month revenue trend: [growing / flat / down ...%]
- Estimated trailing net profit or loss: [amount]
- Operating cash inflows: [amount]
- Largest source of cash inflow this month: [recurring sales / collecting old receivables / clearing old stock / project deposits / loan]
- Planned major expenditure: [amount] for [purpose]

Give me an honest audit: is my cash balance coming from a healthy profit engine or one-off cash liquidation? If it is a Fake Cash Trap, what is the maximum safe capital I should spend this month?
```

## Prompt 5: Stress-Test Simulator & "Restructure" Engineering (One-Way -> Two-Way Door)
*Use when your initial Financial Decision Canvas result is CAUTION or CRITICAL and you want a safer structure.*

```text
My planned business decision ([describe plan & capital amount]) just received a [RESTRUCTURE / HOLD] status on the Binova Financial Decision Canvas due to issues in [list red/yellow gates, e.g., high DSO / thin cash runway / high BEP].

Run a 3-scenario stress-test (Bear: revenue -25%, Base: on target, Bull: +15%) and help me re-engineer the structure:
1. How can we break this One-Way Door commitment into a Two-Way Door pilot costing at most 20% of the original outlay?
2. What customer deposit terms or supplier payment-term extension (DPO) are needed so 120-day cash flow never turns negative?
3. Define 3 Go/No-Go KPI gates for the first 60 days: if hit, scale up; if missed, trigger an immediate cut-loss.
```

## Prompt 6: Boardroom / Bank / Investor Pitch Sparring Partner
*Use before a high-stakes presentation to prepare for the toughest questions.*

```text
I am about to present a decision ([describe decision & capital amount]) to [Business Partners / Board of Directors / Bank / Investors] using these Financial Decision Canvas results: [paste your FDC summary].

Act as a highly skeptical investment/credit committee member:
1. Ask the 5 sharpest, toughest questions they are most likely to raise regarding cash runway, break-even safety, or repayment risk.
2. Help me craft calm, honest, numbers-backed answers for each question, paired with a concrete cut-loss mitigation plan.
```

## Prompt 7: Financial Statement Extractor (Upload PDF / Excel / Photo -> FDC Table)
*Use when uploading an Income Statement, Balance Sheet, or Cash Flow Statement directly into an AI chat.*

```text
I am uploading my anonymized business financial statements. Please extract the following figures into a clean table ready to copy into the Binova Financial Decision Canvas and Bonus Financial Review Canvas:
1. Net Revenue (Prior Period & Current Period)
2. COGS & Gross Profit (plus GPM%)
3. Operating Expenses (OPEX) & Operating Profit (EBIT)
4. Interest Expense & Net Income / Loss (plus NPM%)
5. Operating Cash Flow (OCF) & Capital Expenditure (CapEx)
6. Cash & Equivalents, Accounts Receivable, Inventory, Accounts Payable, Current Liabilities, Interest-Bearing Debt, Total Assets, and Total Equity.

If any line item is absent from the document, write "NOT AVAILABLE" (never guess). Once extraction is complete, ask me which business decision I want to test with these numbers.
```
