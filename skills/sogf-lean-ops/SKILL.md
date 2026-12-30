---
name: sogf-lean-ops
description: >-
  Enforce Toyota Production System (TPS) and Scientific Management operations
  for AI agents: Just-In-Time (JIT) context loading with parallel scouting (>=
  4 files), Wave-Based Kanban (Per-Wave WIP <= 5), Same-Turn Parallel
  Invocation, disjoint write-scope locking, Poka-Yoke two-step preview-confirm
  gates, and Andon Cord fail-fast escalation. Activate during multi-step
  implementation, multi-wave parallel execution, destructive operations, or
  repeated error recovery loops.
---

# SOGF Lean Production, Wave Kanban, Poka-Yoke & Andon Operations

This skill translates **Taylor's Scientific Management** and the **Toyota Production System (TPS)** into runtime operating discipline that eliminates token waste (*Muda*), context overload (*Muri*), and serial or colliding multi-agent execution (*Mura*).

## 1. Just-In-Time (JIT) Context & Parallel Scout Offload

Excess unread documentation or raw grep dumps inside the orchestrator's active context window is **inventory waste** that degrades reasoning accuracy (*Lost-in-the-Middle*).

- **Pull, Never Push**: Start with lightweight indices (`--help`, directory listings, skill descriptions, file headers). Load full reference manuals or source files **only at the step that transforms them**.
- **Offload Multi-File Discovery (`>= 4` Files) to Parallel `sogf-scout` Instances**: Whenever exploration spans **`>= 4` files, `>= 2` subsystems, verbose logs, or multiple competing debugging hypotheses**, do NOT read files serially in the main session. Launch **`2-3` targeted read-only `sogf-scout` (or `[C]` analyst) instances in parallel in one turn** and consume only their compact Evidence Briefs (`<= 80` lines with exact `file:line` pointers).
- **Script Repeatable Mechanics (`P1` Tooling)**: If an operation is deterministic and invoked more than twice (validation, schema diffing, path checking), invoke `./bin/sogf` or a local script rather than re-deriving logic in LLM prose.

## 2. Wave-Based Kanban (`Per-Wave WIP <= 5`), Same-Turn Batching & Disjoint Scopes

Unbounded parallel writers cause merge thrashing, while timid one-by-one delegation causes severe latency waste.

1. **Wave-Based Kanban (`Per-Wave WIP <= 5` vs Unlimited Sequential Waves)**:
   - `WIP <= 5` caps **concurrent active subagents within a single wave**, NOT the cumulative subagents across a mission.
   - Structure multi-agent missions into clean sequential waves—**Wave 1 Discovery** (`2-3` Scouts) -> **Wave 2 Implementation** (`1-5` Makers; split `6+` shards into Wave 2a + Wave 2b) -> **Wave 3 Verification** (`1-2` Checkers)—routinely deploying `3-9+` specialized subagents without exceeding per-wave span of control.
2. **Same-Turn Parallel Invocation Rule (Anti-Drip Law)**:
   - **Never drip independent subagents one-by-one across sequential turns** (*Serial Subagent Dripping*).
   - Dispatch all independent peers of the active wave **in a single parallel tool-call batch turn** to cut wall-clock latency by `2-4x` and prevent mid-wave contract drift.
3. **Shared Interface Freeze & Disjoint Write Ownership**:
   - Freeze shared types, schemas, CLI flags, and API contracts in `[A]` **before** fanning out Wave 2 Makers.
   - Verify that concurrent Makers own strictly non-overlapping `allowed_paths` (and list sibling globs in `forbidden_paths`), or isolate each writer in a separate Git worktree.

## 3. Poka-Yoke (Error-Proofing) Two-Step Gates

Never rely on prompt reminders ("please be careful") when an architectural interlock can make defects impossible.

- **Two-Step `Preview -> Confirm` Rule**: For high-blast-radius operations (symlink installation, file deletion, database migration, external publishing, git history rewrite):
  1. Run the dry-run / preview plan first (e.g., `./bin/sogf install --target <dir>` runs in preview mode by default).
  2. Inspect conflicts, affected paths, and rollback coverage.
  3. Execute mutation only with explicit confirmation (`--confirm`) and record rollback metadata.
- **Automated Handoff Gate**: Validate Maker deliverables structurally before handing them to human review:
  ```sh
  ./bin/sogf verify-handoff \
    --work-order .sogf/work-orders/WO-001.json \
    --handoff .sogf/handoffs/WO-001-handoff.json
  ```

## 4. Jidoka & Andon Cord (Fail-Fast Line Stop)

In Toyota plants, any operator who spots an anomaly pulls the **Andon Cord** to halt the line rather than passing a defective part downstream.

Pull the Andon Cord immediately (`status: "ANDON_BLOCKED"`) following [references/andon-protocol.md](./references/andon-protocol.md) whenever:
1. **Prerequisite Contradiction**: Input specs or upstream interfaces contradict each other in a way that requires architectural or user arbitration.
2. **Boundary Block**: Completing the task requires touching `forbidden_paths`, bypassing sandbox/auth controls, or accessing missing credentials.
3. **Two-Strike Repair Cap**: The exact same verification error persists after **2 consecutive root-cause repair attempts** (`rework_round > max_rework_rounds`). Stop guessing, preserve diagnostic evidence, and escalate to `sogf-orchestrator`.
