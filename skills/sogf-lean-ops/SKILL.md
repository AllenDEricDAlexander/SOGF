---
name: sogf-lean-ops
description: >-
  Enforce Toyota Production System (TPS) and Scientific Management operations
  for AI agents: Just-In-Time (JIT) context loading, Kanban WIP and write-scope
  locking, Poka-Yoke two-step preview-confirm error-proofing, and Andon Cord
  fail-fast escalation. Activate during multi-step implementation, parallel
  shard execution, destructive or external-facing operations, or repeated error
  recovery loops.
---

# SOGF Lean Production, Poka-Yoke & Andon Operations

This skill translates **Taylor's Scientific Management** and the **Toyota Production System (TPS)** into runtime operating discipline that eliminates token waste (*Muda*), context overload (*Muri*), and uneven parallel collisions (*Mura*).

## 1. Just-In-Time (JIT) Context Protocol

Excess unread documentation inside the active context window is **inventory waste** that degrades attention accuracy (*Lost-in-the-Middle*).

- **Pull, Never Push**: Start with lightweight indices (`--help`, directory listings, skill descriptions, file headers). Load full reference manuals or source files **only at the step that transforms them**.
- **Offload Raw Bulk to `sogf-scout`**: When an investigation requires scanning >10 files or verbose logs, delegate to a read-only `sogf-scout` and consume only its structured Evidence Brief (<80 lines with `file:line` pointers).
- **Script Repeatable Mechanics (`P1` Tooling)**: If an operation is deterministic and invoked more than twice (validation, schema diffing, path checking), invoke `./bin/sogf` or a local script rather than re-deriving logic in LLM prose.

## 2. Kanban WIP Limits & Disjoint Write Ownership

Unbounded parallel writers cause merge thrashing and silent overwrites.

1. **WIP Cap**: Never run more than **5 active subagents** concurrently under one coordinator.
2. **File Ownership Partitioning**: Before launching parallel `sogf-maker` shards, verify that their `allowed_paths` are strictly disjoint—or isolate each writer in an explicit `branch` / Git worktree workspace.
3. **Shared Interface Freeze**: Freeze shared data types/contracts in an upstream step **before** fanning out parallel implementation shards.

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
