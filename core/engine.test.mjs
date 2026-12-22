import assert from "node:assert/strict";
import { evaluateFinancialDecision } from "./engine.mjs";

// Case 1: Fake Cash Trap signal (inspired by NAYZ pattern) -> must return HOLD / REJECT
const trapCase = evaluateFinancialDecision({
  cashBalance: 1200_000_000,
  monthlyFixedCost: 220_000_000,
  monthlyRevenue: 300_000_000,
  grossMarginPct: 40,
  investmentCost: 500_000_000,
  isOneWayDoor: true,
  cashFromReceivablesOnly: true,
});
assert.equal(trapCase.verdict, "HOLD / REJECT");
assert.equal(trapCase.gates[2].pass, false);

// Case 2: Healthy business, > 3 months runway, safe margins -> must return PROCEED
const healthyCase = evaluateFinancialDecision({
  cashBalance: 1000_000_000,
  monthlyFixedCost: 150_000_000,
  monthlyRevenue: 500_000_000,
  grossMarginPct: 45,
  investmentCost: 250_000_000,
  isOneWayDoor: true,
  expectedMonthlyNetLift: 25_000_000,
  cashFromReceivablesOnly: false,
});
assert.equal(healthyCase.verdict, "PROCEED");
assert.equal(healthyCase.passedCount, 5);

// Case 3: Solid cash runway but slow payback -> must return SMALL PILOT (TWO-WAY DOOR)
const testSmallCase = evaluateFinancialDecision({
  cashBalance: 1000_000_000,
  monthlyFixedCost: 150_000_000,
  monthlyRevenue: 500_000_000,
  grossMarginPct: 45,
  investmentCost: 300_000_000,
  isOneWayDoor: false,
  expectedMonthlyNetLift: 10_000_000,
  cashFromReceivablesOnly: false,
});
assert.equal(testSmallCase.verdict, "SMALL PILOT (TWO-WAY DOOR)");

console.log("ALL 3 FINANCIAL DECISION CANVAS ENGINE TESTS PASSED!");
