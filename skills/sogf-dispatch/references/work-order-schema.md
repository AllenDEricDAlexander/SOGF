# SOGF Work Order Contract Specification

A **Work Order** is the formal Principal-to-Agent delegation contract between `sogf-orchestrator` (`Accountable`) and a downstream `sogf-scout` or `sogf-maker` (`Responsible`).

## JSON Schema (`work-order.json`)

```json
{
  "work_order_id": "WO-001",
  "title": "Short imperative deliverable title",
  "tier": "sod-cell",
  "raci": {
    "accountable": "sogf-orchestrator",
    "responsible": "sogf-maker-1",
    "consulted": ["sogf-scout-1"],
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

## Mandatory Contract Rules

1. **Disjoint Shards in Parallel Runs**: When two `sogf-maker` instances run concurrently in Tier 3, the intersection of their `scope.allowed_paths` must be empty (or they must run in isolated Git worktrees).
2. **Immutable Acceptance Suite**: Whenever an independent acceptance test exists, list it under `scope.forbidden_paths` for `sogf-maker` so the Maker cannot alter the yardstick measuring its own work.
