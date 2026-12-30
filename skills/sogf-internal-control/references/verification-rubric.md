# Maker Handoff & Checker Verdict Schemas

## 1. Maker Handoff Manifest (`handoff.json`)

```json
{
  "work_order_id": "WO-001",
  "maker_id": "sogf-maker-1",
  "rework_round": 0,
  "status": "READY_FOR_CHECK",
  "changed_files": [
    "src/billing/invoice.py",
    "tests/billing/test_invoice.py"
  ],
  "verification_runs": [
    {
      "command": "python3 -m unittest discover -s tests",
      "exit_code": 0,
      "summary": "Ran 12 tests in 0.04s — OK"
    }
  ],
  "dod_checklist": [
    {
      "criterion": "python3 -m unittest discover -s tests passes with exit code 0",
      "met": true,
      "evidence": "verification_runs[0]"
    }
  ],
  "residual_risks": [
    "Currency rounding tested for 2-decimal ISO currencies; 0-decimal JPY covered in test_jpy_rounding."
  ]
}
```

## 2. Checker Verdict (`verdict.json` or Structured Report)

```json
{
  "work_order_id": "WO-001",
  "checker_id": "sogf-checker-1",
  "maker_id": "sogf-maker-1",
  "rework_round": 0,
  "verdict": "APPROVED | REWORK_REQUIRED | ANDON_ESCALATE",
  "independent_checks": [
    {
      "command": "./bin/sogf verify-handoff --work-order .sogf/work-orders/WO-001.json --handoff .sogf/handoffs/WO-001-handoff.json",
      "exit_code": 0
    },
    {
      "command": "python3 -m unittest discover -s tests",
      "exit_code": 0
    }
  ],
  "anti_reward_hacking_audit": {
    "no_stub_smuggling": true,
    "no_assertion_dilution": true,
    "scope_respected": true,
    "reproducible_evidence": true
  },
  "blocking_defects": [],
  "required_fixes": []
}
```

## Rework Loop Policy

- **`APPROVED`**: `sogf-orchestrator` may integrate and close the Work Order.
- **`REWORK_REQUIRED`**: If `rework_round < max_rework_rounds` (default `2`), return `blocking_defects` and `required_fixes` (with exact `file:line` citations) to `sogf-maker` and increment `rework_round`.
- **`ANDON_ESCALATE`**: Mandatory if `rework_round >= max_rework_rounds`, if a security/scope violation occurred, or if the Work Order specification itself is flawed.
