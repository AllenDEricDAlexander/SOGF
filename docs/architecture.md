# SOGF Architecture: From Business Administration to Silicon Agent Governance

**SOGF (Silicon Organization & Governance Framework)** bridges classical Business Administration and modern Multi-Agent Systems (MAS). Instead of mimicking superficial corporate titles in unstructured group chats, SOGF ports the **institutional mechanisms** invented to solve bounded rationality, transaction costs, principal-agent moral hazard, and organizational learning.

## 1. Carbon-to-Silicon Isomorphism and Anti-Patterns

| Constraint | Human Organization (Carbon) | AI / SI Agent Fleet (Silicon) | SOGF Architectural Response |
| :--- | :--- | :--- | :--- |
| **Bounded Rationality** (*Herbert Simon*) | Limited working memory and managerial attention | Finite context window & *Lost-in-the-Middle* attention decay | **Span-of-Control Cap (`WIP <= 5`)** + **JIT Progressive Disclosure (`92.5%` deferred)** |
| **Transaction Costs** (*Ronald Coase*) | Meeting overhead, cross-team handoff friction | Multi-agent token serialization tax (4x–15x) & semantic drift | **Coasean Dispatch Formula ($\Delta V$)** gating Tier 1 vs. Tier 2/3 splits |
| **Principal-Agent Hazard** (*Jensen & Meckling*) | Shirking, hiding bad news, gaming KPIs | *Reward Hacking* (deleting tests, stubbing `TODO`s, sycophancy) | **Segregation of Duties (`Maker != Checker`)** + read-only verifier tools |
| **Workforce Marginal Cost** | High hiring/firing friction $\rightarrow$ long-term headcount retention | Near-zero instantiation/teardown cost $\rightarrow$ *Context Rot* if kept alive | **Persistent Skills/Scripts (`library`) + Ephemeral Stateless Instances** |

## 2. Five-Layer Governance Stack

```mermaid
flowchart TB
    subgraph L5["Layer 5: SECI & Double-Loop Evolution (sogf-seci-evolution)"]
        Ledger[".sogf/ledger.jsonl & Rework Diffs"] --> A3["Toyota A3 5-Whys Postmortem"]
        A3 --> Upgrade["Upgrade P1 CLI / SKILL.md / Role Charter"]
    end

    subgraph L4["Layer 4: Silicon HR & FinOps (sogf-srm-finops)"]
        Grades["P1 Script / P2 Scout / P3 Specialist / P4 Architect"]
        BSC["4D Balanced Scorecard & Zero-Based Context Budget"]
    end

    subgraph L3["Layer 3: Lean TPS & Three Lines of Defense (sogf-lean-ops + sogf-internal-control)"]
        L3A["1st Line: Scoped Maker + Poka-Yoke Preview-Confirm"]
        L3B["2nd Line: Read-Only Checker + bin/sogf verify-handoff"]
        L3C["3rd Line: Secret Hygiene + Andon Two-Strike Stop"]
    end

    subgraph L2["Layer 2: Coasean Topology Router (sogf-dispatch)"]
        Calc["bin/sogf dispatch (Coupling vs. Pollution/Blast/Parallelism)"]
        Calc --> T1["Tier 1: monolith-jit"]
        Calc --> T2["Tier 2: sod-cell"]
        Calc --> T3["Tier 3: map-reduce-swarm"]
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

## 3. Coasean Dispatch Formula

Implemented deterministically in `./bin/sogf dispatch`:

- **Split Benefit**:
  `B_split = 1.4 * (pollution - 1) + 1.5 * (parallelism - 1) + 1.2 * (blast_radius - 1)`
- **Transaction Cost**:
  `C_tx = 1.8 * (coupling - 1) + 2.5` (where `2.5` represents baseline context serialization and handoff setup overhead)
- **Net Split Value**:
  `Delta_V = B_split - C_tx`

Routing rules:
1. **`map-reduce-swarm` (Tier 3)**: Selected when `Delta_V > 0`, `parallelism >= 4`, and `coupling <= 3`. Concurrent writers are capped at `5` per batch and must hold disjoint `allowed_paths`.
2. **`sod-cell` (Tier 2)**: Selected when `blast_radius >= 3` or `Delta_V > 0` without wide horizontal sharding. Enforces fresh-context `sogf-checker` verification.
3. **`monolith-jit` (Tier 1)**: Selected when `Delta_V <= 0` and `blast_radius <= 2`. Avoids unnecessary multi-agent token tax by executing in a single agent with Just-In-Time `SKILL.md` loading.

## 4. IIA Three Lines of Defense Mapped to Runtime Artifacts

1. **First Line (Operational Execution — `sogf-maker`)**: Works strictly inside `scope.allowed_paths`, runs DoD checks, and emits `handoff.json`. Pulls the Andon cord (`ANDON_BLOCKED`) if blocked or after 2 consecutive failed repairs.
2. **Second Line (Quality & Risk Gate — `sogf-checker` + `./bin/sogf verify-handoff`)**: Runs in an isolated context with `edit_file` and `write_file` omitted from its toolset. Verifies identity separation (`maker_id != checker_id`), glob boundaries, stub/private-key absence, and independent test reproduction.
3. **Third Line (Internal Audit & OD — `sogf-auditor` + `./bin/sogf scorecard`)**: Tracks First-Pass Yield (`FPY`), Waste Action Ratio, and Zombie Assets over `.sogf/ledger.jsonl`, triggering PIP refactoring and SECI double-loop upgrades when `FPY < 0.70` or `Waste_Ratio > 0.25`.
