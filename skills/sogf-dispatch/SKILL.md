---
name: sogf-dispatch
description: >-
  Evaluate task complexity using Coasean Transaction Cost Economics, Fayol's
  Span of Control, Mintzberg's coordination mechanisms, and RACI accountability
  to route work into Tier 1 (monolith-jit), Tier 2 (sod-cell), or Tier 3
  (map-reduce-swarm) and issue typed Work Orders. Activate at the start of any
  complex, multi-module, high-risk, or multi-agent task. Do not activate for
  trivial single-turn factual answers or one-line edits.
---

# SOGF Coasean Dispatch & Organizational Routing

This skill translates **Transaction Cost Economics (Ronald Coase)**, **Mintzberg's Five Coordination Mechanisms**, and **Fayol's Span of Control** into deterministic multi-agent architecture decisions.

## Step 1: Score the Four Coasean Dimensions (`1` to `5`)

Before spawning subagents, score the incoming request on four dimensions (`1` = minimal, `5` = extreme):

1. **`coupling` (State & Context Coupling)**: How tightly subtasks depend on shared intermediate reasoning or mutate the exact same files (`5` = deeply entangled single algorithm; `1` = independent modules/shards).
2. **`pollution` (Context Window Pollution)**: How much raw intermediate noise (large codebase grep dumps, multi-doc research, verbose test logs) exploration will generate (`5` = >30 KB raw noise; `1` = fits cleanly in <4 KB).
3. **`blast_radius` (Risk & Irreversibility)**: Cost of a silent defect, subtle regression, security flaw, or reward-hacking shortcut (`5` = critical architecture/security/production state; `1` = throwaway scratch query).
4. **`parallelism` (Horizontal Partitionability)**: Degree to which work splits into disjoint shards (`5` = 4+ independent modules/files/angles; `1` = strictly sequential).

Run the deterministic P1 dispatcher instead of estimating by intuition:

```sh
./bin/sogf dispatch \
  --title "<short task title>" \
  --coupling <1-5> \
  --pollution <1-5> \
  --blast-radius <1-5> \
  --parallelism <1-5>
```

## Step 2: Apply the Selected Organizational Topology

| Topology Tier | Trigger Condition | Active Roles & Mintzberg Mechanism | Span & WIP Rules |
| :--- | :--- | :--- | :--- |
| **Tier 1: `monolith-jit`**<br>(Vertical Integration) | $\Delta V \le 0$ and `blast_radius <= 2` | Primary Agent + on-demand `SKILL.md` (*Standardization of Skills*) | `0` subagents; zero handoff serialization tax |
| **Tier 2: `sod-cell`**<br>(Segregation-of-Duties Cell) | `blast_radius >= 3` or moderate `pollution`, low-to-medium `parallelism` | Optional `sogf-scout [C]` $\rightarrow$ `sogf-orchestrator [A]` $\rightarrow$ `sogf-maker [R]` $\rightarrow$ `sogf-checker [Gate]` (*Standardization of Outputs + Direct Supervision*) | `2–4` total nodes; Maker and Checker never share context |
| **Tier 3: `map-reduce-swarm`**<br>(Sharded Task Force) | $\Delta V > 0$ and `parallelism >= 4` with disjoint write scopes | `sogf-orchestrator [A]` dispatches partitioned `sogf-scout` or `sogf-maker` shards $\rightarrow$ aggregates structured digests $\rightarrow$ `sogf-checker [Gate]` | Max **5 heterogeneous roles**; write shards MUST own disjoint `allowed_paths` |

## Step 3: Issue Typed Work Orders Before Delegation

Never send vague conversational prompts ("please help implement X") to subagents. Every delegated assignment must carry a structured **Work Order** conforming to [references/work-order-schema.md](./references/work-order-schema.md):

- **Single `Accountable (A)` owner**: The orchestrator retains sign-off accountability.
- **Explicit Scope Boundaries**: `allowed_paths` (writable globs) and `forbidden_paths` (immutable tests, secrets, or sibling shards).
- **Immutable Definition of Done (`dod`)**: Executable commands and measurable acceptance predicates that the Maker is forbidden from weakening.
- **FinOps Budget & Andon Triggers**: `max_rework_rounds` (default `2`) and explicit conditions requiring immediate `ANDON_BLOCKED` escalation.

Scaffold a validated JSON Work Order directly via CLI when running Tier 2 or Tier 3 workflows:

```sh
./bin/sogf dispatch \
  --title "Implement feature X" \
  --coupling 2 --pollution 4 --blast-radius 4 --parallelism 2 \
  --emit-work-order .sogf/work-orders/WO-001.json
```

## Step 4: Runtime Instantiation Across Agent Hosts

- **Pre-registered Subagents** (Claude Code `.claude/agents/`, Codex `agents/codex/*.toml`, Antigravity plugin): Invoke `sogf-scout`, `sogf-maker`, `sogf-checker`, or `sogf-auditor` directly by role name.
- **Dynamic Subagent Hosts** (e.g., Antigravity `define_subagent` + `invoke_subagent`): Read the target role definition from `agents/<role>.md` and enforce capability-level isolation (`EnableWriteTools: false` for `sogf-scout` and `sogf-checker`; `EnableWriteTools: true` only for `sogf-maker`).
