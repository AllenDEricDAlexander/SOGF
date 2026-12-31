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

- **Coasean transaction-cost router (`sogf-dispatch`)**: Scores coupling, context pollution, blast radius, and parallelism (`1`–`5`) via `./bin/sogf dispatch` (`Delta_V = B_split - C_tx`) to route work into `monolith-jit` (Tier 1, `0` subagents), `sod-cell` (Tier 2 Multi-Role Specialist Cell, `2–5` subagents across waves), or `map-reduce-swarm` (Tier 3 Multi-Wave Parallel Swarm, `3–9` subagents across waves, `WIP <= 5` concurrent per wave).
- **Three-wave parallel fan-out & anti-collapse orchestration**: Executes Tier 2/3 missions in synchronized waves—**Wave 1 Parallel Discovery** (`2–3` concurrent read-only scouts), **Wave 2 Contract-Frozen Parallel Matrix Makers** (disjoint `allowed_paths` across `core` domain specialists; `Orchestrator [A]` never hoards `[R]` implementation), and **Wave 3 Independent / Dual-Lens Verification** (`2` orthogonal Checkers when `blast_radius >= 4`).
- **Physical Segregation of Duties (`Orchestrator [A] != Maker [R] != Checker [Gate]`)**: Separates write-enabled `sogf-maker` / `core` specialists from read-only `sogf-scout` and `sogf-checker` role definitions (available in both `agents/*.md` and `agents/codex/*.toml`), enforced deterministically by `./bin/sogf lint` and `./bin/sogf verify-handoff`.
- **Lean TPS error-proofing (`Poka-Yoke` & `Andon Cord`)**: Defaults workspace installation (`./bin/sogf install`) to read-only preview mode until `--confirm` is supplied, isolates parallel write scopes per wave, and caps blind repair loops at 2 attempts before `ANDON_BLOCKED` escalation.
- **Zero-based context FinOps (`> 92%` progressive disclosure)**: Enforces a strict `<= 2,000` estimated token cap on the always-on `AGENTS.md` charter and defers `> 92%` of skill/schema tokens until on-demand activation, audited via `./bin/sogf context-budget`.
- **4D Silicon HR Scorecard, `multi_agent_leverage`, and SECI evolution**: Logs execution telemetry via `./bin/sogf post-eval` and `audit-log` to `.sogf/ledger.jsonl`, computes First-Pass Yield (`FPY`), Waste Action Ratio, **`multi_agent_leverage`**, **`under_delegated`** single-subagent collapse flags, and PIP/Zombie alerts via `./bin/sogf scorecard`, and guides Toyota A3 postmortems via `sogf-seci-evolution`.

## Project Status

> [!IMPORTANT]
> SOGF is currently at `v0.1.0` (Beta, with SOGF v2 Wave-Parallel & Anti-Collapse Governance). All 5 skills, 5 dual-format subagent roles, and 11 `bin/sogf` CLI subcommands are verified in CI across Ubuntu and macOS. JSON schemas for Work Orders and Handoff Manifests may evolve in minor `0.x` releases prior to `v1.0.0`.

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
    "split_benefit": 11.2,
    "transaction_cost": 3.0,
    "delta_v": 8.2
  },
  "mintzberg_mechanism": "Multi-Role Specialist Cell (Orchestrator != Maker != Checker)",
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
  "recommended_wip": 3,
  "min_subagents": 5,
  "execution_waves": {
    "wave_1_discovery": "2 read-only scout/analyst subagent(s) in parallel",
    "wave_2_execution": "2 dedicated core specialist Maker subagent(s) (Orchestrator MUST NOT self-implement [R])",
    "wave_3_verification": "2 independent read-only Checker subagent(s) in parallel"
  },
  "anti_collapse_rule": "Orchestrator [A] must delegate [R] Maker and [Gate] Checker to separate subagents (min_subagents >= 2); single-subagent collapse is a governance anti-pattern."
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
| `span_of_control_cap` | `WIP <= 5` / wave | Built-in | **Per-wave concurrency limit** (caps simultaneously active subagents per wave, not total mission subagents) |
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

### 2. Audit Context FinOps, Log Post-Eval Telemetry, and Generate the 4D Scorecard

```sh
# Measure always-on charter overhead and skill progressive disclosure ratio
./bin/sogf context-budget --root .

# Record default-on post-task evaluation across multi-wave roles (tracks multi_agent_leverage, layers_used & under_delegated)
./bin/sogf post-eval \
  --work-order-id WO-001 \
  --tier sod-cell \
  --layers-used 2 \
  --role "sogf-scout,backend-developer,code-reviewer,qa-expert" \
  --skill "sogf-dispatch,sogf-lean-ops,sogf-internal-control" \
  --outcome approved_first_pass \
  --rework-rounds 0 \
  --waste-actions 0 \
  --total-actions 12

# Compute First-Pass Yield (FPY), multi_agent_leverage, under_delegated flags, and PIP alerts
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
| `sogf-dispatch` | Coase Transaction Costs, Mintzberg, Fayol, RACI | Routes Tier 1/2/3 wave topologies, bounds per-wave `WIP <= 5`, and issues Matrix Work Orders |
| `sogf-lean-ops` | Taylorism & Toyota Production System (TPS) | Enforces JIT context loading, contract-frozen disjoint `allowed_paths`, Poka-Yoke gates, and Andon halts |
| `sogf-internal-control` | Principal-Agent Theory & IIA Three Lines of Defense | Enforces `Orchestrator [A] != Maker [R] != Checker [Gate]` SoD and dual-lens Wave-3 verification |
| `sogf-srm-finops` | HR Job Grading (`P1`–`P4`) & Balanced Scorecard | Audits context budgets, `FPY`, `multi_agent_leverage`, `under_delegated` collapse flags, Zombie skills, and PIPs |
| `sogf-seci-evolution` | Nonaka SECI Spiral & Argyris Double-Loop Learning | Runs 5-Whys Toyota A3 retrospectives to upgrade `P1` CLI checks or `SKILL.md` SOPs |

### Silicon Workforce Agents (`agents/*.md` and `agents/codex/*.toml`)

| Agent Name | RACI | Grade | Write Privileges | Role Mandate |
| --- | --- | --- | --- | --- |
| `sogf-orchestrator` | `Accountable (A)` | `P4` | Work Orders & integration | L1 Apex (or opt-in L2 Domain Sub-Orchestrator, `<= 3` layers hard cap): Coasean triage, RACI wave delegation, Andon arbitration, sign-off |
| `sogf-scout` | `Consulted (C)` | `P2/P3` | **Read-Only** | Absorbs noisy codebase/web exploration and returns `<= 80`-line cited Evidence Briefs |
| `sogf-maker` | `Responsible (R)` | `P3` | **Scoped (`allowed_paths`)** | Executes one Work Order per domain SOPs, runs 1st-line DoD tests, emits Handoff Manifest |
| `sogf-checker` | `Verifier (Gate)` | `P3/P4` | **Read + Test Execution** | Cold 2nd-line verification without source-edit tools; emits `APPROVED` / `REWORK` / `ANDON` |
| `sogf-auditor` | `3rd-Line Audit` | `P3/P4` | Ledger & A3 proposals | Secret/compliance audit, 4D Balanced Scorecard, Context FinOps, and SECI evolution |

## Project Structure

```text
.
├── AGENTS.md                  # Layer 1: Always-on Silicon Corporate Charter (<= 2,000 est. token cap)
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
    Dispatch -->|"Tier 1: Delta_V <= 0 & blast_radius <= 2"| Mono["Single Agent + JIT SKILL.md (0 subagents)"]
    Dispatch -->|"Tier 2 (2-5) / Tier 3 (3-9 subagents)"| W1["Wave 1: Parallel Discovery (2-3 Read-Only Scouts [C])"]
    W1 --> Freeze["Contract Freeze & Disjoint allowed_paths"]
    Freeze --> W2["Wave 2: Parallel Matrix Makers (core Specialists [R], WIP <= 5/wave)"]
    W2 --> W3["Wave 3: Independent / Dual-Lens Checkers ([Gate]) + verify-handoff"]
    W3 -->|"APPROVED"| Audit["post-eval & scorecard (multi_agent_leverage)"]
    W3 -->|"REWORK (<= 2) / ANDON"| Dispatch
```

### Coasean Formula and Tier Thresholds

`./bin/sogf dispatch` computes net multi-agent split value deterministically across four `1`–`5` inputs (`coupling`, `pollution`, `blast_radius`, `parallelism`):

- `B_split = 1.4*(pollution - 1) + 1.8*(parallelism - 1) + 1.3*(blast_radius - 1)`
- `C_tx = 1.4*(coupling - 1) + 1.6`
- `Delta_V = B_split - C_tx`

| Tier | Trigger Thresholds | Topology & Subagent Envelope | Governance Contract |
| --- | --- | --- | --- |
| **Tier 1 (`monolith-jit`)** | `Delta_V <= 0` and `blast_radius <= 2` | **Vertical Integration (`0` subagents)** | Primary agent loads domain `SKILL.md` Just-In-Time with zero handoff tax |
| **Tier 2 (`sod-cell`)** | `blast_radius >= 3` or `Delta_V > 0` (when `parallelism < 3` or `coupling > 3`) | **Multi-Role Specialist Cell (`2–5` distinct subagents across waves)** | Enforces `Orchestrator [A] != Maker [R] != Checker [Gate]` across waves |
| **Tier 3 (`map-reduce-swarm`)** | `Delta_V > 0`, `parallelism >= 3` (`2–3+` disjoint modules or fullstack layers), and `coupling <= 3` | **Multi-Wave Parallel Swarm (`3–9` subagents across waves, `WIP <= 5` concurrent/wave)** | Contract-frozen parallel Matrix Makers with strictly disjoint `allowed_paths` |

### Three-Wave Parallel Fan-Out and Anti-Collapse Governance

1. **Wave 1 (Parallel Discovery)**: Spawn `2–3` concurrent read-only `sogf-scout` or domain `[C]` analysts in one batch turn whenever exploring `>= 4` files or `>= 2` subsystems, returning `<= 80`-line cited Evidence Briefs.
2. **Wave 2 (Contract-Frozen Parallel Matrix Makers)**: Freeze shared interfaces, partition disjoint `allowed_paths`, and launch `core` domain specialists in a single parallel batch turn—`Orchestrator [A]` coordinates and arbitrates rather than hoarding `[R]` implementation.
3. **Wave 3 (Independent / Dual-Lens Verification)**: Run an independent read-only Checker in a fresh context, scaling to **`2` concurrent orthogonal Checkers** (`code-reviewer` + `qa-expert` / `sogf-checker`) whenever `blast_radius >= 4`.
4. **Per-Wave `WIP <= 5` & Anti-Collapse Telemetry**: `WIP <= 5` is a **per-wave concurrency limit** (not a total mission subagent ceiling). `./bin/sogf post-eval` and `./bin/sogf scorecard` track **`multi_agent_leverage`** and flag **`under_delegated`** single-subagent collapse whenever Tier 2/3 orders degenerate into `<= 1` subagent.

### Controlled 3-Layer Hierarchy, Native Step-Folded Work Record, and Non-Collapsing Stop-Hook Evaluation

1. **Occam's Razor & Hard 3-Layer Ceiling (`Main L1 -> Domain Sub-Orchestrator L2 -> Leaf Scout/Maker/Checker L3`)**: Standard Tier 1 (`1` layer: `L1`) and Tier 2/3 (`2` layers: `L1 Main -> L2 Specialists`) remain flat (`<= 2` layers) by default—Layer 3 is opened **only when strictly necessary** on ultra-complex multi-subsystem/multi-repo or `>= 6`-shard missions (`./bin/sogf dispatch ... --federated`). Layer-2 `sogf-orchestrator` instances delegate strictly subsetted `allowed_paths` verified via `./bin/sogf verify-handoff --parent-work-order`, and **Layer 4+ recursion is strictly forbidden** (Layer-2 never invokes `sogf-orchestrator` or `self`, and Layer-3 leaf roles carry zero subagent-spawning tools).
2. **Native IDE Step-Accordion Folding (`Worked for Xm › ⊙ N/N steps`) & Per-Subagent Work Outcomes**: In IDE/chat hosts (such as Antigravity), wave transitions, **per-subagent work outcome reports** (`Wave -> Role/Type` with `[Role](conversation://<id>)` link, assigned shard, and concrete findings, modified files + test counts, or Checker `APPROVED`/`REWORK` verdict), and the **`SOGF Post-Task Evaluation` summary** are emitted **alongside visible tool calls** (`update_steps` + `invoke_subagent` / final `run_command("sogf post-eval ...")`) so the host folds the entire work record inside a clean native **`Worked for Xm › ⊙ N/N steps`** bar while keeping the final `tools=[]` user reply completely uncluttered—never using HTML `<details>`/`<summary>` toggles or uncollapsed intermediate status bubbles.
3. **Turn-Accurate Pre-Reply `post-eval` & Non-Collapsing `stop-hook`**: On mutation turns, agents run `./bin/sogf post-eval` (recording `--layers-used 1..3`) as the final visible tool call **before** emitting the closing user reply, while pure read-only Q&A turns with zero current-turn mutations skip silently. If evaluation is ever missed on a mutation turn, `./bin/sogf stop-hook` enforces turn-accurate evaluation and instructs the agent to attach the subagent work record & evaluation to the `sogf post-eval` tool step and re-emit the **complete user-facing reply in full** in the final message—preventing IDE chat UIs from hiding the main answer inside collapsed steps.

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
