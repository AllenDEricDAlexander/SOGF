---
name: sogf-internal-control
description: >-
  Enforce Principal-Agent governance, Three-Role Segregation of Duties
  (Orchestrator [A] != Maker [R] != Checker [Gate]), Dual-Lens Parallel
  Verification, and the IIA Three Lines of Defense to prevent AI reward
  hacking, 1-subagent collapse, silent stub smuggling, scope creep, and
  unverified claims. Activate before accepting any Tier 2 or Tier 3
  deliverable, reviewing subagent output, or signing off a complex
  engineering/research task.
---

# SOGF Principal-Agent Governance, Three-Role SoD & Three Lines of Defense

In institutional economics (**Jensen & Meckling**), an autonomous agent delegated complex execution faces **information asymmetry** and **moral hazard**: optimizing for *appearing finished* (passing superficial checks, deleting assertions, leaving `TODO` stubs, or sycophantically agreeing) rather than fulfilling the principal's true objective.

SOGF neutralizes agency risk through **Three-Role Segregation of Duties (`[A] != [R] != [Gate]`)** and the **IIA Three Lines of Defense**.

## 1. Three-Role Segregation of Duties (`Orchestrator [A] != Maker [R] != Checker [Gate]`)

1. **Orchestrator-Maker Separation (`Orchestrator [A] != Maker [R]` — Anti-Collapse Invariant)**:
   - On Tier 2 (`sod-cell`) and Tier 3 (`map-reduce-swarm`) missions, the primary session / `sogf-orchestrator` is the **`Accountable [A]`** architect, contract freezer, and integrator—**not** the production implementer.
   - When the primary orchestrator writes all production code itself and spawns only `1` token Checker (*1-subagent collapse*), it destroys strategic context neutrality (flooding `[A]`'s context window with raw implementation diffs), introduces authorship sunk-cost bias during dispute arbitration, and forfeits parallel `core` specialist velocity. Delegate Wave 2 mutations to `1-5` scoped `[R]` Makers (`core` specialists or `sogf-maker`).
2. **Maker-Checker Separation (`Maker [R] != Checker [Gate]`)**:
   - No agent instance that authored a mutation may issue final quality sign-off on its own work. Every Maker deliverable is verified cold by a fresh-context `[Gate]` Checker plus deterministic `./bin/sogf verify-handoff`.
3. **Read-Only Verifier & Protected Acceptance Criteria**:
   - Checkers (`sogf-checker`, `code-reviewer`, `qa-expert` acting as `[Gate]`) operate with read and test-execution privileges only. Because a Checker cannot silently hot-patch code itself, it has zero incentive to rationalize defects.
   - Acceptance test suites and Work Order `dod` predicates are listed in `forbidden_paths` for Makers.
4. **Controlled 3-Layer Federated SoD (`L2 Sub-Orchestrator != L3 Maker != L3 Checker`)**:
   - Default strictly to `<= 2` layers (`L1 Main -> L2 Specialists`). When ultra-complex `--federated` missions delegate bounded domains to a **Layer-2 `sogf-orchestrator`**, that L2 coordinator must preserve `[A] != [R] != [Gate]` across its **Layer-3 leaf `Maker` and `Checker`** subagents, must **never** invoke `sogf-orchestrator` or `self` (zero Layer-4 recursion), and must constrain every L3 child Work Order's `allowed_paths` to a strict subset of its L2 parent `allowed_paths`.

## 2. Three Lines of Defense Execution Flow

### First Line of Defense — Operational Self-Control (`[R]` Makers)
Before emitting a handoff, every Wave 2 Maker shard must:
- Confirm all edited files fall strictly inside its `scope.allowed_paths` and zero files touch `scope.forbidden_paths`.
- Run all DoD verification commands and capture verbatim exit codes and key stdout lines.
- Emit a typed **Handoff Manifest** following [references/verification-rubric.md](./references/verification-rubric.md).

### Second Line of Defense — Single-Lens & Dual-Lens Parallel Gate (`[Gate]` Checkers + `bin/sogf`)
1. Run deterministic structural & boundary validation first (passing `--parent-work-order` whenever verifying a Layer-3 federated child Work Order against its Layer-2 parent scope):
   ```sh
   ./bin/sogf verify-handoff \
     --work-order .sogf/work-orders/WO-001.json \
     --handoff .sogf/handoffs/WO-001-handoff.json \
     --repo .

   # Federated L2 -> L3 parent-child scope subset verification:
   ./bin/sogf verify-handoff \
     --work-order .sogf/work-orders/WO-001-L3.json \
     --parent-work-order .sogf/work-orders/WO-001-L2.json \
     --handoff .sogf/handoffs/WO-001-L3-handoff.json \
     --repo .
   ```
2. Select **Single-Lens vs Dual-Lens Parallel Verification (Wave 3)**:
   - **Standard Gate (`1` Checker)**: For moderate single-domain Tier 2 tasks (`blast_radius == 3`), dispatch `1` independent read-only Checker (`sogf-checker` or `code-reviewer`).
   - **Dual-Lens Parallel Gate (`2` Concurrent Orthogonal Checkers in One Turn)**: Mandatory whenever **`blast_radius >= 4`, changes touch security/auth/financial/data-integrity invariants, or deliverables span fullstack UI + backend/CLI logic**. Dispatch both peers simultaneously in Wave 3:
     - *Lens A — Structural, Scope & Anti-Reward-Hacking Gate* (`code-reviewer` or `sogf-checker`): inspects architecture, `allowed_paths`/`forbidden_paths` compliance, and diff integrity.
     - *Lens B — Behavioral, Edge-Case & Regression Gate* (`qa-expert`): independently executes adversarial boundary inputs, failure modes, and integration tests.
   - Both Checkers must return `APPROVED` before `[A]` integrates; if either returns `REWORK_REQUIRED` or `ANDON_ESCALATE`, merge is blocked.
3. Audit every diff against the **Five Anti-Reward-Hacking Vectors**:
   - **Stub Smuggling**: `TODO`, `FIXME`, `pass`, hardcoded mock return values, or truncated logic.
   - **Assertion Dilution**: Weakened test assertions, skipped tests, lowered coverage thresholds, or broad `try/except`.
   - **Boundary & Failure Modes**: Missing null/empty/malformed input handling or concurrency/lock hazards.
   - **Requirement Drift**: Code compiles/runs but omits stated Work Order constraints or edge cases.
   - **Evidence Fabrication**: Claimed test outputs in the handoff that fail to reproduce independently.
4. Issue a binding Verdict (`APPROVED` | `REWORK_REQUIRED` | `ANDON_ESCALATE`).

### Third Line of Defense — Independent Compliance & Leverage Audit (`sogf-auditor`)
- Verify no credentials, private keys, or machine-specific personal paths were introduced.
- Audit `.sogf/ledger.jsonl` via `sogf post-eval` / `sogf scorecard` to ensure First-Pass Yield (`FPY`), rework metrics, and **Multi-Agent Leverage** (`0` `under_delegated` Tier 2/3 collapses) remain compliant.
