---
name: sogf-srm-finops
description: >-
  Manage the Silicon Workforce using Human Resource Management (SRM: P1-P4 job
  grading, 4D Balanced Scorecard, PIP & zombie-asset pruning) and Managerial
  Accounting (AI FinOps context-budget accounting and activity-based token ROI).
  Activate when auditing context bloat, evaluating agent/skill performance,
  assigning model tiers, or closing out a multi-agent project milestone.
---

# SOGF Silicon Resource Management (SRM) & AI FinOps

This skill applies **Human Resource Management (Job Grading & Kaplan-Norton Balanced Scorecard)** and **Managerial Accounting (Activity-Based Costing & Zero-Based Context Budgeting)** to AI agent fleets.

## 1. Comparative Advantage & Four-Tier Job Grading (`P1`–`P4`)

Per **David Ricardo's Law of Comparative Advantage**, even if a flagship `P4` model can perform every task, assigning mechanical work to `P4` wastes capital, latency, and attention bandwidth.

| Grade | Corporate Equivalent | Implementation Medium | Authorized Workload |
| :--- | :--- | :--- | :--- |
| **`P4`** | Principal Architect / Arbiter | High-reasoning frontier model | Ambiguous problem framing, Coasean dispatch, conflict arbitration, final sign-off |
| **`P3`** | Senior Domain Specialist | Balanced production model | Scoped implementation (`sogf-maker`), substantive code/design verification (`sogf-checker`) |
| **`P2`** | Associate Analyst / Scout | Fast lightweight model | High-volume read-only search, doc/log summarization, shard extraction (`sogf-scout`) |
| **`P1`** | Standardized Shop Tooling | Deterministic CLI / Script (`bin/sogf`) | Schema validation, scope checks, token accounting, scorecard aggregation (`0` LLM tokens) |

## 2. Zero-Based Context Budget Accounting

Every always-on rule and mounted skill metadata description imposes a recurring tax on every turn. Audit context overhead deterministically:

```sh
./bin/sogf context-budget --root .
```

- **Always-On Charter Cap**: Keep always-on root `AGENTS.md` under **2,000 estimated tokens** (`~8 KB`) so core constitutional invariants stay sharp.
- **Progressive Disclosure Ratio**: Keep `SKILL.md` operational bodies concise (`<= 1,500` tokens each) and push bulky schemas/templates into `references/` so >= 50% of specification weight loads strictly on demand.
- **Zombie Asset Offboarding**: Any mounted skill or subagent with **0 activations across 30 days (or >= 20 consecutive work orders)** is flagged for demotion from global default mounting to on-demand project assignment.

## 3. Recording Audit Telemetry & Generating the 4D Balanced Scorecard

After closing a Work Order, record its execution telemetry in `.sogf/ledger.jsonl`:

```sh
./bin/sogf audit-log \
  --ledger .sogf/ledger.jsonl \
  --work-order-id WO-001 \
  --tier sod-cell \
  --role sogf-maker \
  --skill sogf-lean-ops \
  --outcome approved_first_pass \
  --rework-rounds 0 \
  --tokens 14200 \
  --waste-actions 1
```

Compute the **4D Silicon Balanced Scorecard** across accumulated runs (see [references/scorecard-metrics.md](./references/scorecard-metrics.md) for formulas and PIP thresholds):

```sh
./bin/sogf scorecard --ledger .sogf/ledger.jsonl
```

If any role or skill drops below **70% First-Pass Yield (FPY)** or exceeds **25% Waste Action Ratio**, place it on a **PIP (Performance Improvement Plan)** and trigger `sogf-seci-evolution` to refactor its SOP or extract a new `P1`防呆 script.
