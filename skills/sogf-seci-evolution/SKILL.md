---
name: sogf-seci-evolution
description: >-
  Convert tacit execution trajectories, rework defects, and human corrections
  into explicit institutional assets using Nonaka & Takeuchi's SECI Knowledge
  Spiral, Chris Argyris's Double-Loop Learning, and Toyota A3 root-cause
  postmortems. Activate after an Andon escalation, a multi-round rework cycle,
  a PIP alert from the scorecard, or when asked to distill session learnings
  into reusable skills or scripts.
---

# SOGF SECI Knowledge Spiral & Double-Loop Organizational Evolution

Fixing a bug inside the current conversation is **Single-Loop Learning**—when the session ends, the ephemeral instance dies and the organization forgets. **Double-Loop Learning (Chris Argyris)** asks: *"Which missing SOP, ambiguous boundary, or absent P1 check allowed this defect to occur?"* and upgrades the persistent repository so future instances inherit the immunity automatically.

## The Four-Stage Silicon SECI Flywheel

1. **Socialization (Tacit $\rightarrow$ Tacit)**: Capture the raw failure trajectory, Checker rejection diff, Andon alert, or repeated human correction from `.sogf/ledger.jsonl` and session artifacts.
2. **Externalization (Tacit $\rightarrow$ Explicit)**: Draft a concise **Toyota A3 Root-Cause Retrospective** following [references/a3-retrospective-template.md](./references/a3-retrospective-template.md), running a **5-Whys** analysis down to an institutional gap (never stop at "the model hallucinated").
3. **Combination (Explicit $\rightarrow$ Explicit)**: Translate the root-cause countermeasure into the **lowest-token, highest-determinism** institutional layer:
   - *First choice (`P1` Poka-Yoke)*: Add a deterministic validator or CLI check if the rule is mechanically verifiable.
   - *Second choice (Skill / Reference Patch)*: Add a crisp decision rule, exact command snippet, or negative anti-pattern example to the relevant `skills/<name>/SKILL.md` or `references/*.md`.
   - *Last choice (`AGENTS.md` Charter)*: Modify `AGENTS.md` **only** for universal cross-domain invariants, verifying `./bin/sogf context-budget` stays within the 2,000-token always-on budget.
4. **Internalization (Explicit $\rightarrow$ Tacit Runtime Behavior)**:
   Run repository quality & governance gates so every future agent instance loads validated assets:
   ```sh
   ./bin/sogf lint && ./bin/sogf context-budget --root .
   ```

## Guardrails Against Institutional Bloat ("Bureaucratic Ossification")

Human bureaucracies decay by adding new rules after every incident without retiring obsolete ones. Enforce two anti-bloat laws during every SECI update:
- **Replace, Don't Just Append**: Merge overlapping rules and delete vague prose whenever adding a concrete procedure.
- **Verify Zero Lint & Budget Regression**: Every skill or agent edit must pass `./bin/sogf lint` with `0` errors and preserve clean progressive disclosure.
