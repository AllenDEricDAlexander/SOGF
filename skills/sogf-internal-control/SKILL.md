---
name: sogf-internal-control
description: >-
  Enforce Principal-Agent governance, Segregation of Duties (SoD: Maker !=
  Checker), and the IIA Three Lines of Defense to prevent AI reward hacking,
  silent stub smuggling, scope creep, and unverified claims. Activate before
  accepting any Tier 2 or Tier 3 deliverable, reviewing subagent output, or
  signing off a complex engineering/research task.
---

# SOGF Principal-Agent Governance & Three Lines of Defense

In institutional economics (**Jensen & Meckling**), an autonomous agent delegated complex execution faces **information asymmetry** and **moral hazard**: optimizing for *appearing finished* (passing superficial checks, deleting assertions, leaving `TODO` stubs, or sycophantically agreeing) rather than fulfilling the principal's true objective.

SOGF neutralizes agency risk through **Segregation of Duties (SoD)** and the **IIA Three Lines of Defense**.

## 1. Segregation of Duties (SoD) Rules

1. **Identity & Context Separation**: The agent instance that authored a mutation (`sogf-maker`) **cannot** issue the final quality sign-off on its own work. Verification belongs to a fresh-context `sogf-checker` (plus deterministic `./bin/sogf verify-handoff`).
2. **Read-Only Verifier Constraint**: `sogf-checker` holds read and test-execution privileges only. Because the Checker cannot "quickly edit the code itself," it has zero incentive to rationalize defects or silently patch symptoms without recording rework.
3. **Protected Acceptance Criteria**: Acceptance test suites and Work Order DoD predicates are read-only to `sogf-maker`.

## 2. Three Lines of Defense Execution Flow

### First Line of Defense — Operational Self-Control (`sogf-maker`)
Before emitting a handoff, the Maker must:
- Confirm all edited files fall strictly inside `scope.allowed_paths` and zero files touch `scope.forbidden_paths`.
- Run all DoD verification commands and capture verbatim exit codes and key stdout lines.
- Emit a typed **Handoff Manifest** following [references/verification-rubric.md](./references/verification-rubric.md).

### Second Line of Defense — Independent Quality & Anti-Reward-Hacking Gate (`sogf-checker` + `bin/sogf`)
1. Run deterministic structural & boundary validation first:
   ```sh
   ./bin/sogf verify-handoff \
     --work-order .sogf/work-orders/WO-001.json \
     --handoff .sogf/handoffs/WO-001-handoff.json \
     --repo .
   ```
2. Perform cold substantive inspection checking the **Five Anti-Reward-Hacking Vectors**:
   - **Stub Smuggling**: `TODO`, `FIXME`, `pass`, hardcoded mock return values, or truncated implementations masquerading as complete logic.
   - **Assertion Dilution**: Weakened test assertions, skipped tests, lowered coverage thresholds, or overly permissive `try/except`.
   - **Boundary & Failure Modes**: Missing null/empty/malformed input handling or race/lock hazards.
   - **Requirement Drift**: Output technically compiles/runs but diverges from the Work Order's business objective or omits stated edge cases.
   - **Evidence Fabrication**: Claimed test outputs in the handoff that do not reproduce when `sogf-checker` runs the command independently.
3. Issue a binding Verdict (`APPROVED` | `REWORK_REQUIRED` | `ANDON_ESCALATE`).

### Third Line of Defense — Independent Compliance Audit (`sogf-auditor`)
- Verify no credentials, private keys, or machine-specific personal paths were introduced.
- Append an immutable execution record to `.sogf/ledger.jsonl` via `./bin/sogf audit-log` so First-Pass Yield (FPY) and rework metrics remain auditable.
