---
name: sogf-seci-evolution
description: >-
  Convert tacit execution trajectories, rework defects, orchestration
  under-delegation collapses, serial subagent dripping, and human corrections
  into explicit institutional assets using Nonaka & Takeuchi's SECI Knowledge
  Spiral, Chris Argyris's Double-Loop Learning, and Toyota A3 root-cause
  postmortems. Activate after an Andon escalation, a multi-round rework cycle,
  an `under_delegated` or PIP alert from post-eval/scorecard, or when asked to
  distill session learnings into reusable skills or scripts.
---

# SOGF SECI Knowledge Spiral & Double-Loop Organizational Evolution

Fixing a bug or manually recovering a slow session inside the current conversation is **Single-Loop Learning**—when the session ends, the ephemeral instance dies and the organization forgets. **Double-Loop Learning (Chris Argyris)** asks: *"Which missing SOP, ambiguous Work Order boundary, under-scored dispatch rubric, or absent P1 check allowed this defect or orchestration bottleneck to occur?"* and upgrades the persistent repository so future instances inherit the immunity automatically.

## The Four-Stage Silicon SECI Flywheel

1. **Socialization (Tacit -> Tacit)**: Capture the raw failure trajectory, Checker rejection diff, Andon alert, `under_delegated` flag, or repeated human correction from `.sogf/ledger.jsonl` and session artifacts.
2. **Externalization (Tacit -> Explicit)**: Draft a concise **Toyota A3 Root-Cause Retrospective** following [references/a3-retrospective-template.md](./references/a3-retrospective-template.md), running a **5-Whys** analysis down to an institutional gap (never stop at "the model hallucinated" or "the agent forgot to parallelize").
3. **Combination (Explicit -> Explicit)**: Translate the root-cause countermeasure into the **lowest-token, highest-determinism** institutional layer:
   - *First choice (`P1` Poka-Yoke)*: Add a deterministic validator or CLI check in `bin/sogf` if the rule is mechanically verifiable.
   - *Second choice (Skill / Reference Patch)*: Add a crisp decision trigger, wave playbook, or negative anti-pattern example to the relevant `skills/<name>/SKILL.md` or `references/*.md`.
   - *Last choice (`AGENTS.md` Charter)*: Modify `AGENTS.md` **only** for universal cross-domain invariants, verifying `./bin/sogf context-budget` stays well within the 2,000-token always-on budget.
4. **Internalization (Explicit -> Tacit Runtime Behavior)**:
   Run repository quality & governance gates so every future agent instance loads validated assets:
   ```sh
   ./bin/sogf lint && ./bin/sogf context-budget --root .
   ```

## Standard Orchestration Pathology Countermeasures

Whenever `sogf post-eval` or `sogf scorecard` flags an orchestration bottleneck, apply targeted double-loop remedies:

1. **1-Subagent Collapse (`under_delegated`: Tier 2 `< 2` or Tier 3 `< 3` delegated subagent roles)**:
   - *Root Cause*: Primary orchestrator (`[A]`) failed to freeze an upstream contract, under-scored `parallelism`, or collapsed `[R]` coding into `[A]` while spawning only `1` token Checker.
   - *Double-Loop Countermeasure*: Enforce `Orchestrator [A] != Maker [R]`, pre-partition disjoint `allowed_paths` in the Work Order template, and route Wave 2 mutations to parallel `core` domain specialists before Wave 3 Checker gate(s).
2. **Serial Subagent Dripping (Turn-by-Turn Invocation of Independent Peers)**:
   - *Root Cause*: Launching Wave 1 Scouts, Wave 2 disjoint Makers, or Wave 3 Dual-Lens Checkers sequentially across separate turns instead of one parallel batch turn.
   - *Double-Loop Countermeasure*: Require explicit `execution_waves` batching in the Work Order and emit all independent peer calls of each wave inside a single assistant tool-call turn.

## Guardrails Against Institutional Bloat ("Bureaucratic Ossification")

Human bureaucracies decay by adding new rules after every incident without retiring obsolete ones. Enforce two anti-bloat laws during every SECI update:
- **Replace, Don't Just Append**: Merge overlapping rules and delete timid or vague prose whenever adding a concrete procedure.
- **Verify Zero Lint & Budget Regression**: Every skill or agent edit must pass `./bin/sogf lint` with `0` errors and preserve clean progressive disclosure (`>= 0.70`).
