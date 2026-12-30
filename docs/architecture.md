# SOGF Architecture: From Business Administration to Wave-Parallel Silicon Governance

**SOGF (Silicon Organization & Governance Framework)** bridges classical Business Administration and modern Multi-Agent Systems (MAS). Instead of mimicking superficial corporate titles in unstructured group chats—or collapsing complex missions into a single overloaded agent—SOGF ports the **institutional mechanisms** invented to solve bounded rationality, transaction costs, principal-agent moral hazard, matrix specialization, and organizational learning.

## 1. Carbon-to-Silicon Isomorphism and Anti-Patterns

| Constraint | Human Organization (Carbon) | AI / SI Agent Fleet (Silicon) | SOGF v2 Architectural Response |
| :--- | :--- | :--- | :--- |
| **Bounded Rationality** (*Herbert Simon*) | Limited working memory and managerial attention | Finite context window & *Lost-in-the-Middle* attention decay | **Per-Wave Span-of-Control Cap (`WIP <= 5` concurrent/wave)** + **JIT Progressive Disclosure (`> 92%` deferred)** |
| **Transaction Costs** (*Ronald Coase*) | Meeting overhead, cross-team handoff friction | Multi-agent token serialization tax & semantic drift | **Coasean Dispatch Formula (`Delta_V`)** gating Tier 1 (`0` subagents) vs. Tier 2 (`2–5`) & Tier 3 (`3–9` subagents) |
| **Principal-Agent Hazard** (*Jensen & Meckling*) | Shirking, hiding bad news, gaming KPIs | *Reward Hacking* (deleting tests, stubbing `TODO`s, sycophancy) | **Three-Way SoD (`Orchestrator [A] != Maker [R] != Checker [Gate]`)** + read-only / dual-lens verifiers |
| **Delegation Collapse** (*Fayol / Matrix Org*) | Lead micromanaging IC work or serializing every step | Orchestrator hoarding `[R]` edits or spawning only `1` generic subagent | **Three-Wave Parallel Fan-Out (`Wave 1 -> Wave 2 -> Wave 3`)** + **`multi_agent_leverage` & `under_delegated` Audits** |
| **Workforce Marginal Cost** | High hiring/firing friction $\rightarrow$ long-term headcount retention | Near-zero instantiation/teardown cost $\rightarrow$ *Context Rot* if kept alive | **Persistent Skills/Scripts (`library`) + Ephemeral Wave-Scoped Instances** |

## 2. Five-Layer Governance Stack

```mermaid
flowchart TB
    subgraph L5["Layer 5: SECI & Double-Loop Evolution (sogf-seci-evolution)"]
        Ledger[".sogf/ledger.jsonl & Rework Diffs"] --> A3["Toyota A3 5-Whys Postmortem"]
        A3 --> Upgrade["Upgrade P1 CLI / SKILL.md / Role Charter"]
    end

    subgraph L4["Layer 4: Silicon HR & FinOps (sogf-srm-finops)"]
        Grades["P1 Script / P2 Scout / P3 Specialist / P4 Architect"]
        BSC["4D Scorecard, multi_agent_leverage & Zero-Based Context Budget"]
    end

    subgraph L3["Layer 3: Wave-Parallel Lean TPS & Three Lines of Defense (sogf-lean-ops + sogf-internal-control)"]
        L3A["Waves 1-2: Parallel Scouts + Contract-Frozen Matrix Makers (Poka-Yoke)"]
        L3B["Wave 3: Independent / Dual-Lens Checkers + bin/sogf verify-handoff"]
        L3C["3rd Line: Secret Hygiene, Anti-Collapse Gate & Andon Two-Strike Stop"]
    end

    subgraph L2["Layer 2: Coasean Topology Router (sogf-dispatch)"]
        Calc["bin/sogf dispatch (Coupling vs. Pollution / Blast / Parallelism)"]
        Calc --> T1["Tier 1: monolith-jit (0 subagents)"]
        Calc --> T2["Tier 2: sod-cell (2-5 subagents across waves)"]
        Calc --> T3["Tier 3: map-reduce-swarm (3-9 subagents, WIP <= 5/wave)"]
    end

    subgraph L1["Layer 1: Constitutional Charter & Assets"]
        Assets["AGENTS.md + skills/* + agents/*.md + agents/codex/*.toml"]
    end

    Upgrade --> Assets
    L1 --> L2
    L2 --> L3
    L3 --> L4
    L3 --> Ledger
```

## 3. Coasean Dispatch Formula and Tier Thresholds

Implemented deterministically in `./bin/sogf dispatch` across four `1`–`5` task dimensions (`coupling`, `pollution`, `blast_radius`, `parallelism`):

- **Split Benefit**:
  `B_split = 1.4*(pollution - 1) + 1.8*(parallelism - 1) + 1.3*(blast_radius - 1)`
- **Transaction Cost**:
  `C_tx = 1.4*(coupling - 1) + 1.6` (where `1.6` represents baseline typed Work Order and Handoff serialization overhead)
- **Net Split Value**:
  `Delta_V = B_split - C_tx`

| Topology Tier | Deterministic Trigger Thresholds | Subagent Envelope & Concurrency | Organizational Archetype & SoD Contract |
| :--- | :--- | :--- | :--- |
| **Tier 1: `monolith-jit`** | `Delta_V <= 0` and `blast_radius <= 2` | **`0` subagents** | **Vertical Integration**: Executes directly in the primary agent with Just-In-Time `SKILL.md` loading and zero handoff tax. |
| **Tier 2: `sod-cell`** | `blast_radius >= 3` or `Delta_V > 0` (when `parallelism < 3` or `coupling > 3`) | **`2–5` distinct subagents across waves** (`WIP <= 5` per wave) | **Multi-Role Specialist Cell**: Enforces `Orchestrator [A] != Maker [R] != Checker [Gate]` across domain specialists and cold verifiers. |
| **Tier 3: `map-reduce-swarm`** | `Delta_V > 0`, `parallelism >= 3` (`2–3+` disjoint modules or fullstack layers), and `coupling <= 3` | **`3–9` subagents across waves** (`WIP <= 5` concurrent per wave) | **Multi-Wave Parallel Swarm**: Contract-frozen parallel Matrix Makers with strictly disjoint `allowed_paths` plus independent verification. |

## 4. Three-Wave Parallel Fan-Out & Anti-Single-Subagent Governance

To prevent **Single-Subagent Collapse** (where a Tier 2/3 mission degenerates into the Orchestrator doing `[R]` edits itself or delegating everything to a single subagent), SOGF v2 structures multi-agent execution into three synchronized waves:

```mermaid
flowchart LR
    Orch["Orchestrator [A] (Coasean Triage)"] --> W1["Wave 1: Parallel Discovery (2-3 Read-Only Scouts [C])"]
    W1 --> Freeze["Contract Freeze (Interfaces + Disjoint allowed_paths)"]
    Freeze --> W2["Wave 2: Parallel Matrix Makers (core Domain Specialists [R], WIP <= 5/wave)"]
    W2 --> W3["Wave 3: Independent / Dual-Lens Checkers ([Gate], 2 Checkers if blast_radius >= 4)"]
    W3 --> Eval["post-eval & scorecard (multi_agent_leverage / under_delegated audit)"]
```

1. **Wave 1 — Parallel Discovery (`[C]` Consulted Analysts)**:
   When exploring `>= 4` files or `>= 2` subsystems, the Orchestrator dispatches **`2–3` concurrent read-only `sogf-scout` or domain `[C]` analysts** in one parallel batch turn. Each scout absorbs raw search/log noise and returns a `<= 80`-line cited Evidence Brief (`file:line`).
2. **Wave 2 — Contract-Frozen Parallel Matrix Makers (`[R]` Responsible Specialists)**:
   Before mutating code or docs, the Orchestrator freezes shared interfaces/schemas, partitions strictly disjoint `allowed_paths` (and explicit `forbidden_paths`), and launches matching `core` domain specialists (or `sogf-maker` fallback shards) **in a single parallel batch turn**. The `Orchestrator [A]` retains architecture, WIP arbitration, and sign-off accountability—it does **not** hoard `[R]` implementation work.
3. **Wave 3 — Independent / Dual-Lens Verification (`[Gate]` Verifiers)**:
   Completed Wave-2 Handoff Manifests undergo cold verification by an independent read-only Checker (`sogf-checker`, `code-reviewer`, or `qa-expert`). Whenever `blast_radius >= 4`, Wave 3 fans out **`2` concurrent orthogonal Checkers** (for example, `code-reviewer` auditing architecture/security invariants + `qa-expert` or `sogf-checker` reproducing behavioral DoD and edge-case tests) alongside `./bin/sogf verify-handoff`.
4. **Per-Wave `WIP <= 5` Semantics & Anti-Collapse Telemetry**:
   - **Per-Wave Concurrency Cap**: Fayol's `WIP <= 5` limits **concurrently active subagents within any single wave**, *not* total subagents across the entire mission—enabling `2–5` subagents in Tier 2 and `3–9` total subagents across Waves 1–3 in Tier 3 while keeping per-wave synthesis bounded.
   - **Anti-Collapse Scorecard Metrics**: `./bin/sogf post-eval` and `./bin/sogf scorecard` compute **`multi_agent_leverage`** across delegated roles and flag **`under_delegated`** execution whenever a Tier 2 or Tier 3 Work Order collapses into a single subagent or bypasses independent `[Gate]` verification.

## 5. IIA Three Lines of Defense Mapped to Runtime Artifacts

1. **First Line (Wave-2 Operational Execution — `core` Specialist / `sogf-maker`)**: Works strictly inside `scope.allowed_paths` against frozen Wave-2 contracts, runs 1st-line DoD checks, and emits `handoff.json`. Pulls the Andon cord (`ANDON_BLOCKED`) immediately if blocked or after 2 consecutive failed repairs on the same defect.
2. **Second Line (Wave-3 Quality & Risk Gate — `sogf-checker` / Dual-Lens Checkers + `./bin/sogf verify-handoff`)**: Runs in an isolated context with `edit_file` and `write_file` omitted from its toolset (expanding to `2` concurrent orthogonal Checkers when `blast_radius >= 4`). Verifies three-way identity separation (`Orchestrator [A] != Maker [R] != Checker [Gate]`), glob boundaries, stub/private-key absence, and independent test reproduction.
3. **Third Line (Internal Audit & OD — `sogf-auditor` + `./bin/sogf post-eval` & `./bin/sogf scorecard`)**: Tracks First-Pass Yield (`FPY`), Waste Action Ratio, **`multi_agent_leverage`**, **`under_delegated`** single-subagent collapse flags, and Zombie Assets over `.sogf/ledger.jsonl`, triggering PIP refactoring and SECI double-loop upgrades when `FPY < 0.70`, `Waste_Ratio > 0.25`, or chronic under-delegation is detected.
