# Financial Decision Expert (Open-Source AI Agent Skill)

[![Agent Skills Standard](https://img.shields.io/badge/Standard-agentskills.io-191839.svg)](https://agentskills.io/)
[![Content License: CC BY-SA 4.0](https://img.shields.io/badge/Docs_License-CC_BY--SA_4.0-lightgrey.svg)](../../LICENSE-CONTENT-CC-BY-SA-4.0.txt)
[![Code License: Apache 2.0](https://img.shields.io/badge/Scripts_License-Apache_2.0-blue.svg)](../../LICENSE-CODE-APACHE-2.0.txt)

An open-source, `agentskills.io`-compliant CFO decision partner by **[Binova Institute](https://binovainstitute.com/financial-decision-canvas/)**. It pairs the **5-Gate Financial Decision Canvas** and **Financial Review Canvas** with a deterministic Python 3 calculation engine (`scripts/fdc_calc.py`, 100% synchronized with `core/engine.mjs`) and a 4-lens **Financial Decision Council**.

- **Language:** Default English with **automatic user-language matching** (Indonesian, English, or any other language).
- **Dual Edition:** Full modular package (`SKILL.md` + `references/` + `scripts/` + `assets/`) for agentic tools with sandbox execution, plus a single-file **Chat-Lite Edition** (`SKILL-chat.md`) for standard chat interfaces.

## Package Structure

```text
skills/financial-decision-expert/
├── SKILL.md                      # Full Edition (<200 lines, agentskills.io YAML frontmatter)
├── SKILL-chat.md                 # Chat-Lite Edition (single script-free file for Gemini Chat / Gem)
├── README.md                     # This installation & usage guide
├── references/
│   ├── fdc-framework.md          # 5-Gate rules, Financial Review Canvas & IDX FY2025 benchmarks
│   ├── council-lenses.md         # 4 default tensioned archetypes + opt-in Summon Mode rules
│   ├── metrics-benchmarks.md     # Crabtree, Damodaran, Buffett/Mauboussin + 2026 Indonesia anchors
│   └── anti-patterns.md          # Zero fabrication, anti-agreeing council, privacy & legal boundaries
├── scripts/
│   ├── fdc_calc.py               # Python 3 stdlib-only engine (100% parity with core/engine.mjs)
│   ├── test_cases.json           # Canonical shared test suite
│   └── verify_parity.py          # Automated cross-language (Python vs Node.js) parity verifier
└── assets/
    └── fdc-output-template.md    # Executive Boardroom Decision Brief template
```

## 3 Ways to Install & Use

### Path 1: Gemini Chat, Custom Gem, Claude Projects, or ChatGPT Custom GPT (No Coding)
1. Open [`SKILL-chat.md`](SKILL-chat.md) and copy the entire file.
2. Paste it into your **Gemini Custom Gem** instructions, **Claude Project** instructions, or **ChatGPT Custom GPT** system prompt.
3. Ask in English or Bahasa Indonesia, for example:
   - *"Stress-test opening a new branch with IDR 500M total capital. Safe cash IDR 1.2B, monthly revenue IDR 450M, GPM 42%, fixed cost IDR 160M. Run the Financial Decision Council."*

### Path 2: Gemini Task, Claude.ai Skills, or ZIP Upload
1. Download the repository ZIP (`Code -> Download ZIP`) and compress the `skills/financial-decision-expert/` folder as `financial-decision-expert.zip` (or use the release ZIP).
2. Upload the skill folder/ZIP to your Skills Manager.

### Path 3: Gemini CLI, Claude Code, Cursor, or Local Developer Setup
```bash
git clone https://github.com/binovainstitute/financial-decision-canvas.git
cd financial-decision-canvas

# Verify 100% parity between Python (scripts/fdc_calc.py) and Node.js (core/engine.mjs)
python3 skills/financial-decision-expert/scripts/verify_parity.py
```

Copy `skills/financial-decision-expert/` into your project's `.skills/` or agent skills directory, or run the engine directly from CLI:

```bash
python3 skills/financial-decision-expert/scripts/fdc_calc.py \
  --mode full \
  --format markdown \
  --json-str '{"cashBalance":1000000000,"monthlyFixedCost":150000000,"monthlyRevenue":500000000,"grossMarginPct":45,"investmentCost":250000000,"isOneWayDoor":true,"expectedMonthlyNetLift":25000000}'
```

## Licensing & Disclaimer

- Documentation, references, and templates: **CC BY-SA 4.0** (attribution to **Binova Institute** required).
- Calculation scripts and tests: **Apache 2.0**.
- Private internal corporate usage never requires publishing confidential numbers.
- Educational decision-support tool only; not licensed investment, tax, or legal advice.
