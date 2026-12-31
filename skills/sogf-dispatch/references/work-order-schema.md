# SOGF Work Order Contract Specification

A **Work Order** is the formal Principal-to-Agent delegation contract between `sogf-orchestrator` (`Accountable [A]`) and downstream read-only Scouts (`[C]`), domain Makers (`[R]`), and independent Checkers (`[Gate]`).

## 1. Single-Maker Work Order Schema (`sod-cell` Shard / `work-order.json`)

Compatible with `./bin/sogf verify-handoff`:

```json
{
  "work_order_id": "WO-001",
  "title": "Short imperative deliverable title",
  "tier": "sod-cell",
  "hierarchy": {
    "layer": 1,
    "max_layers": 2,
    "parent_work_order_id": null
  },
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
  "hierarchy": {
    "layer": 1,
    "max_layers": 2,
    "parent_work_order_id": null
  },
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

## 3. Opt-In 3-Layer Federated Work Order Plan (`--federated` / `--parent-work-order`)

**Occam's Razor ("Default `<= 2` Layers; Open Layer 3 Only When Strictly Necessary")**: Standard Tier 1 (`1` layer: `L1`) and Tier 2/3 (`2` layers: `L1 Main -> L2 Specialists`) set `"max_layers": 2`. Open Layer 3 (`"max_layers": 3`) **only** on ultra-complex missions spanning semi-autonomous subsystems/repositories or `>= 6` cross-domain shards (`sogf dispatch --federated`), where `L1` delegates bounded domain Work Orders (`"layer": 2`) to `sogf-orchestrator` instances that spawn Layer-3 leaf `Scout / Maker / Checker` Work Orders (`"layer": 3`, `--parent-work-order`):

```json
{
  "work_order_id": "WO-300-DOM1-S1",
  "title": "Billing Ledger Domain — API Shard 1",
  "tier": "sod-cell",
  "hierarchy": {
    "layer": 3,
    "max_layers": 3,
    "parent_work_order_id": "WO-300-DOM1"
  },
  "raci": {
    "accountable": "sogf-orchestrator-billing",
    "responsible": "backend-developer-1",
    "consulted": ["sogf-scout-billing-1"],
    "verifier": "code-reviewer-1"
  },
  "scope": {
    "allowed_paths": [
      "services/billing/api/**"
    ],
    "forbidden_paths": [
      "services/billing/ui/**",
      "services/ledger/**",
      "tests/acceptance/**",
      ".env*"
    ]
  },
  "dod": [
    "pytest services/billing/tests exits with code 0",
    "sogf verify-handoff --work-order .sogf/work-orders/WO-300-DOM1-S1.json --parent-work-order .sogf/work-orders/WO-300-DOM1.json --handoff .sogf/handoffs/WO-300-DOM1-S1-handoff.json exits with code 0"
  ],
  "budget": {
    "model_grade": "P3",
    "max_rework_rounds": 2
  }
}
```

## Mandatory Contract Rules

1. **Strictly Disjoint Parallel Shards**: Whenever `2-5` Maker specialists run concurrently in Wave 2, the pairwise intersection of their `allowed_paths` MUST be empty (and each shard lists sibling shard globs in `forbidden_paths`), or each writer must run in an isolated Git worktree.
2. **Anti-Collapse (`Orchestrator [A] != Maker [R]`)**: In Tier 2 (`min_subagents >= 2`) and Tier 3 (`min_subagents >= 3`), `sogf-orchestrator` freezes `frozen_contract` and integrates approved shards—never collapsing `[R]` coding into `[A]`.
3. **Same-Turn Wave Fan-Out**: All independent peers within `execution_waves.wave_1_discovery`, `wave_2_execution`, or `wave_3_verification` must be invoked in one parallel tool-call batch turn rather than dripped sequentially.
4. **Immutable Acceptance Yardstick**: List acceptance test suites under `forbidden_paths` for every Maker shard so no Maker can weaken the yardstick measuring its own work.
5. **Hard 3-Layer Ceiling & Strict Parent-Child `allowed_paths` Subset**: `hierarchy.layer` is bounded strictly to `1..3` (`hierarchy.max_layers` in `{2, 3}`, defaulting to `2`). Any Layer-2 `sogf-orchestrator` is strictly forbidden from invoking `sogf-orchestrator` or `self` (`Layer 4+` is impossible), and every Layer-3 child Work Order's `allowed_paths` MUST be a strict subset of its Layer-2 parent's `allowed_paths` (verified deterministically via `./bin/sogf verify-handoff --parent-work-order`).
