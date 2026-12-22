# Contributing Guide

Thank you for your interest in contributing to the open-source **Financial Decision Canvas** ecosystem by **Binova Institute**!

## Welcome Contributions
1. **New Audited Public-Company Case Studies:** Add verified financial benchmark summaries to `datasets/idx-fy2025-benchmarks.json` or propose new regional/global datasets (must include official audited annual report or filing URLs).
2. **Engine & Validation Improvements:** Handle additional edge cases, add unit tests in `core/engine.test.mjs`, or build SDK and MCP Server wrappers.
3. **Industry Adaptations & Translations:** Share domain-specific canvas walkthroughs (F&B, retail, light manufacturing, professional services, SaaS) or localized translations.

## Pull Request Workflow
1. Fork this repository and create a feature branch (for example, `feat/add-benchmark-case`).
2. Verify all unit tests pass locally by running `node core/engine.test.mjs`.
3. Open a Pull Request with a clear summary of your changes and supporting data sources.

By submitting a contribution, you agree that your work will be licensed under this repository's dual-scope open license (**CC BY-SA 4.0** for content/datasets and **Apache 2.0** for code).
