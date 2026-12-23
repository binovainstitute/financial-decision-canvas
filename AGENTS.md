# AGENTS.md - Binova Financial Decision Canvas (v1.2.0)

Deterministic 5-Gate financial decision stress-test engine and AI skill by Binova Institute.

## When to Invoke
- Trigger `skills/financial-decision-expert/SKILL.md` for forward-looking business decisions: CapEx, new branch, equipment purchase, hiring, pricing/discounting, debt financing, or working-capital-heavy contracts.
- Do NOT invoke for trailing financial statement audits (use `binovainstitute/financial-review-canvas`).

## Hard Guardrails
1. Always compute via `skills/financial-decision-expert/scripts/fdc_calc.py` or `core/engine.mjs` (0 external dependencies, 100% stdlib).
2. Never soften locked verdicts (`APPROVE`, `PILOT / TWO-WAY DOOR`, `RESTRUCTURE`, `HOLD / REJECT`).
3. Mark absent inputs strictly as `MISSING` (never assume `0`).
4. Apply Indonesia 2026 tax/rate anchors only for Indonesia cases; keep non-Indonesia cases strictly isolated.
5. Zero em-dashes, zero en-dashes, zero fabricated quotes, Clean-Room IP only.

## Verification
Run `npm test` to verify deterministic parity and guardrail hygiene.
