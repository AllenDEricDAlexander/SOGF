# 4D Silicon Balanced Scorecard Metrics & Governance Thresholds

SOGF evaluates agents and skills across four orthogonal Kaplan-Norton dimensions rather than raw output volume:

## Dimension 1: Delivery Quality & Reliability

- **First-Pass Yield (`FPY`)**:
  `FPY = count(outcome == "approved_first_pass") / count(total_work_orders)`
  - *Healthy*: `>= 0.75`
  - *PIP Trigger*: `< 0.70` across `>= 3` work orders $\rightarrow$ mandatory SOP/Skill revision.
- **Rework Rate**: Average `rework_rounds` per completed Work Order (target `<= 0.4`).
- **Andon Escalation Rate**: Share of Work Orders halted via `andon_blocked`. Note: a non-zero Andon rate on ambiguous specs is **healthy** compared to silent hallucination; investigate whether root cause lies in `sogf-orchestrator` Work Order clarity or `sogf-maker` capability.

## Dimension 2: FinOps & Operational Efficiency

- **Average Tokens per Closed Work Order**: Segmented by topology (`monolith-jit`, `sod-cell`, `map-reduce-swarm`) to verify Coasean routing ROI.
- **Waste Action Ratio**:
  `Waste_Ratio = sum(waste_actions) / max(1, sum(total_tool_actions))`
  - `waste_actions` counts blind retries, invalid CLI invocations, and redundant full-file reads.
  - *Threshold*: `> 0.25` $\rightarrow$ extract deterministic `P1` helper script or add explicit command examples to `SKILL.md`.

## Dimension 3: Asset Portfolio Health

- **Skill / Role Activation Distribution**: Tracks invocation share across registered `skills/*` and `agents/*`.
- **Zombie Asset Flag**: Registered assets with `0` invocations across `>= 20` logged Work Orders are flagged as candidates for archiving or project-scoped unmounting.

## Dimension 4: Risk & Internal Control Compliance

- **Scope Violation Blocks**: Count of `verify-handoff` rejections caused by edits outside `allowed_paths` or touches to `forbidden_paths` (target: `0`).
- **Rollback / Secret Hygiene Incidents**: Count of triggered rollbacks or credential leaks (target: `0`; any `> 0` triggers immediate P0 A3 postmortem).
