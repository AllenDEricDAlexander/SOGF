---
name: sogf-srm-finops
description: >-
  Run default-on post-task evaluation (unless explicitly opted out by the user)
  and manage the Silicon Workforce using Human Resource Management (SRM: P1-P4
  job grading, 4D Balanced Scorecard, PIP & zombie-asset pruning) and Managerial
  Accounting (AI FinOps context-budget accounting and activity-based token ROI).
  Activate automatically at the close of every non-trivial engineering/research
  task unless the user explicitly says not to evaluate, or when auditing context
  budgets and scorecards.
---

# SOGF Silicon Resource Management (SRM), AI FinOps & Default Post-Task Evaluation

This skill applies **Human Resource Management (Job Grading & Kaplan-Norton Balanced Scorecard)** and **Managerial Accounting (Activity-Based Costing & Zero-Based Context Budgeting)** to AI agent fleets, enforcing **default-on post-task evaluation** with an explicit user opt-out escape hatch.

## 1. Default-On Post-Task Evaluation Protocol (Opt-Out Only)

Post-task evaluation is **mandatory by default** at the conclusion of every non-trivial task (Tier 1, Tier 2, or Tier 3) that mutates files, configurations, or deliverables.

### Explicit Opt-Out Rule
Skip post-task evaluation **ONLY** if:
1. The user explicitly asks not to evaluate in the prompt or session (`skip eval`, `no eval`, `without evaluation`, `--no-eval`, or an explicit opt-out phrase in the user's language), OR
2. The request was a pure single-turn factual question or read-only status check with zero mutations.

### One-Step Deterministic Execution (`sogf post-eval`)

Run `post-eval` right before presenting the final delivery summary:

```sh
sogf post-eval \
  --ledger .sogf/ledger.jsonl \
  --work-order-id WO-001 \
  --tier sod-cell \
  --role "rust-engineer,sogf-checker" \
  --skill "sogf-dispatch,sogf-lean-ops" \
  --outcome approved_first_pass \
  --rework-rounds 0 \
  --tokens 14200 \
  --waste-actions 0 \
  --total-actions 10 \
  --user-input "<latest user request text>"
```

- If `--user-input` contains an opt-out phrase, `post-eval` returns `{"status": "SKIPPED_OPT_OUT"}` without writing to `.sogf/ledger.jsonl`; omit the evaluation block and deliver the result cleanly.
- Otherwise, `post-eval` appends the record(s) to `.sogf/ledger.jsonl`, computes rolling FPY, Waste Action Ratio, and PIP/SECI triggers, and returns a compact summary JSON. Append a 3–5 line **SOGF Post-Task Evaluation** section at the end of your reply (localized to the user's conversation language):
  - **Topology & Roles**: Tier (`monolith-jit` / `sod-cell` / `map-reduce-swarm`), RACI owner & invoked `core` / `sogf` roles.
  - **Delivery Quality**: Outcome (`first-pass approved` / `approved after N rework rounds` / `Andon blocked`) + key DoD verification result & FPY.
  - **Lean & Evolution**: Waste ratio / FinOps note; if `seci_recommended == true` (`rework_rounds > 0`, `andon_blocked`, or PIP alert), activate `sogf-seci-evolution` to propose 1 concrete P1/SOP countermeasure.

## 2. Comparative Advantage & Four-Tier Job Grading (`P1`–`P4`)

Per **David Ricardo's Law of Comparative Advantage**, even if a flagship `P4` model can perform every task, assigning mechanical work to `P4` wastes capital, latency, and attention bandwidth.

| Grade | Corporate Equivalent | Implementation Medium | Authorized Workload |
| :--- | :--- | :--- | :--- |
| **`P4`** | Principal Architect / Arbiter | High-reasoning frontier model | Ambiguous problem framing, Coasean dispatch, conflict arbitration, final sign-off |
| **`P3`** | Senior Domain Specialist | Balanced production model | Scoped implementation (`core` specialists / `sogf-maker`), substantive verification (`sogf-checker`) |
| **`P2`** | Associate Analyst / Scout | Fast lightweight model | High-volume read-only search, doc/log summarization, shard extraction (`sogf-scout`) |
| **`P1`** | Standardized Shop Tooling | Deterministic CLI / Script (`bin/sogf`) | Schema validation, scope checks, post-eval logging, scorecard aggregation (`0` LLM tokens) |

## 3. Zero-Based Context Budget & 4D Balanced Scorecard

Audit always-on context overhead and cumulative fleet performance deterministically (see [references/scorecard-metrics.md](./references/scorecard-metrics.md)):

```sh
sogf context-budget --root .
sogf scorecard --ledger .sogf/ledger.jsonl
```

- **Always-On Charter Cap**: Keep root `AGENTS.md` under **2,000 estimated tokens** (`~8 KB`).
- **Progressive Disclosure Ratio**: Keep `>= 70%` of skill specification weight deferred in `SKILL.md` bodies and `references/`.
- **PIP & Zombie Asset Governance**: Any role/skill dropping below **70% FPY** or exceeding **25% Waste Action Ratio** enters a **PIP (Performance Improvement Plan)** via `sogf-seci-evolution`; mounted assets with `0` activations across `>= 20` work orders are flagged for demotion to project-only assignment.
