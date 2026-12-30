# SOGF

<p align="center">
  <img src="docs/assets/mark.svg" alt="SOGF" width="72">
</p>

<p align="center">
  <a href="https://github.com/AllenDEricDAlexander/SOGF/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/AllenDEricDAlexander/SOGF/check.yml?branch=main&amp;label=CI" alt="CI Status"></a>
  <img src="https://img.shields.io/badge/python-%3E%3D3.11-3776AB" alt="Python >= 3.11">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/AllenDEricDAlexander/SOGF" alt="MIT License"></a>
</p>

English | [简体中文](README.zh-CN.md)

Management-science governance kit (Skills, Agents, and P1 CLI) for reliable, low-waste multi-agent AI engineering.

**SOGF (Silicon Organization & Governance Framework)** translates proven institutions from Business Administration — **Coasean Transaction Cost Economics**, **Mintzberg's Coordination Mechanisms**, **Fayol's Span of Control**, **Principal-Agent Segregation of Duties (SoD)**, **Toyota Lean Production (JIT, Poka-Yoke, Andon)**, **Balanced Scorecards**, and **Nonaka's SECI Knowledge Spiral** — into drop-in AI Agent Skills, dual-format Subagent definitions, and a zero-dependency deterministic CLI (`bin/sogf`).

SOGF is designed for developers and engineering teams orchestrating complex tasks in **Antigravity (`agy`)**, **Claude Code**, **OpenAI Codex**, and compatible Open Agent Skill environments. It is **not** a hosted SaaS platform or heavyweight Python agent runtime; it mounts directly into your existing coding agents via explicit symbolic links or plugin discovery.

## Features

- **Coasean transaction-cost router (`sogf-dispatch`)**: Scores coupling, context pollution, blast radius, and parallelism (`1`–`5`) via `./bin/sogf dispatch` to route work into `monolith-jit` (Tier 1), `sod-cell` (Tier 2), or `map-reduce-swarm` (Tier 3) without ceremonial multi-agent token bloat.
- **Physical Segregation of Duties (`Maker != Checker`)**: Separates write-enabled `sogf-maker` instances from read-only `sogf-scout` and `sogf-checker` role definitions (available in both `agents/*.md` and `agents/codex/*.toml`), enforced deterministically by `./bin/sogf lint` and `./bin/sogf verify-handoff`.
- **Lean TPS error-proofing (`Poka-Yoke` & `Andon Cord`)**: Defaults workspace installation (`./bin/sogf install`) to read-only preview mode until `--confirm` is supplied, isolates parallel write scopes, and caps blind repair loops at 2 attempts before `ANDON_BLOCKED` escalation.
- **Zero-based context FinOps (`92.5%` progressive disclosure)**: Keeps the always-on `AGENTS.md` charter under `950` estimated tokens (`<= 2,000` cap) and defers `92.5%` of skill/schema tokens until on-demand activation, audited via `./bin/sogf context-budget`.
- **4D Silicon HR Scorecard and SECI double-loop evolution**: Logs execution telemetry to `.sogf/ledger.jsonl`, computes First-Pass Yield (`FPY`), Waste Action Ratio, and PIP/Zombie alerts via `./bin/sogf scorecard`, and guides Toyota A3 postmortems via `sogf-seci-evolution`.

## Project Status

> [!IMPORTANT]
> SOGF is currently at `v0.1.0` (Beta). All 5 skills, 5 dual-format subagent roles, and 8 `bin/sogf` CLI subcommands are verified in CI across Ubuntu and macOS. JSON schemas for Work Orders and Handoff Manifests may evolve in minor `0.x` releases prior to `v1.0.0`.

## Contents

- [Quick Start](#quick-start)
- [Requirements](#requirements)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Skills and Agent Roster](#skills-and-agent-roster)
- [Project Structure](#project-structure)
- [Architecture](#architecture)
- [Testing and Verification](#testing-and-verification)
- [Compatibility](#compatibility)
- [Security](#security)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [Maintainers](#maintainers)
- [License](#license)

## Quick Start

### Prerequisites

- Python `>= 3.11` (standard library only; zero `pip` dependencies)
- Git `>= 2.x`

### 1. Clone the repository

```sh
git clone https://github.com/AllenDEricDAlexander/SOGF.git
cd SOGF
```

### 2. Verify catalog integrity and context budget

```sh
./bin/sogf lint --root .
```

Expected output (with `<repo-root>` matching your local checkout path):

```json
{
  "status": "PASS",
  "root": "<repo-root>",
  "skills_count": 5,
  "agents_md_count": 5,
  "agents_toml_count": 5,
  "issues": []
}
```

### 3. Run a Coasean dispatch routing decision

```sh
./bin/sogf dispatch \
  --title "Refactor payment webhook signature verifier" \
  --coupling 2 \
  --pollution 4 \
  --blast-radius 5 \
  --parallelism 2
```

Expected output:

```json
{
  "title": "Refactor payment webhook signature verifier",
  "tier": "sod-cell",
  "coasean_economics": {
    "split_benefit": 10.5,
    "transaction_cost": 4.3,
    "delta_v": 6.2
  },
  "mintzberg_mechanism": "Segregation of Duties (Maker != Checker) + Standardization of Skills",
  "recommended_roles": [
    "sogf-orchestrator",
    "sogf-scout",
    "sogf-maker",
    "sogf-checker"
  ],
  "model_grades": {
    "orchestrator": "P4",
    "maker": "P3",
    "checker": "P3",
    "scout": "P2"
  },
  "span_of_control_cap": 5,
  "recommended_wip": 3
}
```

## Requirements

| Dependency | Minimum | Recommended | Notes |
| --- | --- | --- | --- |
| Python | `3.11` | `3.12+` | Uses standard library `tomllib` for Codex `.toml` validation; zero third-party packages |
| Git | `2.x` | Latest | Used for repository clone, diff inspection, and isolated worktrees |
| AI Agent Host | Any `SKILL.md` host | Antigravity, Claude Code, or Codex | Supports `.agents/skills/`, `.claude/`, `.codex/agents/`, and `plugin.json` |

## Installation

### Mount Directly as Current Workspace

Opening the `SOGF` repository root directly in **Antigravity** automatically loads `AGENTS.md` and discovers all 5 skills through `.agents/skills.json`.

### Install into Another Project Workspace (Two-Step Poka-Yoke Symlinks)

Mount SOGF skills and subagents into any target repository (`/path/to/your-project`) using explicit two-step preview and confirmation:

```sh
# Step 1: Preview planned symlinks (dry-run; writes nothing to disk)
./bin/sogf install --target /path/to/your-project --tools agy,claude,codex

# Step 2: Apply after verifying conflicts_count == 0
./bin/sogf install --target /path/to/your-project --tools agy,claude,codex --confirm
```

To cleanly remove all tracked SOGF symlinks from a target project:

```sh
./bin/sogf uninstall --target /path/to/your-project
./bin/sogf uninstall --target /path/to/your-project --confirm
```

## Configuration

SOGF operates without daemon processes, network ports, or environment secrets. Runtime artifacts and thresholds follow these defaults:

| Item / Flag | Default | Required | Description |
| --- | --- | --- | --- |
| `--root` | Repository root | No | Root directory containing `AGENTS.md`, `skills/`, and `agents/` |
| `--ledger` | `.sogf/ledger.jsonl` | No | Append-only JSONL execution ledger for `audit-log` and `scorecard` (gitignored) |
| `--tools` | `agy,claude,codex` | No | Target tool layouts for `install`: `.agents/skills`, `.claude/{skills,agents}`, `.codex/agents` |
| `ALWAYS_ON_TOKEN_CAP` | `2000` tokens | Built-in | Maximum estimated token ceiling for root `AGENTS.md` enforced by `lint` and `context-budget` |
| `max_rework_rounds` | `2` rounds | Work Order | Maximum repair cycles before `verify-handoff` triggers `ANDON_ESCALATE` |

## Usage

### 1. Emit a Typed RACI Work Order and Verify Maker Handoff

```sh
# Scaffold a Work Order JSON for a Tier 2 Maker-Checker task
./bin/sogf dispatch \
  --title "Implement webhook signature verifier" \
  --coupling 2 --pollution 4 --blast-radius 5 --parallelism 2 \
  --emit-work-order .sogf/work-orders/WO-001.json

# Run deterministic 2nd-line SoD, path-scope, and anti-stub verification on a sample handoff
./bin/sogf verify-handoff \
  --work-order examples/sample-work-order.json \
  --handoff examples/sample-handoff.json
```

### 2. Audit Context FinOps and Generate the 4D Silicon Balanced Scorecard

```sh
# Measure always-on charter overhead and skill progressive disclosure ratio
./bin/sogf context-budget --root .

# Compute First-Pass Yield (FPY), token averages by tier, and PIP alerts
./bin/sogf scorecard --ledger examples/sample-ledger.jsonl --root .
```

### 3. Generate or Serve the HTML Observability Console

```sh
# Aggregate .sogf/ledger.jsonl across projects into offline-ready dashboard/index.html
./bin/sogf dashboard

# Launch a local 127.0.0.1 live observability server with one-click ledger rescanning
./bin/sogf dashboard --serve --open
```

## Skills and Agent Roster

### Governance Skills (`skills/`)

| Skill Name | Management Science Origin | Runtime Responsibility |
| --- | --- | --- |
| `sogf-dispatch` | Coase Transaction Costs, Mintzberg, Fayol, RACI | Routes tasks into Tier 1/2/3 topologies, caps `WIP <= 5`, and issues typed Work Orders |
| `sogf-lean-ops` | Taylorism & Toyota Production System (TPS) | Enforces JIT context loading, disjoint parallel write locks, Poka-Yoke gates, and Andon halts |
| `sogf-internal-control` | Principal-Agent Theory & IIA Three Lines of Defense | Enforces `Maker != Checker` SoD and audits against 5 reward-hacking vectors |
| `sogf-srm-finops` | HR Job Grading (`P1`–`P4`) & Balanced Scorecard | Audits zero-based context budgets, First-Pass Yield (`FPY`), Zombie skills, and PIP alerts |
| `sogf-seci-evolution` | Nonaka SECI Spiral & Argyris Double-Loop Learning | Runs 5-Whys Toyota A3 retrospectives to upgrade `P1` CLI checks or `SKILL.md` SOPs |

### Silicon Workforce Agents (`agents/*.md` and `agents/codex/*.toml`)

| Agent Name | RACI | Grade | Write Privileges | Role Mandate |
| --- | --- | --- | --- | --- |
| `sogf-orchestrator` | `Accountable (A)` | `P4` | Work Orders only | Coasean triage, RACI delegation, Kanban WIP control, Andon arbitration, final sign-off |
| `sogf-scout` | `Consulted (C)` | `P2/P3` | **Read-Only** | Absorbs noisy codebase/web exploration and returns `<= 80`-line cited Evidence Briefs |
| `sogf-maker` | `Responsible (R)` | `P3` | **Scoped (`allowed_paths`)** | Executes one Work Order per domain SOPs, runs 1st-line DoD tests, emits Handoff Manifest |
| `sogf-checker` | `Verifier (Gate)` | `P3/P4` | **Read + Test Execution** | Cold 2nd-line verification without source-edit tools; emits `APPROVED` / `REWORK` / `ANDON` |
| `sogf-auditor` | `3rd-Line Audit` | `P3/P4` | Ledger & A3 proposals | Secret/compliance audit, 4D Balanced Scorecard, Context FinOps, and SECI evolution |

## Project Structure

```text
.
├── AGENTS.md                  # Layer 1: Always-on Silicon Corporate Charter (< 1,000 est. tokens)
├── plugin.json                # Native Antigravity plugin manifest
├── .agents/skills.json        # Workspace auto-discovery config for skills/
├── bin/sogf                   # P1 deterministic zero-dependency Python >= 3.11 CLI
├── dashboard/                 # Zero-dependency HTML observability console (template.html & index.html)
├── skills/                    # 5 modular Open Agent Skills + references/ contracts
├── agents/                    # 5 Markdown subagents (*.md) + Codex TOML mirrors (codex/*.toml)
├── examples/                  # Runnable sample Work Order, Handoff Manifest, and JSONL ledger
├── tests/test_sogf_cli.py     # Unit test suite for CLI, SoD gates, FinOps budget, and installer
└── docs/architecture.md       # Deep-dive mapping from Business Administration to MAS design
```

## Architecture

```mermaid
flowchart LR
    Request["Complex Task"] --> Dispatch["sogf-dispatch (bin/sogf dispatch)"]
    Dispatch -->|"Tier 1: Delta_V <= 0"| Mono["Single Agent + JIT SKILL.md"]
    Dispatch -->|"Tier 2/3: Delta_V > 0 or High Risk"| Scout["sogf-scout (Read-Only Brief)"]
    Scout --> Maker["sogf-maker (Scoped allowed_paths)"]
    Maker --> Gate["sogf-checker + bin/sogf verify-handoff"]
    Gate -->|"APPROVED"| Audit["bin/sogf audit-log & scorecard"]
    Gate -->|"REWORK (<= 2) / ANDON"| Dispatch
```

See [docs/architecture.md](docs/architecture.md) for the full 5-layer governance stack, Coasean mathematical model, and carbon-to-silicon anti-pattern analysis.

## Testing and Verification

Run the complete governance lint, context budget check, and unit test suite:

```sh
./bin/sogf lint --root .
./bin/sogf context-budget --root .
python3 -m unittest discover -s tests -v
```

## Compatibility

| Host / Runtime | Supported Assets | Integration Mechanism |
| --- | --- | --- |
| Antigravity (`agy`) | `AGENTS.md`, `skills/*`, `agents/*.md`, `plugin.json` | Native `.agents/skills.json`, `plugin.json`, or `./bin/sogf install --tools agy` |
| Claude Code | `skills/*`, `agents/*.md` | `./bin/sogf install --tools claude --confirm` (`.claude/skills/` & `.claude/agents/`) |
| OpenAI Codex | `AGENTS.md`, `skills/*`, `agents/codex/*.toml` | `./bin/sogf install --tools codex --confirm` (`.agents/skills/` & `.codex/agents/`) |
| Other `SKILL.md` Tools | `skills/*/SKILL.md` | Standard `.agents/skills/` symbolic links |

**Known Limitations**:
- **Windows Symbolic Links**: Running `./bin/sogf install --confirm` on Windows requires Developer Mode enabled or an account permitted to create symbolic links.
- **Host Tool Enforcement**: Tool allowlists in `agents/*.md` enforce capability isolation natively in hosts supporting subagent tool scoping (such as Antigravity and Claude Code); in hosts without per-subagent tool filtering, `./bin/sogf verify-handoff` acts as the deterministic 2nd-line compensating control.

## Security

Do not disclose security vulnerabilities in public issues. See [SECURITY.md](SECURITY.md) for private reporting via GitHub Security Advisories and details on SOGF's governance boundaries.

## Troubleshooting

### `ModuleNotFoundError: No module named 'tomllib'`

- **Cause**: Your default `python3` resolves to Python `3.10` or older (`tomllib` entered the standard library in Python `3.11`).
- **Fix**: Check `python3 --version` and run with Python `3.11+` (for example, `python3.12 ./bin/sogf lint`).

### `./bin/sogf install --confirm` exits with `ABORTED_ON_CONFLICT`

- **Cause**: One or more destination paths in the target workspace already exist as regular files or point to another symlink target.
- **Fix**: Run `./bin/sogf install --target <dir>` (without `--confirm`) to inspect rows with `"action": "conflict"`, back up or remove the conflicting path manually, and re-run with `--confirm`.

### `./bin/sogf lint` fails with `SoD violation`

- **Cause**: `write_file` or `edit_file` was added to `tools` in `agents/sogf-scout.md` or `agents/sogf-checker.md`.
- **Fix**: Remove write tools from read-only/verifier roles so Segregation of Duties remains physically enforced.

## Contributing

Issues and Pull Requests are welcome. Please review [CONTRIBUTING.md](CONTRIBUTING.md) for Segregation-of-Duties rules, context-budget ceilings, and the required CI verification checklist. See [CHANGELOG.md](CHANGELOG.md) for release history.

## Maintainers

- [@AllenDEricDAlexander](https://github.com/AllenDEricDAlexander)

## License

Licensed under the [MIT License](LICENSE).
