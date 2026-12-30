# SOGF Andon Cord (Line-Stop Escalation) Specification

When a `sogf-maker`, `sogf-scout`, or `sogf-checker` pulls the Andon Cord, it must stop speculative mutations immediately and emit an **`ANDON_ALERT`** payload.

## Structured Andon Payload (`andon-alert.json` or Markdown Block)

```json
{
  "status": "ANDON_BLOCKED",
  "work_order_id": "WO-001",
  "raised_by": "sogf-maker-1",
  "trigger_category": "SPEC_CONTRADICTION | PERMISSION_BOUNDARY | TWO_STRIKE_REPAIR_CAP | ENVIRONMENT_FAILURE",
  "symptom": "Exact failing command, assertion, or contradiction observed.",
  "evidence": [
    "src/core/parser.py#L42-L58",
    "Exit code 1 from `python3 -m unittest tests/test_parser.py`"
  ],
  "attempted_mitigations": [
    "Attempt 1: Adjusted date normalization; failed due to conflicting UTC contract in spec.",
    "Attempt 2: Checked legacy callers; altering signature breaks forbidden_paths."
  ],
  "decision_needed": "Clarify whether legacy naive timestamps should be rejected with ValueError or coerced to UTC.",
  "options": [
    "(Recommended) Coerce naive timestamps to UTC at ingress boundary without changing public signature.",
    "Expand Work Order allowed_paths to update legacy callers to timezone-aware datetime."
  ]
}
```

## Forbidden Anti-Patterns During Line Stop

- **Silent Smuggling**: Catching and swallowing exceptions (`except Exception: pass`) to turn red tests green.
- **Yardstick Tampering**: Editing or `@skip`-annotating tests listed in `forbidden_paths`.
- **Infinite Retry Thrashing**: Running a 3rd, 4th, or 5th blind edit without new diagnostic evidence.
