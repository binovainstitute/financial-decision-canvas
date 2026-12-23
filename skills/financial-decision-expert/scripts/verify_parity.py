#!/usr/bin/env python3
"""
Cross-language parity test runner for Binova Financial Decision Expert.
Asserts 100% identical outputs between core/engine.mjs (Node.js) and
skills/financial-decision-expert/scripts/fdc_calc.py (Python 3).

Licensed under the Apache License, Version 2.0.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from fdc_calc import (
    evaluate_financial_decision,
    evaluate_operating_health,
    evaluate_scenarios,
)

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[2]
ENGINE_MJS = REPO_ROOT / "core" / "engine.mjs"
TEST_CASES_JSON = SCRIPT_DIR / "test_cases.json"


def run_node_engine(payload: dict) -> dict:
    node_code = (
        f"import {{ evaluateFinancialDecision }} from {json.dumps(str(ENGINE_MJS))};"
        f"const input = {json.dumps(payload)};"
        "console.log(JSON.stringify(evaluateFinancialDecision(input)));"
    )
    proc = subprocess.run(
        ["node", "--input-type=module", "-e", node_code],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(proc.stdout)


def main() -> int:
    suite = json.loads(TEST_CASES_JSON.read_text(encoding="utf-8"))
    cases = suite["cases"]

    for case in cases:
        cid = case["id"]
        inp = case["input"]
        py_res = evaluate_financial_decision(inp)
        js_res = run_node_engine(inp)

        if py_res != js_res:
            print(f"PARITY MISMATCH in {cid}!", file=sys.stderr)
            print("Python:", json.dumps(py_res, indent=2), file=sys.stderr)
            print("Node:  ", json.dumps(js_res, indent=2), file=sys.stderr)
            return 1

        assert py_res["verdict"] == case["expectedVerdict"], f"{cid}: unexpected verdict {py_res['verdict']}"
        if "expectedPassedCount" in case:
            assert py_res["passedCount"] == case["expectedPassedCount"], f"{cid}: unexpected passedCount"
        if "expectedGate1Pass" in case:
            assert py_res["gates"][0]["pass"] is case["expectedGate1Pass"], f"{cid}: unexpected gate 1"
        if "expectedGate3Pass" in case:
            assert py_res["gates"][2]["pass"] is case["expectedGate3Pass"], f"{cid}: unexpected gate 3"

        # Verify 3-scenario stress test executes cleanly
        scenarios = evaluate_scenarios(inp)
        assert set(scenarios.keys()) == {"bear", "base", "bull"}
        assert scenarios["base"]["verdict"] == py_res["verdict"]

    # Verify strict MISSING behavior for optional operating health inputs
    partial_health = evaluate_operating_health(cases[1]["input"])
    assert partial_health["coreCapital"]["status"] == "OK"
    assert partial_health["postExpansionRunway"]["status"] == "MISSING"
    assert partial_health["marginOfSafetyTier"]["status"] == "OK"
    assert partial_health["marginOfSafetyTier"]["marginOfSafetyCaution"] is False
    assert partial_health["crabtreeProfitBand"]["status"] == "OK"
    assert partial_health["cashConversionCycle"]["status"] == "MISSING"
    assert partial_health["laborEfficiency"]["status"] == "MISSING"
    assert partial_health["valueSpread"]["status"] == "MISSING"

    # Verify thin MoS caution flag (20.0% - 29.9%) and post-expansion runway check
    thin_mos_case = {
        "cashBalance": 1250000000,
        "monthlyFixedCost": 135000000,
        "incrementalMonthlyFixedCost": 70000000,
        "monthlyRevenue": 380000000,
        "grossMarginPct": 46,
        "investmentCost": 650000000,
        "isOneWayDoor": True,
        "expectedMonthlyNetLift": 30000000,
    }
    thin_health = evaluate_operating_health(thin_mos_case)
    assert thin_health["marginOfSafetyTier"]["marginOfSafetyCaution"] is True
    assert "THIN PASS" in thin_health["marginOfSafetyTier"]["tier"]
    assert thin_health["postExpansionRunway"]["status"] == "OK"
    assert thin_health["postExpansionRunway"]["adjustedRunwayMonths"] == 2.93
    assert thin_health["postExpansionRunway"]["meetsGate1AfterExpansion"] is False

    # Verify full operating health when optional inputs are supplied
    enriched = dict(cases[1]["input"])
    enriched.update({
        "incrementalMonthlyFixedCost": 50000000,
        "dsoDays": 45,
        "dioDays": 20,
        "dpoDays": 30,
        "monthlyDirectLabor": 90000000,
        "monthlyManagementLabor": 30000000,
        "roicPct": 18.5,
        "waccPct": 12.5,
    })
    full_health = evaluate_operating_health(enriched)
    assert full_health["postExpansionRunway"]["adjustedRunwayMonths"] == 3.75
    assert full_health["postExpansionRunway"]["meetsGate1AfterExpansion"] is True
    assert full_health["cashConversionCycle"]["cccDays"] == 35.0
    assert full_health["laborEfficiency"]["dLER"] == 2.5
    assert full_health["laborEfficiency"]["mLER"] == 4.5
    assert full_health["valueSpread"]["spreadPct"] == 6.0

    # Verify zero-revenue case is classified as CRITICAL (not MISSING) in operatingHealth
    zero_rev_case = {
        "cashBalance": 800000000,
        "monthlyFixedCost": 100000000,
        "monthlyRevenue": 0,
        "grossMarginPct": 35,
        "investmentCost": 200000000,
        "isOneWayDoor": False,
    }
    zero_health = evaluate_operating_health(zero_rev_case)
    assert zero_health["marginOfSafetyTier"]["status"] == "OK"
    assert zero_health["marginOfSafetyTier"]["marginOfSafetyPct"] == -100.0
    assert zero_health["marginOfSafetyTier"]["marginOfSafetyCaution"] is True
    assert zero_health["crabtreeProfitBand"]["status"] == "OK"
    assert zero_health["crabtreeProfitBand"]["estimatedPreTaxMarginPct"] == -100.0

    # Verify partial DSO alert when dioDays/dpoDays are omitted (B2B Services/SaaS)
    partial_dso_case = {
        "cashBalance": 1000000000,
        "monthlyFixedCost": 150000000,
        "monthlyRevenue": 420000000,
        "grossMarginPct": 60,
        "investmentCost": 200000000,
        "isOneWayDoor": False,
        "dsoDays": 85,
        "monthlyDirectLabor": 100000000,
    }
    pd_health = evaluate_operating_health(partial_dso_case)
    assert pd_health["cashConversionCycle"]["status"] == "PARTIAL"
    assert pd_health["cashConversionCycle"]["dsoAlert"] is True
    assert pd_health["cashConversionCycle"]["cccDays"] == "MISSING"
    assert pd_health["laborEfficiency"]["dLER"] == 2.52

    # Verify debtSafety (DER & ICR) deterministic checks and MISSING behavior
    debt_case = {
        "cashBalance": 1600000000,
        "monthlyFixedCost": 220000000,
        "monthlyRevenue": 700000000,
        "grossMarginPct": 42,
        "investmentCost": 900000000,
        "isOneWayDoor": True,
        "derRatio": 2.2,
        "icrRatio": 1.4,
    }
    ds_health = evaluate_operating_health(debt_case)
    assert ds_health["debtSafety"]["status"] == "OK"
    assert ds_health["debtSafety"]["derTier"] == "CRITICAL (> 2.0x)"
    assert ds_health["debtSafety"]["icrTier"] == "CRITICAL (< 1.5x)"

    print(f"ALL {len(cases)} CROSS-LANGUAGE PARITY TESTS + POST-EXPANSION RUNWAY, THIN-MOS & MISSING-INPUT CHECKS PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
