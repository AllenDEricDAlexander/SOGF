---
name: sogf-srm-finops
description: >-
  Run default-on post-task evaluation (unless explicitly opted out by the user)
  and manage the Silicon Workforce using Human Resource Management (SRM: P1-P4
  job grading, 4D Balanced Scorecard, Multi-Agent Leverage & Under-Delegation
  governance, PIP & zombie-asset pruning) and Managerial Accounting (AI FinOps
  context-budget accounting and activity-based token ROI). Activate
  automatically at the close of every non-trivial engineering/research task
  unless the user explicitly says not to evaluate, or when auditing context
  budgets and scorecards.
---

# SOGF Silicon Resource Management (SRM), AI FinOps & Default Post-Task Evaluation

This skill applies **Human Resource Management (Job Grading, Multi-Agent Leverage & Kaplan-Norton Balanced Scorecard)** and **Managerial Accounting (Activity-Based Costing & Zero-Based Context Budgeting)** to AI agent fleets, enforcing **default-on post-task evaluation** with an explicit user opt-out escape hatch.

## 1. Default-On Post-Task Evaluation Protocol (Opt-Out Only)

Post-task evaluation is **mandatory by default** at the conclusion of every non-trivial task (Tier 1, Tier 2, or Tier 3) that mutates files, configurations, or deliverables.

### Explicit Opt-Out Rule
Skip post-task evaluation **ONLY** if:
1. The user explicitly asks not to evaluate in the prompt or session (`skip eval`, `no eval`, `without evaluation`, `--no-eval`, or an explicit opt-out phrase in the user's language), OR
2. The request was a pure single-turn factual question or read-only status check with zero mutations.

### One-Step Deterministic Execution (`sogf post-eval`) & Pre-Reply / Anti-Collapse UI Rules

- **CRITICAL Pre-Reply `post-eval` Rule**: On every mutation task, execute `sogf post-eval` **as the final visible `run_command` tool call** (paired with `update_steps` marking all steps `done`) **BEFORE emitting your closing user-facing response** (listing all delegated wave subagent roles in `--role` and hierarchy depth in `--layers-used 1..3`) so lifecycle `Stop` hooks see a fresh current-turn ledger entry and never need to interrupt. Skip silently on pure read-only Q&A turns with zero current-turn mutations.
- **CRITICAL Anti-Collapse UI Rule (Stop-Hook Continuation Safety)**: If a `Stop` hook continuation ever triggers after you already emitted a response, IDE/chat UIs (such as Antigravity) fold your pre-hook message into the `Worked for Xm ›` steps container. Therefore, emit the **Subagent Work Outcomes & SOGF Post-Task Evaluation** alongside the `sogf post-eval` tool call (so it folds into `Worked for Xm ›`), and in your final `tools=[]` response **MUST re-emit your COMPLETE user-facing answer/deliverable summary in full**—**NEVER output only the evaluation block alone and NEVER use HTML `<details>`/`<summary>` toggles!**

```sh
sogf post-eval \
  --ledger .sogf/ledger.jsonl \
  --work-order-id WO-001 \
  --tier map-reduce-swarm \
  --layers-used 2 \
  --role "sogf-scout,rust-engineer,react-specialist,code-reviewer,qa-expert" \
  --skill "sogf-dispatch,sogf-lean-ops,sogf-internal-control" \
  --outcome approved_first_pass \
  --rework-rounds 0 \
  --tokens 18400 \
  --waste-actions 0 \
  --total-actions 12 \
  --user-input "<latest user request text>"
```

- **`--layers-used` (`1..3`, Occam's Razor Depth Tracking)**: Record `1` for in-place Tier 1 (`monolith-jit`), `2` for standard flat Tier 2/3 (`L1 Main -> L2 Specialists`, the default ceiling), and `3` **only** when an ultra-complex `--federated` mission delegated domain sub-trees through Layer-2 `sogf-orchestrator` instances to Layer-3 leaf `Scout/Maker/Checker` specialists (`Layer 4+` is strictly forbidden).
- If `--user-input` contains an opt-out phrase, `post-eval` returns `{"status": "SKIPPED_OPT_OUT"}` without writing to `.sogf/ledger.jsonl`; omit evaluation telemetry and deliver the result cleanly.
- **Multi-Agent Leverage & Under-Delegation Check**: `post-eval` verifies delegated subagent role count against topology floors—flagging **`under_delegated`** (and forcing `seci_recommended = true`) whenever a **Tier 2 (`sod-cell`)** task records `< 2` delegated subagent roles or a **Tier 3 (`map-reduce-swarm`)** task records `< 3` delegated subagent roles (the *1-subagent collapse* anti-pattern where `[A]` self-codes and calls 1 Checker).

### Native Step-Folded Work Record & Per-Subagent Outcome Reporting (Zero `<details>` Tags)

In IDE/chat hosts (such as Antigravity), messages emitted **in the same turn alongside a visible tool call** (`read_file`, `edit_file`, `write_file`, `run_command`, `invoke_subagent` paired with `update_steps`) are automatically folded inside the host's native **`Worked for Xm › ⊙ N/N steps`** container (collapsed into a single header bar by default, and readable step-by-step when clicked open), whereas `tools=[]` text and HTML `<details>` tags render outside in the main chat stream.

On every non-trivial / multi-agent task (unless opted out):
1. **Report Wave & Subagent Work Outcomes Inside Tool-Calling Steps (`Worked for Xm › ⊙ N/N steps`)**:
   - At each wave transition (alongside `update_steps` + the next visible tool call) and on the **final tool-calling step** (alongside `update_steps(all done)` + `run_command("sogf post-eval ...")`), emit concise localized work-record prose reporting:
     - **Subagent Work Outcomes (子 Agent 工作结果汇报)**: Every delegated Wave 1/2/3 subagent (`Wave -> Role/Type` with `[Role](conversation://<id>)` link when available, assigned scope/shard, and concrete findings, modified files + test counts, or Checker `APPROVED`/`REWORK` verdict; or Tier 1 `0`-subagent note).
     - **SOGF Post-Task Evaluation (SOGF 事后评估)**: Topology Tier / Layers & Multi-Wave Leverage (`delegated_subagent_count`), First-Pass/Rework Outcome & DoD Verification Evidence, and Waste Ratio / FinOps (+ 1 concrete `sogf-seci-evolution` countermeasure whenever rework, Andon, PIP, or `under_delegated` occurs).
2. **Keep the Final `tools=[]` Reply Clean & Uncluttered**:
   - Once `sogf post-eval` finishes, emit **only** the clean, direct user-facing answer or deliverable overview in the final `tools=[]` message—**NEVER** wrap text in HTML `<details>` / `<summary>` (`点击展开`) tags and **NEVER** spill intermediate progress logs outside the native `Worked for Xm ›` bar!

Example message emitted **alongside** the final `update_steps(all done)` + `run_command("sogf post-eval ...")` tool call (which folds inside `Worked for Xm › ⊙ N/N steps`):

```markdown
已完成全量门禁校验，现记录本轮子 Agent 工作结果与 SOGF 事后评估：
- **Wave 1 · [侦察专员 (`sogf-scout`)](conversation://<id>)**：扫描 `<模块/文件>`，交付 `file:line` 根因与接口边界简报。
- **Wave 2 · [后端专员 (`rust-engineer`)](conversation://<id>)**：完成 `<分片 A>` `<M>` 个文件实现，`<K>/<K>` 单测通过（`exit 0`）。
- **Wave 2 · [前端专员 (`react-specialist`)](conversation://<id>)**：完成 `<分片 B>` 组件与 `<J>` 项测试（`exit 0`）。
- **Wave 3 · [独立审查 (`sogf-checker`)](conversation://<id>) & [测试门禁 (`qa-expert`)](conversation://<id>)**：冷启动复测与反作弊审计 **`APPROVED`**。
- **SOGF 事后评估**：`<tier>`（`layers_used=<1..3>`, `delegated_subagent_count=<N>`）｜`<一次通过 / N 轮返工通过>`（DoD 全绿）｜废动作率 `<W>/<T>`（`<pct>%`）｜SECI 对策：`<若有返工/PIP/退化时填写 1 条制度防呆改进>`。
```

## 2. Comparative Advantage & Four-Tier Job Grading (`P1`–`P4`)

Per **David Ricardo's Law of Comparative Advantage**, even if a flagship `P4` model can perform every task, assigning mechanical work or all hands-on coding to `[A]` `P4` wastes capital, latency, and strategic attention bandwidth.

| Grade | Corporate Equivalent | Implementation Medium | Authorized Workload |
| :--- | :--- | :--- | :--- |
| **`P4`** | Principal Architect / Arbiter | High-reasoning frontier model | Ambiguous framing, Coasean wave dispatch, contract freeze, arbitration, final sign-off |
| **`P3`** | Senior Domain Specialist | Balanced production model | Parallel Wave 2 implementation (`core` specialists / `sogf-maker`), Wave 3 verification (`sogf-checker` / `code-reviewer` / `qa-expert`) |
| **`P2`** | Associate Analyst / Scout | Fast lightweight model | Parallel Wave 1 read-only discovery (`>= 4` files), doc/log synthesis (`sogf-scout`) |
| **`P1`** | Standardized Shop Tooling | Deterministic CLI / Script (`bin/sogf`) | Schema validation, scope checks, post-eval logging, scorecard aggregation (`0` LLM tokens) |

## 3. Zero-Based Context Budget & 4D Balanced Scorecard

Audit always-on context overhead, multi-agent leverage, and cumulative fleet performance deterministically (see [references/scorecard-metrics.md](./references/scorecard-metrics.md)):

```sh
sogf context-budget --root .
sogf scorecard --ledger .sogf/ledger.jsonl
```

- **Always-On Charter Cap**: Keep root `AGENTS.md` well under **2,000 estimated tokens** (`~8 KB`).
- **Progressive Disclosure Ratio**: Keep `>= 70%` of skill specification weight deferred in `SKILL.md` bodies and `references/`.
- **Multi-Agent Leverage & Under-Delegation Governance**: `sogf scorecard` monitors `multi_agent_leverage` and flags `under_delegated` Tier 2 (`< 2` roles) or Tier 3 (`< 3` roles) executions for immediate orchestration repair via `sogf-seci-evolution`.
- **PIP & Zombie Asset Governance**: Any role/skill dropping below **70% FPY** or exceeding **25% Waste Action Ratio** enters a **PIP (Performance Improvement Plan)** via `sogf-seci-evolution`; mounted assets with `0` activations across `>= 20` work orders are flagged for demotion to project-only assignment.
