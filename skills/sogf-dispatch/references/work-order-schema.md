# SOGF Work Order Contract Specification

A **Work Order** is the formal Principal-to-Agent delegation contract between `sogf-orchestrator` (`Accountable [A]`) and downstream read-only Scouts (`[C]`), domain Makers (`[R]`), and independent Checkers (`[Gate]`).

## 1. Single-Maker Work Order Schema (`sod-cell` Shard / `work-order.json`)

Compatible with `./bin/sogf verify-handoff`:

```json
{
  "work_order_id": "WO-001",
  "title": "Short imperative deliverable title",
  "tier": "sod-cell",
  "raci": {
    "accountable": "sogf-orchestrator",
    "responsible": "backend-developer-1",
    "consulted": ["sogf-scout-1", "sogf-scout-2"],
    "verifier": "sogf-checker-1"
  },
  "objective": "Concrete business/technical outcome required.",
  "non_goals": [
    "Explicit items out of scope to prevent scope creep."
  ],
  "scope": {
    "allowed_paths": [
      "src/billing/**",
      "tests/billing/**"
    ],
    "forbidden_paths": [
      "tests/acceptance/**",
      "frontend/**",
      ".github/workflows/**",
      ".env*"
    ]
  },
  "io_contract": {
    "inputs": [
      "docs/spec.md#L10-L55"
    ],
    "expected_outputs": [
      "src/billing/invoice.py",
      ".sogf/handoffs/WO-001-handoff.json"
    ]
  },
  "dod": [
    "python3 -m unittest discover -s tests passes with exit code 0",
    "Zero files modified outside allowed_paths",
    "No TODO/FIXME/NotImplementedError placeholders in delivered code"
  ],
  "budget": {
    "model_grade": "P3",
    "max_rework_rounds": 2
  },
  "andon_triggers": [
    "Upstream interface contract contradicts docs/spec.md",
    "Required external dependency or credential is unavailable",
    "Same verification test fails twice consecutively after repair"
  ]
}
```

## 2. Multi-Shard Wave Work Order Plan (`map-reduce-swarm` / Cross-Domain Matrix)

When `parallelism >= 2` (parallel `sod-cell` pair) or `parallelism >= 3` (Tier 3 `map-reduce-swarm`), freeze the shared interface contract in `[A]` and partition Wave 2 into disjoint `responsible_shards` dispatched **in a single parallel turn**:

```json
{
  "work_order_id": "WO-002",
  "title": "Fullstack Invoice Export & Audit Documentation",
  "tier": "map-reduce-swarm",
  "min_subagents": 5,
  "execution_waves": {
    "wave_1_discovery": "Dispatch sogf-scout-backend + sogf-scout-ui concurrently in 1 turn",
    "wave_2_execution": "Dispatch WO-002-S1-API + WO-002-S2-UI + WO-002-S3-DOCS concurrently in 1 turn (WIP = 3 <= 5)",
    "wave_3_verification": "Dispatch code-reviewer + qa-expert concurrently in 1 turn (Dual-Lens Gate)"
  },
  "raci": {
    "accountable": "sogf-orchestrator",
    "consulted": ["sogf-scout-backend", "sogf-scout-ui"],
    "responsible_shards": [
      {
        "shard_id": "WO-002-S1-API",
        "role": "backend-developer",
        "allowed_paths": ["src/api/export/**", "tests/api/export/**"],
        "forbidden_paths": ["web/**", "docs/**", "tests/acceptance/**"],
        "expected_outputs": ["src/api/export/csv_stream.py", ".sogf/handoffs/WO-002-S1-handoff.json"]
      },
      {
        "shard_id": "WO-002-S2-UI",
        "role": "react-specialist",
        "allowed_paths": ["web/src/features/export/**"],
        "forbidden_paths": ["src/api/**", "docs/**", "tests/acceptance/**"],
        "expected_outputs": ["web/src/features/export/ExportModal.tsx", ".sogf/handoffs/WO-002-S2-handoff.json"]
      },
      {
        "shard_id": "WO-002-S3-DOCS",
        "role": "documentation-engineer",
        "allowed_paths": ["docs/billing-export.md"],
        "forbidden_paths": ["src/**", "web/**", "tests/**"],
        "expected_outputs": ["docs/billing-export.md", ".sogf/handoffs/WO-002-S3-handoff.json"]
      }
    ],
    "verifiers": ["code-reviewer", "qa-expert"]
  },
  "frozen_contract": {
    "endpoint": "GET /api/v1/invoices/export?format=csv",
    "status_codes": [200, 400, 403]
  },
  "dod": [
    "pytest tests/api/export && npm --prefix web test -- --watchAll=false exit with code 0",
    "Pairwise intersection of shard allowed_paths is empty (0 overlapping files)",
    "Dual-lens Wave 3 Checkers both return APPROVED"
  ],
  "budget": {
    "per_wave_wip_cap": 5,
    "max_rework_rounds": 2
  }
}
```

## Mandatory Contract Rules

1. **Strictly Disjoint Parallel Shards**: Whenever `2-5` Maker specialists run concurrently in Wave 2, the pairwise intersection of their `allowed_paths` MUST be empty (and each shard lists sibling shard globs in `forbidden_paths`), or each writer must run in an isolated Git worktree.
2. **Anti-Collapse (`Orchestrator [A] != Maker [R]`)**: In Tier 2 (`min_subagents >= 2`) and Tier 3 (`min_subagents >= 3`), `sogf-orchestrator` freezes `frozen_contract` and integrates approved shards—never collapsing `[R]` coding into `[A]`.
3. **Same-Turn Wave Fan-Out**: All independent peers within `execution_waves.wave_1_discovery`, `wave_2_execution`, or `wave_3_verification` must be invoked in one parallel tool-call batch turn rather than dripped sequentially.
4. **Immutable Acceptance Yardstick**: List acceptance test suites under `forbidden_paths` for every Maker shard so no Maker can weaken the yardstick measuring its own work.
