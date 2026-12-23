#!/usr/bin/env python3
"""
Binova Financial Decision Expert - Deterministic Calculation Engine (v1.2.0)
Copyright 2026 Binova Institute (PT Inovasi Berdampak Besar)
Licensed under the Apache License, Version 2.0 (see LICENSE-CODE-APACHE-2.0.txt & NOTICE)
https://binovainstitute.com/financial-decision-canvas/

Zero-dependency Python 3 standard library engine with 100% parity against core/engine.mjs,
plus 3-scenario Bear/Base/Bull stress testing and Crabtree/Working Capital diagnostics.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Dict, List, Optional


def _to_fixed_str(value: float, digits: int) -> str:
    """Format a float to fixed decimal places matching JS Number.prototype.toFixed."""
    quant = Decimal("1" if digits == 0 else "0." + "0" * digits)
    rounded = Decimal(str(value)).quantize(quant, rounding=ROUND_HALF_UP)
    return f"{rounded:.{digits}f}"


def _to_fixed_num(value: float, digits: int) -> float:
    """Round a float matching JS Number(value.toFixed(digits))."""
    return float(_to_fixed_str(value, digits))


def _js_round(value: float) -> int:
    """Round half toward +Infinity matching JS Math.round."""
    return int(math.floor(value + 0.5))


def evaluate_financial_decision(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Evaluate a business decision using the 5-Number Quick Estimation Mode.
    Maintains 100% output parity with core/engine.mjs evaluateFinancialDecision().
    """
    required_keys = [
        "cashBalance",
        "monthlyFixedCost",
        "monthlyRevenue",
        "grossMarginPct",
        "investmentCost",
    ]
    missing = [k for k in required_keys if payload.get(k) is None]
    if missing:
        raise ValueError(f"Missing required inputs: {', '.join(missing)}")

    cash_balance = float(payload["cashBalance"])
    monthly_fixed_cost = float(payload["monthlyFixedCost"])
    monthly_revenue = float(payload["monthlyRevenue"])
    gross_margin_pct = float(payload["grossMarginPct"])
    investment_cost = float(payload["investmentCost"])
    is_one_way_door = bool(payload.get("isOneWayDoor", True))
    expected_monthly_net_lift = float(payload.get("expectedMonthlyNetLift", 0) or 0)
    cash_from_receivables_only = bool(payload.get("cashFromReceivablesOnly", False))

    if monthly_fixed_cost <= 0:
        raise ValueError("monthlyFixedCost must be greater than 0.")
    if gross_margin_pct <= 0 or gross_margin_pct > 100:
        raise ValueError("grossMarginPct must be between 1 and 100.")

    margin_ratio = gross_margin_pct / 100.0
    cash_after_decision = cash_balance - investment_cost
    runway_months_after = cash_after_decision / monthly_fixed_cost

    # Gate 1: Minimum 3.0 months of cash runway remaining after capital outflow
    gate1_pass = runway_months_after >= 3.0

    # Gate 2: Break-Even Point & Margin of Safety (>= 20%)
    break_even_revenue = monthly_fixed_cost / margin_ratio
    margin_of_safety_pct = (
        ((monthly_revenue - break_even_revenue) / monthly_revenue) * 100.0
        if monthly_revenue > 0
        else -100.0
    )
    gate2_pass = margin_of_safety_pct >= 20.0

    # Gate 3: Cash Earnings Quality (Fake Cash Trap detection)
    monthly_gross_profit = monthly_revenue * margin_ratio
    estimated_operating_profit = monthly_gross_profit - monthly_fixed_cost
    gate3_pass = (estimated_operating_profit > 0) and (not cash_from_receivables_only)

    # Gate 4: Capital Allocation & Payback (<= 18 months if lift provided, else <= 35% of cash)
    payback_months: Optional[float] = (
        investment_cost / expected_monthly_net_lift
        if expected_monthly_net_lift > 0
        else None
    )
    gate4_pass = (
        investment_cost <= cash_balance * 0.35
        if payback_months is None
        else payback_months <= 18.0
    )

    # Gate 5: Decision Door Classification (One-Way Door requires passing Gates 1 & 3)
    gate5_pass = (not is_one_way_door) or (gate1_pass and gate3_pass)

    gate3_metric = (
        "Receivables-Driven Cash Alert"
        if cash_from_receivables_only
        else ("Operating Profit Positive" if estimated_operating_profit > 0 else "Operating Loss")
    )
    gate4_metric = (
        f"{_to_fixed_str(payback_months, 1)} months"
        if payback_months is not None
        else f"{_to_fixed_str((investment_cost / max(1.0, cash_balance)) * 100.0, 1)}% of cash"
    )
    gate4_threshold = "<= 18 months" if payback_months is not None else "<= 35% of cash balance"

    gates = [
        {
            "gate": 1,
            "name": "Post-Decision Cash Runway",
            "pass": gate1_pass,
            "metric": f"{_to_fixed_str(runway_months_after, 1)} months",
            "threshold": ">= 3.0 months",
        },
        {
            "gate": 2,
            "name": "Break-Even & Margin of Safety",
            "pass": gate2_pass,
            "metric": f"{_to_fixed_str(margin_of_safety_pct, 1)}%",
            "threshold": ">= 20.0%",
        },
        {
            "gate": 3,
            "name": "Cash Earnings Quality (Fake Cash Check)",
            "pass": gate3_pass,
            "metric": gate3_metric,
            "threshold": "Positive operating profit & not receivables-only cash",
        },
        {
            "gate": 4,
            "name": "Capital Intensity & Payback",
            "pass": gate4_pass,
            "metric": gate4_metric,
            "threshold": gate4_threshold,
        },
        {
            "gate": 5,
            "name": "Decision Door Classification",
            "pass": gate5_pass,
            "metric": (
                "One-Way Door (Hard to Reverse)"
                if is_one_way_door
                else "Two-Way Door (Reversible Pilot)"
            ),
            "threshold": "One-Way Door must pass Gates 1 & 3",
        },
    ]

    passed_count = sum(1 for g in gates if g["pass"])

    if not gate1_pass or not gate3_pass:
        verdict = "HOLD / REJECT"
        summary = (
            "Fake Cash Trap signal detected (cash inflow driven by one-off receivables collection). Do not fund permanent expansion."
            if cash_from_receivables_only
            else "Post-decision cash runway falls below 3.0 months or core operations are not generating healthy operating profit."
        )
    elif passed_count == 5:
        verdict = "PROCEED"
        summary = "All five gates passed. This decision is in the safe zone for execution."
    else:
        verdict = "SMALL PILOT (TWO-WAY DOOR)"
        summary = (
            "Cash foundation is adequate, but one or more gates need reinforcement. Restructure into a low-risk reversible pilot with a strict cut-loss limit."
        )

    cash_after_clean: Any = (
        int(cash_after_decision) if cash_after_decision.is_integer() else cash_after_decision
    )

    return {
        "verdict": verdict,
        "passedCount": passed_count,
        "totalGates": 5,
        "summary": summary,
        "metrics": {
            "cashAfterDecision": cash_after_clean,
            "runwayMonthsAfter": _to_fixed_num(runway_months_after, 2),
            "breakEvenRevenue": _js_round(break_even_revenue),
            "marginOfSafetyPct": _to_fixed_num(margin_of_safety_pct, 2),
            "estimatedOperatingProfit": _js_round(estimated_operating_profit),
            "paybackMonths": (
                _to_fixed_num(payback_months, 2) if payback_months is not None else None
            ),
        },
        "gates": gates,
        "attribution": (
            "Financial Decision Canvas by Binova Institute (https://binovainstitute.com/financial-decision-canvas/)"
        ),
    }


def evaluate_scenarios(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Run 3-scenario Bear / Base / Bull stress test on the 5-Gate model.
    Bear: Revenue -20%, GPM -3.0pp (floor 1%), Investment +15%, Lift -40%.
    Bull: Revenue +15%, GPM +2.0pp (cap 100%), Investment 0%, Lift +25%.
    """
    base_res = evaluate_financial_decision(payload)

    bear_input = dict(payload)
    bear_input["monthlyRevenue"] = float(payload["monthlyRevenue"]) * 0.80
    bear_input["grossMarginPct"] = max(1.0, float(payload["grossMarginPct"]) - 3.0)
    bear_input["investmentCost"] = float(payload["investmentCost"]) * 1.15
    if payload.get("expectedMonthlyNetLift"):
        bear_input["expectedMonthlyNetLift"] = float(payload["expectedMonthlyNetLift"]) * 0.60

    bull_input = dict(payload)
    bull_input["monthlyRevenue"] = float(payload["monthlyRevenue"]) * 1.15
    bull_input["grossMarginPct"] = min(100.0, float(payload["grossMarginPct"]) + 2.0)
    if payload.get("expectedMonthlyNetLift"):
        bull_input["expectedMonthlyNetLift"] = float(payload["expectedMonthlyNetLift"]) * 1.25

    bear_res = evaluate_financial_decision(bear_input)
    bull_res = evaluate_financial_decision(bull_input)

    return {
        "bear": {
            "assumptions": "Revenue -20%, GPM -3.0pp, Capital +15%, Net Lift -40%",
            "verdict": bear_res["verdict"],
            "passedCount": bear_res["passedCount"],
            "metrics": bear_res["metrics"],
            "survivesCashFloor1_5m": bear_res["metrics"]["runwayMonthsAfter"] >= 1.5,
        },
        "base": {
            "assumptions": "Stated plan inputs",
            "verdict": base_res["verdict"],
            "passedCount": base_res["passedCount"],
            "metrics": base_res["metrics"],
            "survivesCashFloor1_5m": base_res["metrics"]["runwayMonthsAfter"] >= 1.5,
        },
        "bull": {
            "assumptions": "Revenue +15%, GPM +2.0pp, Capital 0%, Net Lift +25%",
            "verdict": bull_res["verdict"],
            "passedCount": bull_res["passedCount"],
            "metrics": bull_res["metrics"],
            "survivesCashFloor1_5m": bull_res["metrics"]["runwayMonthsAfter"] >= 1.5,
        },
    }


def evaluate_operating_health(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Compute supplementary Crabtree, Working Capital, Expansion Burn, and Capital Allocation metrics.
    Strictly returns status='MISSING' when required inputs are absent (never assumes 0).
    """
    out: Dict[str, Any] = {}

    cash = payload.get("cashBalance")
    fixed_cost = payload.get("monthlyFixedCost")
    inv_cost = payload.get("investmentCost")
    rev = payload.get("monthlyRevenue")
    gpm = payload.get("grossMarginPct")

    # 1. Core Capital Target (2 months of monthlyFixedCost / OpEx)
    if cash is not None and fixed_cost is not None and inv_cost is not None:
        core_target = float(fixed_cost) * 2.0
        post_cash = float(cash) - float(inv_cost)
        gap = post_cash - core_target
        out["coreCapital"] = {
            "status": "OK",
            "target2MonthsOpEx": _js_round(core_target),
            "postDecisionCash": _js_round(post_cash),
            "surplusOrGap": _js_round(gap),
            "meetsCrabtreeFloor": gap >= 0,
        }
    else:
        out["coreCapital"] = {
            "status": "MISSING",
            "missingInputs": [
                k for k in ("cashBalance", "monthlyFixedCost", "investmentCost") if payload.get(k) is None
            ],
        }

    # 2. Post-Expansion Adjusted Runway (when incrementalMonthlyFixedCost is provided)
    inc_fixed = payload.get("incrementalMonthlyFixedCost")
    if inc_fixed is not None and cash is not None and fixed_cost is not None and inv_cost is not None:
        inc_val = float(inc_fixed)
        if inc_val < 0:
            raise ValueError("incrementalMonthlyFixedCost cannot be negative.")
        total_post_fixed = float(fixed_cost) + inc_val
        post_cash = float(cash) - float(inv_cost)
        adj_runway = post_cash / total_post_fixed
        out["postExpansionRunway"] = {
            "status": "OK",
            "incrementalMonthlyFixedCost": _js_round(inc_val),
            "totalMonthlyFixedCostAfter": _js_round(total_post_fixed),
            "adjustedRunwayMonths": _to_fixed_num(adj_runway, 2),
            "meetsGate1AfterExpansion": adj_runway >= 3.0,
        }
    else:
        out["postExpansionRunway"] = {
            "status": "MISSING",
            "missingInputs": ["incrementalMonthlyFixedCost"],
        }

    # 3. Margin of Safety Caution Zone (bridges Quick Mode >=20% with Full Audit >=30% SAFE)
    if rev is not None and gpm is not None and fixed_cost is not None and float(gpm) > 0:
        if float(rev) <= 0:
            out["marginOfSafetyTier"] = {
                "status": "OK",
                "marginOfSafetyPct": -100.0,
                "tier": "CRITICAL (< 15.0% / Zero Revenue)",
                "marginOfSafetyCaution": True,
            }
        else:
            bep = float(fixed_cost) / (float(gpm) / 100.0)
            mos = ((float(rev) - bep) / float(rev)) * 100.0
            if mos >= 30.0:
                mos_tier = "SAFE (>= 30%)"
                caution_flag = False
            elif mos >= 20.0:
                mos_tier = "THIN PASS / FULL-AUDIT CAUTION (20.0% - 29.9%)"
                caution_flag = True
            elif mos >= 15.0:
                mos_tier = "CAUTION (15.0% - 19.9%)"
                caution_flag = True
            else:
                mos_tier = "CRITICAL (< 15.0%)"
                caution_flag = True
            out["marginOfSafetyTier"] = {
                "status": "OK",
                "marginOfSafetyPct": _to_fixed_num(mos, 2),
                "tier": mos_tier,
                "marginOfSafetyCaution": caution_flag,
            }
    else:
        out["marginOfSafetyTier"] = {
            "status": "MISSING",
            "missingInputs": [
                k for k in ("monthlyRevenue", "grossMarginPct", "monthlyFixedCost") if payload.get(k) is None
            ],
        }

    # 4. Pre-Tax Profit % vs Crabtree 10% New Breakeven
    if rev is not None and gpm is not None and fixed_cost is not None:
        if float(rev) <= 0:
            out["crabtreeProfitBand"] = {
                "status": "OK",
                "estimatedPreTaxMarginPct": -100.0,
                "band": "CRITICAL (< 5% / Zero Revenue)",
            }
        else:
            est_op_profit = (float(rev) * (float(gpm) / 100.0)) - float(fixed_cost)
            pretax_pct = (est_op_profit / float(rev)) * 100.0
            if pretax_pct >= 15.0:
                band = "STRONG (>= 15%)"
            elif pretax_pct >= 10.0:
                band = "NEW BREAKEVEN FLOOR (10% - 14.9%)"
            elif pretax_pct >= 5.0:
                band = "SURVIVAL / CAUTION (5% - 9.9%)"
            else:
                band = "CRITICAL (< 5%)"
            out["crabtreeProfitBand"] = {
                "status": "OK",
                "estimatedPreTaxMarginPct": _to_fixed_num(pretax_pct, 2),
                "band": band,
            }
    else:
        out["crabtreeProfitBand"] = {
            "status": "MISSING",
            "missingInputs": [
                k for k in ("monthlyRevenue", "grossMarginPct", "monthlyFixedCost") if payload.get(k) is None
            ],
        }

    # 5. Cash Conversion Cycle (DSO + DIO - DPO) with partial DSO alert support
    dso, dio, dpo = payload.get("dsoDays"), payload.get("dioDays"), payload.get("dpoDays")
    if dso is not None and dio is not None and dpo is not None:
        ccc = float(dso) + float(dio) - float(dpo)
        out["cashConversionCycle"] = {
            "status": "OK",
            "dsoDays": float(dso),
            "dioDays": float(dio),
            "dpoDays": float(dpo),
            "cccDays": _to_fixed_num(ccc, 1),
            "dsoAlert": float(dso) > 70.0,
        }
    elif dso is not None:
        out["cashConversionCycle"] = {
            "status": "PARTIAL",
            "dsoDays": float(dso),
            "dsoAlert": float(dso) > 70.0,
            "cccDays": "MISSING",
            "missingInputs": [k for k in ("dioDays", "dpoDays") if payload.get(k) is None],
        }
    else:
        out["cashConversionCycle"] = {
            "status": "MISSING",
            "missingInputs": [k for k in ("dsoDays", "dioDays", "dpoDays") if payload.get(k) is None],
        }

    # 6. Labor Efficiency Ratios (dLER and mLER)
    direct_labor = payload.get("monthlyDirectLabor")
    mgmt_labor = payload.get("monthlyManagementLabor")
    if rev is not None and gpm is not None and direct_labor is not None and float(direct_labor) > 0:
        gross_margin_amt = float(rev) * (float(gpm) / 100.0)
        dler = gross_margin_amt / float(direct_labor)
        ler_result: Dict[str, Any] = {
            "status": "OK",
            "dLER": _to_fixed_num(dler, 2),
        }
        if mgmt_labor is not None and float(mgmt_labor) > 0:
            contribution_after_dl = gross_margin_amt - float(direct_labor)
            mler = contribution_after_dl / float(mgmt_labor)
            ler_result["mLER"] = _to_fixed_num(mler, 2)
        else:
            ler_result["mLER"] = "MISSING (provide monthlyManagementLabor)"
        out["laborEfficiency"] = ler_result
    else:
        out["laborEfficiency"] = {
            "status": "MISSING",
            "missingInputs": [
                k for k in ("monthlyRevenue", "grossMarginPct", "monthlyDirectLabor") if payload.get(k) is None
            ],
        }

    # 7. Value Spread (ROIC/ROE - WACC)
    roic = payload.get("roicPct") if payload.get("roicPct") is not None else payload.get("roePct")
    wacc = payload.get("waccPct")
    if roic is not None and wacc is not None:
        spread = float(roic) - float(wacc)
        if spread > 2.0:
            rating = "SAFE (Value Creating > +2.0%)"
        elif spread >= 0.0:
            rating = "CAUTION (0.0% to +2.0%)"
        else:
            rating = "CRITICAL (Value Destroying <= 0.0%)"
        out["valueSpread"] = {
            "status": "OK",
            "returnPct": _to_fixed_num(float(roic), 2),
            "waccPct": _to_fixed_num(float(wacc), 2),
            "spreadPct": _to_fixed_num(spread, 2),
            "rating": rating,
        }
    else:
        out["valueSpread"] = {
            "status": "MISSING",
            "missingInputs": [
                k for k in ("roicPct/roePct", "waccPct")
                if (k == "roicPct/roePct" and roic is None) or (k == "waccPct" and wacc is None)
            ],
        }

    # 8. Debt Safety (Interest-Bearing DER & ICR for Gate 5 Full Audit)
    der_val = payload.get("derRatio")
    if der_val is None and payload.get("interestBearingDebt") is not None and payload.get("totalEquity") is not None:
        if float(payload["totalEquity"]) > 0:
            der_val = float(payload["interestBearingDebt"]) / float(payload["totalEquity"])
    icr_val = payload.get("icrRatio")
    if icr_val is None and payload.get("ebit") is not None and payload.get("interestExpense") is not None:
        if float(payload["interestExpense"]) > 0:
            icr_val = float(payload["ebit"]) / float(payload["interestExpense"])

    if der_val is not None or icr_val is not None:
        debt_res: Dict[str, Any] = {"status": "OK" if (der_val is not None and icr_val is not None) else "PARTIAL"}
        if der_val is not None:
            d = float(der_val)
            debt_res["derRatio"] = _to_fixed_num(d, 2)
            debt_res["derTier"] = "SAFE (<= 1.0x)" if d <= 1.0 else ("CAUTION (1.01x - 2.0x)" if d <= 2.0 else "CRITICAL (> 2.0x)")
        else:
            debt_res["derRatio"] = "MISSING"
        if icr_val is not None:
            i = float(icr_val)
            debt_res["icrRatio"] = _to_fixed_num(i, 2)
            debt_res["icrTier"] = "SAFE (>= 3.0x)" if i >= 3.0 else ("CAUTION (1.5x - 2.99x)" if i >= 1.5 else "CRITICAL (< 1.5x)")
        else:
            debt_res["icrRatio"] = "MISSING"
        out["debtSafety"] = debt_res
    else:
        out["debtSafety"] = {
            "status": "MISSING",
            "missingInputs": ["derRatio (or interestBearingDebt + totalEquity)", "icrRatio (or ebit + interestExpense)"],
        }

    return out


def format_markdown_report(result: Dict[str, Any]) -> str:
    """Format full analysis (core + scenarios + operating health) into clean Markdown."""
    core = result["core"]
    scenarios = result["scenarios"]
    health = result["operatingHealth"]

    lines: List[str] = [
        f"## Verdict: {core['verdict']} ({core['passedCount']}/{core['totalGates']} Gates Passed)",
        "",
        core["summary"],
        "",
        "### 5-Gate Scorecard",
        "| Gate | Check | Metric | Threshold | Status |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for g in core["gates"]:
        status = "PASS" if g["pass"] else "FAIL"
        lines.append(f"| Gate {g['gate']} | {g['name']} | {g['metric']} | {g['threshold']} | {status} |")

    lines.extend([
        "",
        "### 3-Scenario Stress Test (Bear / Base / Bull)",
        "| Scenario | Runway After | Margin of Safety | Est. Operating Profit | Payback | Verdict |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    for key, label in (("bear", "Bear (-20% Rev, -3pp GPM, +15% CapEx)"), ("base", "Base (Plan)"), ("bull", "Bull (+15% Rev, +2pp GPM)")):
        s = scenarios[key]
        m = s["metrics"]
        pb = f"{m['paybackMonths']} mo" if m["paybackMonths"] is not None else "N/A"
        lines.append(
            f"| {label} | {m['runwayMonthsAfter']} mo | {m['marginOfSafetyPct']}% | {m['estimatedOperatingProfit']:,} | {pb} | {s['verdict']} |"
        )

    lines.extend(["", "### Supplementary Operating Health"])
    for name, block in health.items():
        if block.get("status") == "OK":
            summary_items = [f"{k}={v}" for k, v in block.items() if k != "status"]
            lines.append(f"- **{name}:** " + ", ".join(summary_items))
        else:
            lines.append(f"- **{name}:** MISSING ({', '.join(block.get('missingInputs', []))})")

    lines.extend(["", f"*{core['attribution']}*"])
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Binova Financial Decision Expert - 5-Gate & Stress-Test Engine"
    )
    parser.add_argument("--input", help="Path to JSON input file (reads stdin if omitted)")
    parser.add_argument("--json-str", help="Inline JSON string input")
    parser.add_argument("--mode", choices=["core", "full"], default="full", help="Output core 5-gate only or full analysis")
    parser.add_argument("--format", choices=["json", "markdown"], default="json", help="Output format")
    args = parser.parse_args(argv)

    if args.json_str:
        payload = json.loads(args.json_str)
    elif args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            payload = json.load(f)
    else:
        payload = json.load(sys.stdin)

    core = evaluate_financial_decision(payload)
    if args.mode == "core":
        output: Any = core
    else:
        output = {
            "core": core,
            "scenarios": evaluate_scenarios(payload),
            "operatingHealth": evaluate_operating_health(payload),
        }

    if args.format == "markdown":
        if args.mode == "core":
            output = {
                "core": core,
                "scenarios": evaluate_scenarios(payload),
                "operatingHealth": evaluate_operating_health(payload),
            }
        print(format_markdown_report(output))
    else:
        print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
