# Financial Decision Canvas & Financial Review Canvas

[![Content License: CC BY-SA 4.0](https://img.shields.io/badge/Content_License-CC_BY--SA_4.0-lightgrey.svg)](LICENSE-CONTENT)
[![Code License: Apache 2.0](https://img.shields.io/badge/Code_License-Apache_2.0-blue.svg)](LICENSE)
[![Agent Skills Standard](https://img.shields.io/badge/Agent_Skill-agentskills.io-0f766e.svg)](skills/financial-decision-expert/)
[![Binova Institute](https://img.shields.io/badge/By-Binova_Institute-191839.svg)](https://binovainstitute.com/financial-decision-canvas/)

> **Stress-test any business decision in 15 minutes before committing major capital.**
> Open-access business decision framework, offline interactive HTML app, fillable PDF toolkit, **`financial-decision-expert` AI Agent Skill** (`agentskills.io`-compliant), and a zero-dependency 5-Gate JavaScript & Python evaluation engine built by **[Binova Institute](https://binovainstitute.com/)** (PT Inovasi Berdampak Besar).

## Why Is This Project Open Access?

Many businesses still run into a cash crunch even when their bank balance looks healthy. Through audited FY2025 Indonesia Stock Exchange (IDX) research and executive workshops at **Binova Institute**, the **"Fake Cash Trap"** pattern (positive operating cash flow driven by one-off receivables collection while revenue falls and net income turns negative) emerged as one of the most frequent triggers of costly expansion mistakes.

We release the complete **Financial Decision Canvas**, **Financial Review Canvas**, and **Financial Decision Expert** AI skill **100% free and open access** so founders, executives, finance managers, educators, students, and AI agent developers worldwide can adopt a clear, numbers-backed decision standard.

## Repository Contents

| Folder / File | Contents & Purpose | License |
| :--- | :--- | :--- |
| `skills/financial-decision-expert/` | Full `agentskills.io`-compliant **Financial Decision Expert** AI Skill (Full Edition + Chat-Lite `SKILL-chat.md`, 4-lens Financial Decision Council, Python 3 `fdc_calc.py` engine with 100% parity to `core/engine.mjs`, and 2026 Indonesia anchors) | CC BY-SA 4.0 (docs) / Apache 2.0 (scripts) |
| `core/engine.mjs` | Zero-dependency 5-Gate evaluation engine (ready for CLI, web apps, and **MCP Server** integration) | Apache 2.0 |
| `app/` | Access guide for the 100% offline interactive 1-page HTML web app (runs locally in any browser) | Apache 2.0 |
| `canvas-pdf/` | Official links to the 10-page interactive fillable PDF (74 fields), 1-page Decision Memo, 5 Cash-Flow Red Flags checklist, and 10-Tab Google Sheets workbook | CC BY-SA 4.0 |
| `ai-copilot/` | 7-Prompt Playbook, lightweight `AI_Skill_SKILL.md`, Custom Gem/GPT/Claude/NotebookLM setup guide, and structured `Knowledge_Base.json` | CC BY-SA 4.0 |
| `datasets/idx-fy2025-benchmarks.json` | Audited FY2025 benchmark dataset of 4 Indonesia Stock Exchange (IDX) public companies (NAYZ, PPGL, MIKA, MYOR) | CC BY-SA 4.0 |
| `templates/Finance_Admin_Message_and_Decision_Memo.md` | Ready-to-send finance data request messages and a printable 1-Page Boardroom Decision Memo template | CC BY-SA 4.0 |

## The 5 Gates of the Financial Decision Canvas

1. **Gate 1 (Cash Runway & Cash Conversion Cycle):** Confirms that post-decision cash still covers at least 3.0 months of mandatory fixed operating costs without getting trapped in slow receivables.
2. **Gate 2 (Unit Economics & Break-Even Safety):** Calculates monthly Break-Even Point (BEP) and verifies a healthy Margin of Safety above break-even.
3. **Gate 3 (Cash Earnings Quality):** Screens out the Fake Cash Trap so capital is deployed from genuine operating profitability rather than one-off receivables liquidation.
4. **Gate 4 (Capital Allocation & Payback):** Evaluates capital intensity, payback window, and ROE/ROIC value spread against cost of capital (WACC).
5. **Gate 5 (Debt Risk & Door Classification):** Separates irreversible **One-Way Door** commitments from reversible **Two-Way Door** pilots with an explicit cut-loss guardrail.

## Quick Start

### 1. Use the `financial-decision-expert` AI Skill (3 Install Paths)
- **Gemini Chat / Custom Gem / Claude Projects / ChatGPT (Copy-Paste):** Copy [`skills/financial-decision-expert/SKILL-chat.md`](skills/financial-decision-expert/SKILL-chat.md) directly into your custom instructions.
- **Gemini Task / Skills Manager (ZIP):** Upload the `skills/financial-decision-expert/` folder or release ZIP.
- **Gemini CLI / Claude Code / Cursor (Git Clone):** Clone this repository and copy `skills/financial-decision-expert/` into your skills directory. See full instructions in [`skills/financial-decision-expert/README.md`](skills/financial-decision-expert/README.md).

### 2. For Founders, Executives & Practitioners (No Coding Required)
1. Download the complete fillable PDF bundle and 10-Tab Google Sheets workbook from the [Official Binova Institute Google Drive Folder](https://drive.google.com/drive/folders/1e0umIeG0s3L2E_uMfONBsjSg8XJsBCwk), or click **Code -> Download ZIP** in this repository.
2. Open the interactive 1-page HTML app in Chrome, Safari, or Edge (runs 100% locally on your device; no financial figures are ever sent to any external server).
3. Use the 1-Page Boardroom Decision Memo during executive meetings or quarterly reviews.

### 3. For Developers & MCP Server Integration
```bash
# Run Node.js core engine tests
node core/engine.test.mjs

# Run cross-language (Python vs Node.js) parity verification
python3 skills/financial-decision-expert/scripts/verify_parity.py
```

```js
import { evaluateFinancialDecision } from "./core/engine.mjs";

const result = evaluateFinancialDecision({
  cashBalance: 1_000_000_000,
  monthlyFixedCost: 150_000_000,
  monthlyRevenue: 500_000_000,
  grossMarginPct: 45,
  investmentCost: 250_000_000,
  isOneWayDoor: true,
  expectedMonthlyNetLift: 25_000_000,
});

console.log(result.verdict, result.metrics);
```

## Binova Open-Source Decision & Finance Ecosystem

Use **Financial Decision Canvas** alongside all 6 zero-dependency open-source tools from **Binova Institute**:

| Tool | Pillar | Purpose | Links |
| :--- | :--- | :--- | :--- |
| **[binova-cash-parser](https://github.com/binovainstitute/binova-cash-parser)** | Finance | Bank statement parsing and cash flow categorization | [GitHub](https://github.com/binovainstitute/binova-cash-parser) |
| **[binova-finance-calculator](https://github.com/binovainstitute/binova-finance-calculator)** | Finance | Quick BEP, cash runway, margin, and sensitivity calculator | [Web](https://binovainstitute.com/finance-calculator/) / [GitHub](https://github.com/binovainstitute/binova-finance-calculator) |
| **[Financial Review Canvas](https://github.com/binovainstitute/financial-review-canvas)** | Finance | 5-Pillar trailing financial statement diagnostic (v1.0.0) | [Web](https://binovainstitute.com/financial-review-canvas/) / [GitHub](https://github.com/binovainstitute/financial-review-canvas) |
| **Financial Decision Canvas (this repo)** | Finance | 5-Gate forward capital allocation stress-test (v1.2.0) | [Web](https://binovainstitute.com/financial-decision-canvas/) / [GitHub](https://github.com/binovainstitute/financial-decision-canvas) |
| **[Business Simulator](https://github.com/binovainstitute/business-simulator)** | Bisnis | 6-stage market, pricing WTP, and Monte Carlo unit economics (v1.0.0) | [Web](https://binovainstitute.com/business-simulator/) / [GitHub](https://github.com/binovainstitute/business-simulator) |
| **[binova-geo-radar](https://github.com/binovainstitute/binova-geo-radar)** | Inovasi | Live technical GEO/AEO scanner and 3-AI visibility audit (v1.0.0) | [Web](https://binovainstitute.com/geo-radar/) / [GitHub](https://github.com/binovainstitute/binova-geo-radar) |

## Licensing, Required Attribution & Corporate Privacy

This repository is free for personal, academic, and commercial use under a dual-scope open license:
- **Canvas, PDFs, Skill Docs, Prompts & Datasets:** [CC BY-SA 4.0](LICENSE-CONTENT) (attribution to **Binova Institute** is required, and publicly redistributed derivatives must use CC BY-SA 4.0).
- **100% Private Internal Corporate Use:** Filling out or adapting the canvas for internal company decisions never obligates you to publish confidential financial figures or internal documents.
- **Application Code, Python Scripts & Calculation Engine:** [Apache 2.0](LICENSE) (must preserve the [NOTICE](NOTICE) file).

See ready-to-copy attribution formats in [ATTRIBUTION.md](ATTRIBUTION.md) and educational scope boundaries in [DISCLAIMER.md](DISCLAIMER.md).

## Need Hands-On Corporate Facilitation?

The framework and toolkit are always free. If your leadership team wants a confidential boardroom clinic (*Applied Decision Clinic*), a 1-day *Pilot Decision Session*, or a 6-week *Action Learning Sprint* under Full Mutual NDA and 100% Client IP Ownership, explore our corporate track:
- Official page: [binovainstitute.com/financial-decision-canvas](https://binovainstitute.com/financial-decision-canvas/)
- Informal MBA & 26 Practical Playbooks: [binovainstitute.com/blog](https://binovainstitute.com/blog/)
- Boardroom Approval Pack: [binovainstitute.com/boardroom-pack](https://binovainstitute.com/boardroom-pack/)
- Corporate inquiry form: [tally.so/r/0V8M0Q](https://tally.so/r/0V8M0Q)
- LinkedIn: [linkedin.com/company/binovainstitute](https://www.linkedin.com/company/binovainstitute/)
- Threads Ecosystem: [@binovainstitute](https://www.threads.com/@binovainstitute) | [@bisnisframework](https://www.threads.com/@bisnisframework) | [@inovasiframework](https://www.threads.com/@inovasiframework)
- Email: `info@binovainstitute.com`
