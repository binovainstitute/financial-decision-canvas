/**
 * Binova Financial Decision Canvas - Core 5-Gate Evaluation Engine (v1.1.0)
 * Copyright 2026 Binova Institute (PT Inovasi Berdampak Besar)
 * Licensed under the Apache License, Version 2.0 (see LICENSE-CODE-APACHE-2.0.txt & NOTICE)
 * https://binovainstitute.com/financial-decision-canvas/
 */

/**
 * Evaluate a business decision using the 5-Number Quick Estimation Mode.
 * @param {Object} input
 * @param {number} input.cashBalance - Current unrestricted cash balance (in your operating currency)
 * @param {number} input.monthlyFixedCost - Mandatory monthly fixed operating cost / burn
 * @param {number} input.monthlyRevenue - Average monthly revenue
 * @param {number} input.grossMarginPct - Gross Profit Margin percentage (1-100), e.g., 40 for 40%
 * @param {number} input.investmentCost - Total capital required for the planned decision / expansion
 * @param {boolean} [input.isOneWayDoor=true] - Is the decision hard or costly to reverse (One-Way Door)?
 * @param {number} [input.expectedMonthlyNetLift=0] - Expected incremental monthly net profit (optional)
 * @param {boolean} [input.cashFromReceivablesOnly=false] - Was recent cash inflow driven mainly by one-off receivables collection?
 */
export function evaluateFinancialDecision(input) {
  const {
    cashBalance,
    monthlyFixedCost,
    monthlyRevenue,
    grossMarginPct,
    investmentCost,
    isOneWayDoor = true,
    expectedMonthlyNetLift = 0,
    cashFromReceivablesOnly = false,
  } = input;

  if (monthlyFixedCost <= 0) {
    throw new Error("monthlyFixedCost must be greater than 0.");
  }
  if (grossMarginPct <= 0 || grossMarginPct > 100) {
    throw new Error("grossMarginPct must be between 1 and 100.");
  }

  const marginRatio = grossMarginPct / 100;
  const cashAfterDecision = cashBalance - investmentCost;
  const runwayMonthsAfter = cashAfterDecision / monthlyFixedCost;

  // Gate 1: Minimum 3.0 months of cash runway remaining after capital outflow
  const gate1Pass = runwayMonthsAfter >= 3.0;

  // Gate 2: Break-Even Point & Margin of Safety (>= 20%)
  const breakEvenRevenue = monthlyFixedCost / marginRatio;
  const marginOfSafetyPct =
    monthlyRevenue > 0 ? ((monthlyRevenue - breakEvenRevenue) / monthlyRevenue) * 100 : -100;
  const gate2Pass = marginOfSafetyPct >= 20;

  // Gate 3: Cash Earnings Quality (Fake Cash Trap detection)
  const monthlyGrossProfit = monthlyRevenue * marginRatio;
  const estimatedOperatingProfit = monthlyGrossProfit - monthlyFixedCost;
  const gate3Pass = estimatedOperatingProfit > 0 && !cashFromReceivablesOnly;

  // Gate 4: Capital Allocation & Payback (<= 18 months if lift is provided, else <= 35% of cash)
  const paybackMonths =
    expectedMonthlyNetLift > 0 ? investmentCost / expectedMonthlyNetLift : null;
  const gate4Pass = paybackMonths === null ? investmentCost <= cashBalance * 0.35 : paybackMonths <= 18;

  // Gate 5: Decision Door Classification (One-Way Door requires passing Gates 1 & 3)
  const gate5Pass = !isOneWayDoor || (gate1Pass && gate3Pass);

  const gates = [
    {
      gate: 1,
      name: "Post-Decision Cash Runway",
      pass: gate1Pass,
      metric: `${runwayMonthsAfter.toFixed(1)} months`,
      threshold: ">= 3.0 months",
    },
    {
      gate: 2,
      name: "Break-Even & Margin of Safety",
      pass: gate2Pass,
      metric: `${marginOfSafetyPct.toFixed(1)}%`,
      threshold: ">= 20.0%",
    },
    {
      gate: 3,
      name: "Cash Earnings Quality (Fake Cash Check)",
      pass: gate3Pass,
      metric: cashFromReceivablesOnly
        ? "Receivables-Driven Cash Alert"
        : estimatedOperatingProfit > 0
          ? "Operating Profit Positive"
          : "Operating Loss",
      threshold: "Positive operating profit & not receivables-only cash",
    },
    {
      gate: 4,
      name: "Capital Intensity & Payback",
      pass: gate4Pass,
      metric:
        paybackMonths !== null
          ? `${paybackMonths.toFixed(1)} months`
          : `${((investmentCost / Math.max(1, cashBalance)) * 100).toFixed(1)}% of cash`,
      threshold: paybackMonths !== null ? "<= 18 months" : "<= 35% of cash balance",
    },
    {
      gate: 5,
      name: "Decision Door Classification",
      pass: gate5Pass,
      metric: isOneWayDoor ? "One-Way Door (Hard to Reverse)" : "Two-Way Door (Reversible Pilot)",
      threshold: "One-Way Door must pass Gates 1 & 3",
    },
  ];

  const passedCount = gates.filter((g) => g.pass).length;

  let verdict = "HOLD / REJECT";
  let summary =
    "Cash leakage risk is too high. Pause the commitment and strengthen cash runway or operating margins first.";

  if (!gate1Pass || !gate3Pass) {
    verdict = "HOLD / REJECT";
    summary = cashFromReceivablesOnly
      ? "Fake Cash Trap signal detected (cash inflow driven by one-off receivables collection). Do not fund permanent expansion."
      : "Post-decision cash runway falls below 3.0 months or core operations are not generating healthy operating profit.";
  } else if (passedCount === 5) {
    verdict = "PROCEED";
    summary = "All five gates passed. This decision is in the safe zone for execution.";
  } else {
    verdict = "SMALL PILOT (TWO-WAY DOOR)";
    summary =
      "Cash foundation is adequate, but one or more gates need reinforcement. Restructure into a low-risk reversible pilot with a strict cut-loss limit.";
  }

  return {
    verdict,
    passedCount,
    totalGates: 5,
    summary,
    metrics: {
      cashAfterDecision,
      runwayMonthsAfter: Number(runwayMonthsAfter.toFixed(2)),
      breakEvenRevenue: Math.round(breakEvenRevenue),
      marginOfSafetyPct: Number(marginOfSafetyPct.toFixed(2)),
      estimatedOperatingProfit: Math.round(estimatedOperatingProfit),
      paybackMonths: paybackMonths !== null ? Number(paybackMonths.toFixed(2)) : null,
    },
    gates,
    attribution:
      "Financial Decision Canvas by Binova Institute (https://binovainstitute.com/financial-decision-canvas/)",
  };
}
