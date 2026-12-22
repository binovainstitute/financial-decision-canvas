import assert from "node:assert/strict";
import { evaluateFinancialDecision } from "./engine.mjs";

// Kasus 1: Sinyal Jebakan Kas Semu (terinspirasi pola NAYZ) -> wajib TUNDA / TOLAK
const trapCase = evaluateFinancialDecision({
  cashBalance: 1200_000_000,
  monthlyFixedCost: 220_000_000,
  monthlyRevenue: 300_000_000,
  grossMarginPct: 40,
  investmentCost: 500_000_000,
  isOneWayDoor: true,
  cashFromReceivablesOnly: true,
});
assert.equal(trapCase.verdict, "TUNDA / TOLAK");
assert.equal(trapCase.gates[2].pass, false);

// Kasus 2: Bisnis sehat, napas kas > 3 bulan, margin aman -> wajib LANJUT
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
assert.equal(healthyCase.verdict, "LANJUT");
assert.equal(healthyCase.passedCount, 5);

// Kasus 3: Kas cukup tapi payback lambat -> UJI KECIL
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
assert.equal(testSmallCase.verdict, "UJI KECIL (PINTU 2 ARAH)");

console.log("ALL 3 FINANCIAL DECISION CANVAS ENGINE TESTS PASSED!");
