# Changelog

All notable changes to **SOGF** are documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-30

### Added

- **Layer 1 Charter**: Root `AGENTS.md` constitution, `plugin.json` manifest, and `.agents/skills.json` workspace discovery config.
- **Five Governance Skills (`skills/`)**:
  - `sogf-dispatch`: Coasean Transaction Cost routing, Fayol Span-of-Control caps, and RACI Work Order schemas.
  - `sogf-lean-ops`: Toyota Production System JIT context loading, Kanban WIP write-scope isolation, Poka-Yoke preview-confirm gates, and Andon Cord escalation.
  - `sogf-internal-control`: Principal-Agent Segregation of Duties (`Maker != Checker`) and IIA Three Lines of Defense verification rubrics.
  - `sogf-srm-finops`: Silicon HR `P1`–`P4` job grading, zero-based context budget accounting, and 4D Silicon Balanced Scorecard metrics.
  - `sogf-seci-evolution`: Nonaka SECI knowledge spiral and Chris Argyris double-loop Toyota A3 postmortem workflow.
- **Dual-Format Silicon Workforce Roles (`agents/`)**: `sogf-orchestrator`, `sogf-scout`, `sogf-maker`, `sogf-checker`, and `sogf-auditor` in both Markdown (`agents/*.md`) and OpenAI Codex TOML (`agents/codex/*.toml`).
- **P1 Deterministic Governance CLI (`bin/sogf`)**: Zero-dependency Python `>= 3.11` CLI providing `lint`, `dispatch`, `verify-handoff`, `context-budget`, `audit-log`, `scorecard`, `install`, and `uninstall`.
- **Tests and CI**: `tests/test_sogf_cli.py` unit test suite, `examples/` sample artifacts, and `.github/workflows/check.yml` continuous integration workflow.
