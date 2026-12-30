---
name: sogf-dispatch
description: >-
  Automatically evaluate task complexity in the main session using Coasean
  Transaction Cost Economics, Fayol's Span of Control, Mintzberg's coordination
  mechanisms, and RACI accountability to route work into Tier 1 (monolith-jit),
  Tier 2 (sod-cell), or Tier 3 (map-reduce-swarm), staff `core` domain
  specialists under SOGF Work Orders, and schedule default post-task evaluation.
  Activate automatically at the start of any non-trivial, multi-file,
  multi-module, high-risk, or multi-agent task. Do not activate for trivial
  single-turn factual answers or one-line edits.
---

# SOGF Coasean Dispatch & `SOGF × Core` Matrix Routing

This skill translates **Transaction Cost Economics (Ronald Coase)**, **Mintzberg's Five Coordination Mechanisms**, **Fayol's Span of Control**, and **Matrix Organization Design** into deterministic main-session orchestration decisions.

## Step 1: Automatic Main-Session Triage (`1` to `5`)

At the start of any non-trivial engineering, architecture, or multi-file task in the main session, score the incoming request on four Coasean dimensions (`1` = minimal, `5` = extreme):

1. **`coupling` (State & Context Coupling)**: How tightly subtasks depend on shared intermediate reasoning or mutate the exact same files (`5` = deeply entangled single algorithm; `1` = independent modules/shards).
2. **`pollution` (Context Window Pollution)**: How much raw intermediate noise (large codebase grep dumps, multi-doc research, verbose test logs) exploration will generate (`5` = >30 KB raw noise; `1` = fits cleanly in <4 KB).
3. **`blast_radius` (Risk & Irreversibility)**: Cost of a silent defect, subtle regression, security flaw, or reward-hacking shortcut (`5` = critical architecture/security/production state; `1` = throwaway scratch query).
4. **`parallelism` (Horizontal Partitionability)**: Degree to which work splits into disjoint shards (`5` = 4+ independent modules/files/angles; `1` = strictly sequential).

Run the deterministic P1 dispatcher instead of estimating by intuition:

```sh
sogf dispatch \
  --title "<short task title>" \
  --coupling <1-5> \
  --pollution <1-5> \
  --blast-radius <1-5> \
  --parallelism <1-5>
```

## Step 2: Select Topology & Bind `core` Domain Specialists (Matrix Staffing)

| Topology Tier | Trigger Condition | Active Roles & Mintzberg Mechanism | Span & WIP Rules |
| :--- | :--- | :--- | :--- |
| **Tier 1: `monolith-jit`**<br>(Vertical Integration) | $\Delta V \le 0$ and `blast_radius <= 2` | Primary Agent + on-demand `SKILL.md` (*Standardization of Skills*) | `0` subagents; zero handoff serialization tax |
| **Tier 2: `sod-cell`**<br>(Segregation-of-Duties Cell) | `blast_radius >= 3` or moderate `pollution`, low-to-medium `parallelism` | Optional `sogf-scout [C]` $\rightarrow$ Primary/`sogf-orchestrator [A]` $\rightarrow$ `[R] Maker (core specialist)` $\rightarrow$ `[Gate] Checker` | `2–4` total nodes; Maker and Checker never share context |
| **Tier 3: `map-reduce-swarm`**<br>(Sharded Task Force) | $\Delta V > 0$ and `parallelism >= 4` with disjoint write scopes | Primary/`sogf-orchestrator [A]` dispatches partitioned `sogf-scout` or `core` Maker shards $\rightarrow$ aggregates digests $\rightarrow$ `[Gate] Checker` | Max **5 heterogeneous roles**; write shards MUST own disjoint `allowed_paths` |

### Matrix Staffing Map (`SOGF Governance Axis × Core Domain Axis`)

When delegating Tier 2 or Tier 3 Work Orders, pair SOGF's governance contract with the matching specialist subagent from the `core` module:

- **Systems / Rust / Native (`[R] Maker`)**: `rust-engineer`, `performance-engineer`
- **Frontend / UI / Mobile (`[R] Maker`)**: `react-specialist`, `frontend-developer`, `typescript-pro`, `ui-designer`, `ui-fixer`, `mobile-developer`
- **Backend / API / JVM (`[R] Maker`)**: `backend-developer`, `fullstack-developer`, `api-designer`, `java-architect`, `spring-boot-engineer`
- **Database / SQL (`[R] Maker`)**: `postgres-pro`, `sql-pro`, `database-administrator`
- **Infra / DevOps / Release (`[R] Maker`)**: `devops-engineer`, `docker-expert`, `kubernetes-specialist`, `operations-engineer`, `git-workflow-manager`, `dependency-manager`
- **AI / Prompt / Docs / Product (`[R] Maker` or `[C] Scout`)**: `llm-architect`, `prompt-engineer`, `documentation-engineer`, `api-documenter`, `business-analyst`, `product-manager`
- **General Fallback (`[R] Maker`)**: `sogf-maker`
- **2nd-Line Independent Verification (`[Gate] Checker`, Read + Test Only)**: `sogf-checker`, `code-reviewer`, `qa-expert`

## Step 3: Issue Typed Work Orders Before Delegation

Never send vague conversational prompts ("please help implement X") to subagents. Every delegated assignment must carry a structured **Work Order** conforming to [references/work-order-schema.md](./references/work-order-schema.md):

- **Single `Accountable (A)` owner**: The primary session / orchestrator retains sign-off accountability.
- **Explicit Scope Boundaries**: `allowed_paths` (writable globs) and `forbidden_paths` (immutable tests, secrets, or sibling shards).
- **Immutable Definition of Done (`dod`)**: Executable commands and measurable acceptance predicates that the Maker is forbidden from weakening.
- **FinOps Budget & Andon Triggers**: `max_rework_rounds` (default `2`) and explicit conditions requiring immediate `ANDON_BLOCKED` escalation.

```sh
sogf dispatch \
  --title "Implement feature X" \
  --coupling 2 --pollution 4 --blast-radius 4 --parallelism 2 \
  --emit-work-order .sogf/work-orders/WO-001.json
```

## Step 4: Cross-Tool Runtime Instantiation & Default Post-Task Evaluation

- **Pre-registered Multi-Tool Subagents** (distributed via LocalSkillHub across Antigravity `localskillhub-agents`, Claude Code `.claude/agents/`, Codex `.codex/agents/`, Gemini CLI `.gemini/agents/`, OpenCode `.opencode/agents/`, Copilot `.copilot/agents/`): Invoke the `core` specialist or `sogf-*` subagent directly by name.
- **Default-On Post-Task Evaluation**: Upon task completion—unless the user explicitly opted out (`no eval` / `skip eval` / `without evaluation` / `--no-eval`, or an explicit opt-out instruction in the user's language)—automatically execute `sogf post-eval` (see `sogf-srm-finops`) to log `.sogf/ledger.jsonl` telemetry and output the closing **SOGF Post-Task Evaluation** summary block.
