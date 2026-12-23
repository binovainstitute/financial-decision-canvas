# Changelog

## [1.2.0] - 2026-12-23
### Open-Source `financial-decision-expert` AI Agent Skill (`agentskills.io`)
- Added the full modular **`skills/financial-decision-expert/`** open-source agent skill package (compatible with `agentskills.io`, Gemini Task/CLI, Claude Code, and Cursor) with English defaults and automatic user-language matching.
- Added **`SKILL-chat.md`** (Chat-Lite Edition), a single script-free file with mandatory step-by-step arithmetic verification, `incrementalMonthlyFixedCost` post-expansion runway override, zero-revenue division guard, and Clean-Room IP / quote-fabrication refusal for Gemini Chat, Custom Gems, Claude Projects, and ChatGPT Custom GPTs.
- Added 4 clean-room reference modules (`references/fdc-framework.md`, `references/council-lenses.md`, `references/metrics-benchmarks.md`, `references/anti-patterns.md`) covering the 4-lens **Financial Decision Council**, opt-in Summon Mode grounding rules, Mode 3 **Leverage-Inflated ROE** diagnostics, Crabtree/Damodaran/Buffett/Mauboussin metrics, and verified December 2026 Indonesia regulatory and banking anchors.
- Added **`scripts/fdc_calc.py`** (zero-dependency Python 3 calculation engine with 3-scenario Bear/Base/Bull stress testing, post-expansion runway check, thin-MoS caution tier, partial DSO alert, deterministic Gate 5 `debtSafety` DER/ICR checks, zero-revenue handling, and strict `MISSING` reporting) plus **`scripts/test_cases.json`** and **`scripts/verify_parity.py`** asserting 100% output parity with `core/engine.mjs`.
- Added **`assets/fdc-output-template.md`** (including Mode 3 Financial Review Canvas addendum and 4-number baseline handoff table), skill installation guide (`skills/financial-decision-expert/README.md`), and v1.2.0 upgrade pointer in `ai-copilot/AI_Skill_SKILL.md`.

## [1.1.0] - 2026-12-22
### Global English Edition & Auto-Language AI Skill
- Standardized all repository documentation, core engine outputs, unit tests, benchmark datasets, templates, and AI Copilot guides into English for global open-source accessibility.
- Updated `ai-copilot/AI_Skill_SKILL.md` and `ai-copilot/Custom_Gem_GPT_Setup.md` to default to English while automatically matching the user's input language (including Bahasa Indonesia and any other language).
- Renamed the boardroom memo template to `templates/Finance_Admin_Message_and_Decision_Memo.md`.

## [1.0.0] - 2026-12-22
### Initial Open Access Release on GitHub (`binovainstitute`)
- Released the complete **Financial Decision Canvas** (15-Minute 5-Gate Decision Test) and **Financial Review Canvas** (Year-End Financial Diagnostic) free and open access under **CC BY-SA 4.0** (content/canvas) and **Apache 2.0** (code).
- Included access to the offline interactive HTML web application (`app/`).
- Included official links to the 3 ready-to-use fillable PDFs and 10-Tab Google Sheets workbook (`canvas-pdf/`).
- Included the **AI Financial Copilot** pack (`ai-copilot/`): 7-Prompt Playbook, `AI_Skill_SKILL.md`, Custom Gem/GPT setup guide, and `Knowledge_Base.json`.
- Included the zero-dependency `core/engine.mjs` calculation engine (MCP Server ready), automated unit tests (`core/engine.test.mjs`), and audited FY2025 benchmark dataset for 4 IDX public companies (`datasets/idx-fy2025-benchmarks.json`).
