# 4D Silicon Balanced Scorecard Metrics & Governance Thresholds

SOGF evaluates agents, orchestration leverage, and institutional skills across four orthogonal Kaplan-Norton dimensions rather than raw output volume:

## Dimension 1: Delivery Quality & Reliability

- **First-Pass Yield (`FPY`)**:
  `FPY = count(outcome == "approved_first_pass") / count(total_work_orders)`
  - *Healthy*: `>= 0.75`
  - *PIP Trigger*: `< 0.70` across `>= 3` work orders -> mandatory SOP/Skill revision.
- **Rework Rate**: Average `rework_rounds` per completed Work Order (target `<= 0.4`).
- **Andon Escalation Rate**: Share of Work Orders halted via `andon_blocked`. Note: a non-zero Andon rate on ambiguous specs is **healthy** compared to silent hallucination; investigate whether root cause lies in `sogf-orchestrator` Work Order clarity or `sogf-maker` capability.

## Dimension 2: FinOps, Wave Velocity & Multi-Agent Leverage

- **Average Tokens per Closed Work Order**: Segmented by topology (`monolith-jit`, `sod-cell`, `map-reduce-swarm`) to verify Coasean routing ROI.
- **Waste Action Ratio**:
  `Waste_Ratio = sum(waste_actions) / max(1, sum(total_tool_actions))`
  - `waste_actions` counts blind retries, invalid CLI invocations, serial main-session reads when Scouts were warranted, and redundant full-file reads.
  - *Threshold*: `> 0.25` -> extract deterministic `P1` helper script or tighten command examples in `SKILL.md`.
- **Multi-Agent Leverage (`multi_agent_leverage`) & Under-Delegation Flag (`under_delegated`)**:
  - Tracked in `scorecard` under `multi_agent_leverage` (`multi_agent_work_orders`, `avg_delegated_roles_tier2_plus`, `under_delegated_work_orders`) and checked live by `sogf post-eval` against topology floors:
    - **Tier 1 (`monolith-jit`)**: `0` subagents required.
    - **Tier 2 (`sod-cell`)**: **`>= 2` delegated subagent roles** required across waves (e.g., `[R] Maker` + `[Gate] Checker`, plus optional Wave 1 Scouts or parallel Wave 2 Maker pair).
    - **Tier 3 (`map-reduce-swarm`)**: **`>= 3` delegated subagent roles** required across waves (`3-9` subagents across Wave 1 Scouts, Wave 2 Makers, and Wave 3 Checkers).
  - **`under_delegated` Alert**: Flagged automatically by `sogf post-eval` and counted in `under_delegated_work_orders` whenever a Tier 2 task delegates `< 2` subagent roles or a Tier 3 task delegates `< 3` subagent roles (capturing *1-subagent collapse*, where `[A]` self-implements `[R]` and calls only 1 token Checker).
  - *Threshold*: `under_delegated_work_orders == 0` on Tier 2/3 Work Orders; any `> 0` triggers a `sogf-seci-evolution` orchestration countermeasure.

## Dimension 3: Asset Portfolio Health

- **Skill / Role Activation Distribution**: Tracks invocation share across registered `skills/*`, `agents/*`, and `core` domain specialists.
- **Zombie Asset Flag**: Registered assets with `0` invocations across `>= 20` logged Work Orders are flagged as candidates for archiving or project-scoped unmounting.

## Dimension 4: Risk & Internal Control Compliance

- **Scope Violation Blocks**: Count of `verify-handoff` rejections caused by edits outside `allowed_paths` or touches to `forbidden_paths` (target: `0`).
- **Three-Role SoD & Secret Hygiene Incidents**: Count of `[A] == [R]` collapses, `[R] == [Gate]` self-approvals, triggered rollbacks, or credential leaks (target: `0`; any secret leak or rollback triggers immediate P0 A3 postmortem).
