---
name: sogf-dispatch
description: >-
  Automatically evaluate task complexity in the main session using Coasean
  Transaction Cost Economics, per-wave Span of Control (WIP <= 5/wave),
  Mintzberg's coordination mechanisms, and RACI accountability to route work
  into Tier 1 (monolith-jit), Tier 2 (sod-cell, 2-5 subagents), or Tier 3
  (map-reduce-swarm, 3-9 subagents across waves), staff parallel `core` domain
  specialists under disjoint Work Orders, and schedule default post-task
  evaluation. Activate automatically at the start of any non-trivial,
  multi-file, multi-module, high-risk, or multi-agent task. Do not activate for
  trivial single-turn factual answers or one-line edits.
---

# SOGF Coasean Dispatch, Wave Parallelism & `SOGF x Core` Matrix Routing

This skill translates **Transaction Cost Economics (Ronald Coase)**, **Mintzberg's Five Coordination Mechanisms**, **Fayol's Per-Wave Span of Control**, and **Matrix Organization Design** into deterministic main-session orchestration decisions that eliminate both aimless multi-agent chatter and timid 1-subagent collapse.

## Step 1: Automatic Main-Session Triage (`1` to `5`)

At the start of any non-trivial engineering, architecture, or multi-file task in the main session, score the incoming request on four Coasean dimensions (`1` = minimal, `5` = extreme):

1. **`coupling` (State & Context Coupling)**: How tightly subtasks depend on shared intermediate reasoning or mutate the exact same lines (`5` = deeply entangled single algorithm; `3` = modules connected by a clear API/CLI contract; `1` = independent shards).
2. **`pollution` (Context Window Pollution)**: Raw intermediate exploration noise (`5` = >30 KB logs/dumps; `3` = scanning `>= 4` files or `>= 2` modules; `1` = fits cleanly in <4 KB).
3. **`blast_radius` (Risk & Irreversibility)**: Cost of a silent defect, regression, security flaw, or reward-hacking shortcut (`5` = critical architecture/security/production state; `3` = multi-file production feature; `1` = throwaway scratch query).
4. **`parallelism` (Horizontal & Cross-Layer Partitionability — Do NOT Under-Score)**:
   - `1` = Single tightly-coupled file or indivisible sequential algorithm.
   - `2` = **2 distinct layers, filesets, or angles** (e.g., code + tests/docs, or 2 exploration hypotheses) -> run a parallel Wave 1 or Wave 2 pair inside **Tier 2 `sod-cell`**.
   - `3` = **2-3 disjoint modules or fullstack layers** (e.g., Backend/CLI + Frontend/UI + Docs/Tests) -> **triggers Tier 3 `map-reduce-swarm`** (when `Delta_V > 0` and `coupling <= 3`).
   - `4` = **4 independent shards, packages, or components**.
   - `5` = **5+ independent shards** (batched across sequential waves capped at `Per-Wave WIP <= 5`).

Run the deterministic P1 dispatcher instead of estimating by intuition:

```sh
sogf dispatch \
  --title "<short task title>" \
  --coupling <1-5> \
  --pollution <1-5> \
  --blast-radius <1-5> \
  --parallelism <1-5>
```

## Step 2: Select Topology, Enforce Subagent Floors & Bind `core` Specialists

| Topology Tier | Trigger Condition | Active Wave Roles & Mintzberg Mechanism | Subagent Floor & Per-Wave WIP Rules |
| :--- | :--- | :--- | :--- |
| **Tier 1: `monolith-jit`**<br>(Vertical Integration) | `Delta_V <= 0` and `blast_radius <= 2` (`1-3` files) | Primary Agent + on-demand `SKILL.md` (*Standardization of Skills*) | **`0` subagents**; zero handoff serialization tax |
| **Tier 2: `sod-cell`**<br>(Segregation-of-Duties Cell) | `blast_radius >= 3` or `Delta_V > 0` with `parallelism <= 2` (or `coupling >= 4`) | `[A]` Orchestrator -> optional Wave 1 `sogf-scout` (`2-3` parallel if `>= 4` files) -> Wave 2 `1-2` parallel `core` `[R] Makers` -> Wave 3 `1-2` `[Gate] Checkers` | **`2-5` distinct subagents across waves** (`Per-Wave WIP <= 5`); **1-subagent collapse is forbidden** (`[A] != [R] != [Gate]`) |
| **Tier 3: `map-reduce-swarm`**<br>(Wave-Based Sharded Swarm) | `Delta_V > 0`, `parallelism >= 3`, and `coupling <= 3` with disjoint write scopes | `[A]` Orchestrator freezes contracts -> Wave 1 (`2-3` Scouts) -> Wave 2 (`2-5` concurrent `core` Maker shards) -> Wave 3 (`1-2` Checkers) | **`3-9` subagents across waves, `2-5` concurrent per wave** (`Per-Wave WIP <= 5`); write shards MUST own disjoint `allowed_paths` |

### Anti-Collapse Rule (`Orchestrator [A] != Maker [R]`)
In Tier 2 and Tier 3, the primary session is the **`Accountable [A]` Strategic Orchestrator & Integrator**. Writing all production code inside `[A]` and spawning only `1` Checker is an **Under-Delegation Anti-Pattern (`under_delegated`)** that pollutes strategic context and destroys parallel velocity.

### Four Multi-Agent Parallel Playbooks (Emit Peer Calls in One Turn)

Always launch all independent peer subagents of a wave **in the same assistant turn** (one parallel tool-call batch)—never drip peers sequentially turn-by-turn:

1. **Parallel Multi-Angle Scouting (Wave 1 Discovery)**:
   - *When*: Inspecting `>= 4` files, `>= 2` subsystems, unfamiliar external docs, or competing root-cause hypotheses.
   - *How*: Dispatch `2-3` concurrent read-only scouts/analysts (`sogf-scout`, `business-analyst`, `api-designer`, `ui-designer`) in **one turn**, giving each a focused directory or question. Synthesize their `<= 80`-line Evidence Briefs in `[A]`.
2. **Cross-Domain Fullstack Matrix (Wave 2 Heterogeneous Makers)**:
   - *When*: Deliverable spans distinct layers (`parallelism >= 2`, e.g., Backend/Rust/CLI + Frontend/React/UI + Docs/Tests).
   - *How*: `[A]` freezes shared schemas/APIs/flags first, assigns strictly disjoint `allowed_paths`, and dispatches concurrent `core` specialists (e.g., `rust-engineer`/`backend-developer` + `react-specialist`/`frontend-developer` + `documentation-engineer`) **in one parallel turn**.
3. **Homogeneous Sharded Map-Reduce (Wave 2 Horizontal Partitioning)**:
   - *When*: Uniform refactor, migration, skill/prompt upgrade, or audit across `3-5+` independent modules (`parallelism >= 3`).
   - *How*: Partition non-overlapping directory globs into shard Work Orders (`WO-001-S1`..`S5`) and launch `3-5` concurrent domain specialists per wave (batching shard `6+` into Wave 2b so per-wave `WIP <= 5`).
4. **Dual-Lens Verification Gate (Wave 3 Orthogonal Checkers)**:
   - *When*: `blast_radius >= 4`, security/data-integrity mutations, or cross-stack UI + backend deliverables.
   - *How*: Dispatch **`2` parallel read-only Checkers in one turn**—`code-reviewer`/`sogf-checker` (architecture, scope boundaries, 5-vector anti-reward-hacking diff audit) + `qa-expert` (adversarial edge cases, regression & integration execution). Require dual `APPROVED` verdicts before merge.

### Matrix Staffing Map (`SOGF Governance Axis x Core Domain Axis`)

Pair SOGF's governance contract with the vertical domain specialist from `core`:

- **Systems / Rust / Native (`[R] Maker`)**: `rust-engineer`, `performance-engineer`
- **Frontend / UI / Mobile (`[R] Maker`)**: `react-specialist`, `frontend-developer`, `typescript-pro`, `ui-designer`, `ui-fixer`, `mobile-developer`
- **Backend / API / JVM (`[R] Maker`)**: `backend-developer`, `fullstack-developer`, `api-designer`, `java-architect`, `spring-boot-engineer`
- **Database / SQL (`[R] Maker`)**: `postgres-pro`, `sql-pro`, `database-administrator`
- **Infra / DevOps / Release (`[R] Maker`)**: `devops-engineer`, `docker-expert`, `kubernetes-specialist`, `operations-engineer`, `git-workflow-manager`, `dependency-manager`
- **AI / Prompt / Docs / Product (`[R] Maker` or `[C] Scout`)**: `llm-architect`, `prompt-engineer`, `documentation-engineer`, `api-documenter`, `business-analyst`, `product-manager`
- **General Fallback (`[R] Maker`)**: `sogf-maker`
- **2nd-Line Independent Verification (`[Gate] Checker`, Read + Test Only)**: `sogf-checker`, `code-reviewer`, `qa-expert`

## Step 3: Issue Typed Work Orders Before Wave Delegation

Never send vague conversational prompts ("please help implement X") to subagents. Every delegated assignment must carry a structured **Work Order** conforming to [references/work-order-schema.md](./references/work-order-schema.md):

- **Single `Accountable (A)` owner**: The primary session / orchestrator retains contract-freeze and sign-off accountability without self-implementing `[R]`.
- **Disjoint Wave Scopes**: Partition `allowed_paths` (writable globs) and `forbidden_paths` (immutable acceptance tests, secrets, and sibling Maker shards) across every concurrent Wave 2 Maker.
- **Immutable Definition of Done (`dod`)**: Executable commands and measurable acceptance predicates that Makers are forbidden from weakening.
- **FinOps Budget & Andon Triggers**: `max_rework_rounds` (default `2`) and explicit conditions requiring immediate `ANDON_BLOCKED` escalation.

```sh
sogf dispatch \
  --title "Implement fullstack billing export" \
  --coupling 2 --pollution 4 --blast-radius 4 --parallelism 3 \
  --emit-work-order .sogf/work-orders/WO-001.json
```

## Step 4: Cross-Tool Runtime Instantiation & Default Post-Task Evaluation

- **Pre-registered Multi-Tool Subagents** (distributed via LocalSkillHub across Antigravity `localskillhub-agents`, Claude Code `.claude/agents/`, Codex `.codex/agents/`, Gemini CLI `.gemini/agents/`, OpenCode `.opencode/agents/`, Copilot `.copilot/agents/`): Invoke the `core` specialist or `sogf-*` subagent directly by name, batching all independent peers of the active wave in a single turn.
- **Default-On Post-Task Evaluation**: Upon task completion—unless the user explicitly opted out (`no eval` / `skip eval` / `without evaluation` / `--no-eval`, or an explicit opt-out phrase in the user's language)—automatically execute `sogf post-eval` (see `sogf-srm-finops`) passing all delegated wave roles (`--role "sogf-scout,backend-developer,react-specialist,code-reviewer,qa-expert"`) to log `.sogf/ledger.jsonl` telemetry, verify no `under_delegated` collapse occurred, and output the closing **SOGF Post-Task Evaluation** summary block.
