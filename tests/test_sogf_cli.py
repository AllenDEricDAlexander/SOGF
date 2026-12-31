from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
CLI = REPO_ROOT / "bin" / "sogf"


def run_cli(*args: str) -> tuple[int, dict]:
    proc = subprocess.run(
        [sys.executable, str(CLI), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    stream = proc.stdout.strip() or proc.stderr.strip()
    payload = json.loads(stream) if stream else {}
    return proc.returncode, payload


class TestSogfCli(unittest.TestCase):
    def test_lint_passes_on_repository(self) -> None:
        code, data = run_cli("lint", "--root", str(REPO_ROOT))
        self.assertEqual(code, 0, msg=f"Lint issues: {data.get('issues')}")
        self.assertEqual(data["status"], "PASS")
        self.assertEqual(data["skills_count"], 5)
        self.assertEqual(data["agents_md_count"], 5)
        self.assertEqual(data["agents_toml_count"], 5)

    def test_context_budget_stays_healthy(self) -> None:
        code, data = run_cli("context-budget", "--root", str(REPO_ROOT))
        self.assertEqual(code, 0, msg=f"Budget warnings: {data.get('warnings')}")
        self.assertEqual(data["status"], "HEALTHY")
        self.assertLessEqual(
            data["always_on_charter"]["estimated_tokens"],
            data["always_on_charter"]["token_cap"],
        )
        self.assertGreaterEqual(
            data["skills_finops"]["progressive_disclosure_ratio"], 0.70
        )

    def test_coasean_dispatch_tiers_and_work_order_emission(self) -> None:
        # High coupling, low pollution, low blast radius -> Tier 1 monolith-jit
        code, t1 = run_cli(
            "dispatch",
            "--title",
            "Tight local helper tweak",
            "--coupling",
            "5",
            "--pollution",
            "1",
            "--blast-radius",
            "1",
            "--parallelism",
            "1",
        )
        self.assertEqual(code, 0)
        self.assertEqual(t1["tier"], "monolith-jit")
        self.assertEqual(t1["min_subagents"], 0)
        self.assertEqual(t1["recommended_wip"], 1)
        self.assertIn("wave_1_execution", t1["execution_waves"])
        self.assertEqual(t1["anti_collapse_rule"], "Direct Tier 1 execution")

        # High blast radius, moderate pollution -> Tier 2 sod-cell + work order
        with tempfile.TemporaryDirectory() as tmp:
            wo_file = Path(tmp) / "WO-200.json"
            code, t2 = run_cli(
                "dispatch",
                "--title",
                "Auth token rotation refactor",
                "--coupling",
                "2",
                "--pollution",
                "4",
                "--blast-radius",
                "5",
                "--parallelism",
                "2",
                "--emit-work-order",
                str(wo_file),
            )
            self.assertEqual(code, 0)
            self.assertEqual(t2["tier"], "sod-cell")
            self.assertIn("sogf-checker", t2["recommended_roles"])
            self.assertIn("sogf-scout", t2["recommended_roles"])
            self.assertGreaterEqual(t2["min_subagents"], 2)
            self.assertIn("wave_1_discovery", t2["execution_waves"])
            self.assertIn("wave_2_execution", t2["execution_waves"])
            self.assertIn("wave_3_verification", t2["execution_waves"])
            self.assertIn("(min_subagents >= 2)", t2["anti_collapse_rule"])
            self.assertIn("single-subagent collapse", t2["anti_collapse_rule"])
            self.assertTrue(wo_file.is_file())
            wo_json = json.loads(wo_file.read_text(encoding="utf-8"))
            self.assertEqual(wo_json["execution_waves"], t2["execution_waves"])

        # Parallelism = 3, low coupling -> Tier 3 map-reduce-swarm with multi-wave blueprint
        code, t3_mid = run_cli(
            "dispatch",
            "--title",
            "Fullstack 3-module feature slice",
            "--coupling",
            "2",
            "--pollution",
            "3",
            "--blast-radius",
            "3",
            "--parallelism",
            "3",
        )
        self.assertEqual(code, 0)
        self.assertEqual(t3_mid["tier"], "map-reduce-swarm")
        self.assertGreaterEqual(t3_mid["min_subagents"], 4)
        self.assertIn("wave_1_discovery", t3_mid["execution_waves"])
        self.assertIn("wave_2_execution", t3_mid["execution_waves"])
        self.assertIn("wave_3_verification", t3_mid["execution_waves"])
        self.assertIn("(min_subagents >= 3)", t3_mid["anti_collapse_rule"])
        self.assertIn("single-subagent collapse", t3_mid["anti_collapse_rule"])

        # High parallelism, low coupling -> Tier 3 map-reduce-swarm
        code, t3 = run_cli(
            "dispatch",
            "--title",
            "Audit 5 independent microservices",
            "--coupling",
            "1",
            "--pollution",
            "5",
            "--blast-radius",
            "3",
            "--parallelism",
            "5",
        )
        self.assertEqual(code, 0)
        self.assertEqual(t3["tier"], "map-reduce-swarm")
        self.assertLessEqual(t3["recommended_wip"], 5)

        # High-coupling safety brake (c=4, p=4, b=4, s=4) blocks swarm and routes to sod-cell
        code, t_brake = run_cli(
            "dispatch",
            "--title",
            "Tightly coupled 4-file state machine",
            "--coupling",
            "4",
            "--pollution",
            "4",
            "--blast-radius",
            "4",
            "--parallelism",
            "4",
        )
        self.assertEqual(code, 0)
        self.assertEqual(t_brake["tier"], "sod-cell")

        # Out-of-range inputs (0, 6) rejected with exit code 2
        for bad_field, bad_val in (("--coupling", "0"), ("--parallelism", "6")):
            args_map = {
                "--coupling": "2",
                "--pollution": "2",
                "--blast-radius": "2",
                "--parallelism": "2",
            }
            args_map[bad_field] = bad_val
            flat_args = ["dispatch", "--title", "Invalid bounds"]
            for k, v in args_map.items():
                flat_args.extend([k, v])
            bad_code, bad_err = run_cli(*flat_args)
            self.assertEqual(bad_code, 2)
            self.assertIn("must be in 1..5", bad_err.get("error", ""))

    def test_verify_handoff_enforces_sod_scope_and_andon_caps(self) -> None:
        # Sample valid handoff passes
        code, ok = run_cli(
            "verify-handoff",
            "--work-order",
            str(REPO_ROOT / "examples" / "sample-work-order.json"),
            "--handoff",
            str(REPO_ROOT / "examples" / "sample-handoff.json"),
        )
        self.assertEqual(code, 0)
        self.assertEqual(ok["status"], "APPROVED")

        # SoD self-grading + forbidden path touch triggers ANDON_ESCALATE
        with tempfile.TemporaryDirectory() as tmp:
            bad_handoff = Path(tmp) / "bad-handoff.json"
            payload = json.loads(
                (REPO_ROOT / "examples" / "sample-handoff.json").read_text(encoding="utf-8")
            )
            payload["maker_id"] = "sogf-checker-1"
            payload["changed_files"].append("tests/acceptance/test_gate.py")
            bad_handoff.write_text(json.dumps(payload), encoding="utf-8")

            code, res = run_cli(
                "verify-handoff",
                "--work-order",
                str(REPO_ROOT / "examples" / "sample-work-order.json"),
                "--handoff",
                str(bad_handoff),
            )
            self.assertEqual(code, 1)
            self.assertEqual(res["status"], "ANDON_ESCALATE")
            self.assertGreaterEqual(len(res["violations"]), 2)

    def test_scorecard_and_pip_detection(self) -> None:
        code, sample = run_cli(
            "scorecard",
            "--ledger",
            str(REPO_ROOT / "examples" / "sample-ledger.jsonl"),
            "--root",
            str(REPO_ROOT),
        )
        self.assertEqual(code, 0)
        self.assertEqual(sample["delivery_quality"]["total_work_orders"], 4)
        self.assertEqual(sample["delivery_quality"]["first_pass_yield"], 0.75)
        self.assertIn("multi_agent_leverage", sample)
        self.assertEqual(sample["multi_agent_leverage"]["multi_agent_work_orders"], 3)
        self.assertEqual(sample["multi_agent_leverage"]["under_delegated_work_orders"], 3)

        # Low FPY triggers PIP alert
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "ledger.jsonl"
            for idx in range(3):
                run_cli(
                    "audit-log",
                    "--ledger",
                    str(ledger),
                    "--work-order-id",
                    f"WO-FAIL-{idx}",
                    "--tier",
                    "sod-cell",
                    "--role",
                    "sogf-maker",
                    "--skill",
                    "sogf-lean-ops",
                    "--outcome",
                    "approved_after_rework",
                    "--rework-rounds",
                    "2",
                    "--tokens",
                    "20000",
                    "--waste-actions",
                    "5",
                    "--total-actions",
                    "10",
                )
            code, sc = run_cli("scorecard", "--ledger", str(ledger), "--root", str(REPO_ROOT))
            self.assertEqual(code, 0)
            self.assertEqual(len(sc["asset_health"]["pip_candidates"]), 1)
            self.assertEqual(sc["asset_health"]["pip_candidates"][0]["role"], "sogf-maker")

    def test_poka_yoke_two_step_install_and_uninstall(self) -> None:
        with tempfile.TemporaryDirectory() as target_tmp:
            target = Path(target_tmp)
            # Step 1: Preview must NOT create files on disk
            code, preview = run_cli("install", "--target", str(target), "--tools", "agy,claude,codex")
            self.assertEqual(code, 0)
            self.assertEqual(preview["mode"], "PREVIEW")
            self.assertFalse((target / ".agents").exists())

            # Step 2: Confirm creates symlinks and manifest
            code, applied = run_cli(
                "install", "--target", str(target), "--tools", "agy,claude,codex", "--confirm"
            )
            self.assertEqual(code, 0)
            self.assertEqual(applied["mode"], "APPLIED")
            self.assertTrue((target / ".agents" / "skills" / "sogf-dispatch").is_symlink())
            self.assertTrue((target / ".claude" / "agents" / "sogf-checker.md").is_symlink())
            self.assertTrue((target / ".codex" / "agents" / "sogf-checker.toml").is_symlink())

            # Step 3: Uninstall with --confirm cleans up cleanly
            code, removed = run_cli("uninstall", "--target", str(target), "--confirm")
            self.assertEqual(code, 0)
            self.assertEqual(removed["mode"], "REMOVED")
            self.assertFalse((target / ".claude" / "agents" / "sogf-checker.md").exists())

    def test_default_post_eval_and_opt_out_and_stop_hook(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            ledger = tmp_path / ".sogf" / "ledger.jsonl"

            # 1. Explicit opt-out phrases skip evaluation and leave ledger untouched
            for phrase in ["这次修一下，不要评估", "Please fix typo, skip eval", "run --no-eval"]:
                code, skipped = run_cli(
                    "post-eval",
                    "--ledger",
                    str(ledger),
                    "--work-order-id",
                    "WO-SKIP",
                    "--user-input",
                    phrase,
                )
                self.assertEqual(code, 0)
                self.assertEqual(skipped["status"], "SKIPPED_OPT_OUT")
                self.assertFalse(skipped["evaluated"])
                self.assertFalse(ledger.exists())

            # 2. Normal request evaluates by default, logs multi-role telemetry, and computes rolling metrics
            code, evaluated = run_cli(
                "post-eval",
                "--ledger",
                str(ledger),
                "--work-order-id",
                "WO-301",
                "--tier",
                "sod-cell",
                "--role",
                "rust-engineer,sogf-checker",
                "--skill",
                "sogf-dispatch,localskillhub",
                "--outcome",
                "approved_first_pass",
                "--rework-rounds",
                "0",
                "--waste-actions",
                "1",
                "--total-actions",
                "10",
                "--user-input",
                "做成默认触发事后评估的机制，除非我要求了，不要评估的情况，才放弃事后评估。",
            )
            self.assertEqual(code, 0)
            self.assertEqual(evaluated["status"], "EVALUATED")
            self.assertTrue(evaluated["evaluated"])
            self.assertFalse(evaluated["seci_recommended"])
            self.assertEqual(evaluated["rolling_metrics"]["total_ledger_records"], 2)

            # 3. Stop hook enforces post-eval once on dirty work-order workspace, respects opt-out & continuationActive
            ws_dir = tmp_path / "dirty-ws"
            wo_dir = ws_dir / ".sogf" / "work-orders"
            wo_dir.mkdir(parents=True)
            (wo_dir / "WO-999.json").write_text("{}", encoding="utf-8")

            opt_out_payload = json.dumps(
                {
                    "conversationId": "conv-optout",
                    "cwd": str(ws_dir),
                    "artifactDirectoryPath": str(tmp_path / "art1"),
                    "lastUserInput": "改完直接发我，免评估",
                    "terminationReason": "NO_TOOL_CALL",
                    "continuationActive": False,
                }
            )
            code, hook_skip = run_cli("stop-hook", "--input-json", opt_out_payload)
            self.assertEqual(code, 0)
            self.assertEqual(hook_skip, {})

            active_payload = json.dumps(
                {
                    "conversationId": "conv-enforce",
                    "cwd": str(ws_dir),
                    "artifactDirectoryPath": str(tmp_path / "art2"),
                    "lastUserInput": "重构子代理分发模块",
                    "terminationReason": "NO_TOOL_CALL",
                    "continuationActive": False,
                }
            )
            code, hook_cont = run_cli("stop-hook", "--input-json", active_payload)
            self.assertEqual(code, 0)
            self.assertEqual(hook_cont.get("decision"), "continue")

            # Second call in same turn/prompt is debounced (no infinite loop!)
            code, hook_debounced = run_cli("stop-hook", "--input-json", active_payload)
            self.assertEqual(code, 0)
            self.assertEqual(hook_debounced, {})

            # Async yield (fullyIdle=False) and child subagent sessions never trigger stop-hook nudge
            subagent_transcript = tmp_path / "subagent_transcript.jsonl"
            subagent_transcript.write_text(
                json.dumps(
                    {
                        "step_index": 0,
                        "source": "SYSTEM",
                        "type": "SYSTEM_MESSAGE",
                        "content": "[Message] timestamp=2026-12-30T00:00:00Z sender=parent-id content=Check code",
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            for non_root_payload in [
                {
                    "conversationId": "conv-async",
                    "cwd": str(ws_dir),
                    "artifactDirectoryPath": str(tmp_path / "art3"),
                    "lastUserInput": "并行启动子代理检查",
                    "terminationReason": "NO_TOOL_CALL",
                    "fullyIdle": False,
                },
                {
                    "conversationId": "subagent-child-1",
                    "rootConversationId": "conv-root-parent",
                    "cwd": str(ws_dir),
                    "artifactDirectoryPath": str(tmp_path / "art4"),
                    "lastUserInput": "只读审查",
                    "terminationReason": "NO_TOOL_CALL",
                    "fullyIdle": True,
                },
                {
                    "conversationId": "subagent-via-transcript",
                    "transcriptPath": str(subagent_transcript),
                    "cwd": str(ws_dir),
                    "artifactDirectoryPath": str(tmp_path / "art5"),
                    "lastUserInput": "Act as sogf-checker",
                    "terminationReason": "NO_TOOL_CALL",
                    "fullyIdle": True,
                },
            ]:
                code, res_skip = run_cli("stop-hook", "--input-json", json.dumps(non_root_payload))
                self.assertEqual(code, 0)
                self.assertEqual(res_skip, {})

    def test_dashboard_generates_inside_sogf_and_rejects_external_paths(self) -> None:
        live_html = REPO_ROOT / "dashboard" / "index.html"
        before_bytes = live_html.read_bytes() if live_html.exists() else None

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            sandbox_root = tmp_path / "SOGF"
            (sandbox_root / "dashboard").mkdir(parents=True)
            for rel in ("AGENTS.md", "plugin.json", "skills", "agents", "examples"):
                (sandbox_root / rel).symlink_to(REPO_ROOT / rel)
            (sandbox_root / "dashboard" / "template.html").symlink_to(
                REPO_ROOT / "dashboard" / "template.html"
            )

            # Seed a synthetic ledger entry including `</script>` to verify safe JSON escaping
            ledger_file = sandbox_root / ".sogf" / "ledger.jsonl"
            ledger_file.parent.mkdir(parents=True)
            ledger_file.write_text(
                json.dumps(
                    {
                        "timestamp": "2026-12-30T12:00:00Z",
                        "work_order_id": "WO-XSS-</script>-TEST",
                        "tier": "sod-cell",
                        "role": "sogf-maker",
                        "skill": "sogf-dispatch",
                        "outcome": "approved_first_pass",
                        "rework_rounds": 0,
                        "tokens": 1200,
                        "waste_actions": 0,
                        "total_actions": 5,
                        "scope_violations": 0,
                    }
                )
                + "\n",
                encoding="utf-8",
            )

            ext_out = tmp_path / "outside.html"
            # Rejects writing outside SOGF root
            code_bad, err_bad = run_cli(
                "dashboard",
                "--root",
                str(sandbox_root),
                "--output",
                str(ext_out),
                "--no-auto-scan",
            )
            self.assertEqual(code_bad, 2)
            self.assertIn("must reside inside SOGF root", err_bad.get("error", ""))
            self.assertFalse(ext_out.exists())

            # Generates self-contained HTML inside sandboxed SOGF/dashboard/index.html without personal paths
            code_ok, ok_data = run_cli(
                "dashboard",
                "--root",
                str(sandbox_root),
                "--ledger",
                str(ledger_file),
                "--no-auto-scan",
            )
            self.assertEqual(code_ok, 0)
            self.assertEqual(ok_data["status"], "GENERATED")
            out_html = sandbox_root / "dashboard" / "index.html"
            self.assertTrue(out_html.is_file())
            html_content = out_html.read_text(encoding="utf-8")
            self.assertNotIn("__SOGF_SNAPSHOT_JSON__", html_content)
            self.assertNotIn(str(sandbox_root), html_content)
            self.assertNotIn("WO-XSS-</script>-TEST", html_content)
            self.assertIn(r"WO-XSS-<\/script>-TEST", html_content)
            self.assertIn("sogf-telemetry-data", html_content)

        # Read-only verification on live repository dashboard artifact (zero mutation during unittest)
        if before_bytes is not None:
            self.assertEqual(before_bytes, live_html.read_bytes())
            live_text = live_html.read_text(encoding="utf-8")
            self.assertNotIn("__SOGF_SNAPSHOT_JSON__", live_text)
            self.assertNotIn(str(REPO_ROOT), live_text)

    def test_under_delegation_detection_and_simulator_parity(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / ".sogf" / "ledger.jsonl"

            # 1. Single-subagent collapse in sod-cell (orchestrator + checker only -> 1 delegated subagent)
            code, collapsed = run_cli(
                "post-eval",
                "--ledger",
                str(ledger),
                "--work-order-id",
                "WO-COLLAPSE-1",
                "--tier",
                "sod-cell",
                "--role",
                "primary-orchestrator,sogf-checker",
                "--skill",
                "sogf-dispatch,sogf-internal-control",
                "--outcome",
                "approved_first_pass",
            )
            self.assertEqual(code, 0)
            self.assertEqual(collapsed["delegated_subagent_count"], 1)
            self.assertTrue(collapsed["under_delegated"])
            self.assertTrue(collapsed["seci_recommended"])
            self.assertIn("expected >= 2", collapsed["delegation_advisory"])

            # 2. Proper Tier 2 delegation (orchestrator + specialist maker + checker -> 2 delegated subagents)
            code, healthy_t2 = run_cli(
                "post-eval",
                "--ledger",
                str(ledger),
                "--work-order-id",
                "WO-HEALTHY-2",
                "--tier",
                "sod-cell",
                "--role",
                "primary-orchestrator,rust-engineer,sogf-checker",
                "--skill",
                "sogf-dispatch,sogf-lean-ops,sogf-internal-control",
                "--outcome",
                "approved_first_pass",
            )
            self.assertEqual(code, 0)
            self.assertEqual(healthy_t2["delegated_subagent_count"], 2)
            self.assertFalse(healthy_t2["under_delegated"])
            self.assertNotIn("delegation_advisory", healthy_t2)

            # 3. Proper Tier 3 swarm delegation (orchestrator + scout + 2 makers + checker -> 4 delegated subagents)
            code, healthy_t3 = run_cli(
                "post-eval",
                "--ledger",
                str(ledger),
                "--work-order-id",
                "WO-SWARM-3",
                "--tier",
                "map-reduce-swarm",
                "--role",
                "sogf-orchestrator,sogf-scout,backend-developer,frontend-developer,sogf-checker",
                "--skill",
                "sogf-dispatch,sogf-lean-ops,sogf-internal-control",
                "--outcome",
                "approved_first_pass",
            )
            self.assertEqual(code, 0)
            self.assertEqual(healthy_t3["delegated_subagent_count"], 4)
            self.assertFalse(healthy_t3["under_delegated"])

            # 4. Scorecard aggregates logical work orders (stripping :<digits>) for multi_agent_leverage
            code, sc = run_cli("scorecard", "--ledger", str(ledger), "--root", str(REPO_ROOT))
            self.assertEqual(code, 0)
            leverage = sc["multi_agent_leverage"]
            self.assertEqual(leverage["multi_agent_work_orders"], 3)
            self.assertEqual(leverage["under_delegated_work_orders"], 1)
            self.assertAlmostEqual(leverage["avg_delegated_roles_tier2_plus"], 2.33, places=2)

        # 5. Simulator parity in dashboard/template.html matches recalibrated Coasean dispatch formula
        template_text = (REPO_ROOT / "dashboard" / "template.html").read_text(encoding="utf-8")
        self.assertIn("1.4 * (p - 1) + 1.8 * (s - 1) + 1.3 * (b - 1)", template_text)
        self.assertIn("1.4 * (c - 1) + 1.6", template_text)
        self.assertIn("deltaV > 0 && s >= 3 && c <= 3", template_text)

    def test_role_deduplication_mixed_case_and_tier3_boundaries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)

            # 1. Duplicate role names cannot bypass under_delegated or double-count role_stats
            dup_ledger = tmp_path / "dup.jsonl"
            code, dup_res = run_cli(
                "post-eval",
                "--ledger",
                str(dup_ledger),
                "--work-order-id",
                "WO-DUP-1",
                "--tier",
                "sod-cell",
                "--role",
                "primary-orchestrator,sogf-maker,sogf-maker",
                "--outcome",
                "approved_first_pass",
            )
            self.assertEqual(code, 0)
            self.assertEqual(dup_res["roles"], ["primary-orchestrator", "sogf-maker"])
            self.assertEqual(dup_res["delegated_subagent_count"], 1)
            self.assertTrue(dup_res["under_delegated"])
            self.assertEqual(len(dup_ledger.read_text(encoding="utf-8").splitlines()), 2)

            # Distinct numbered shard roles remain distinct subagents
            code, shards_res = run_cli(
                "post-eval",
                "--ledger",
                str(dup_ledger),
                "--work-order-id",
                "WO-SHARDS-1",
                "--tier",
                "map-reduce-swarm",
                "--role",
                "primary-orchestrator,rust-engineer-1,rust-engineer-2,sogf-checker",
                "--outcome",
                "approved_first_pass",
            )
            self.assertEqual(code, 0)
            self.assertEqual(shards_res["delegated_subagent_count"], 3)
            self.assertFalse(shards_res["under_delegated"])

            # 2. Mixed-case orchestrator names are stripped case-insensitively
            case_ledger = tmp_path / "case.jsonl"
            code, mixed_res = run_cli(
                "post-eval",
                "--ledger",
                str(case_ledger),
                "--work-order-id",
                "WO-CASE-1",
                "--tier",
                "sod-cell",
                "--role",
                "Primary-Orchestrator,SOGF-ORCHESTRATOR,sogf-checker",
                "--outcome",
                "approved_first_pass",
            )
            self.assertEqual(code, 0)
            self.assertEqual(mixed_res["delegated_subagent_count"], 1)
            self.assertTrue(mixed_res["under_delegated"])

            # 3. Re-logging the same WO-SAME-ID twice is idempotent in scorecard multi_agent_leverage
            idem_ledger = tmp_path / "idem.jsonl"
            for role_arg in (
                "primary-orchestrator,sogf-checker",
                "PRIMARY-ORCHESTRATOR,SOGF-CHECKER",
            ):
                code, _ = run_cli(
                    "post-eval",
                    "--ledger",
                    str(idem_ledger),
                    "--work-order-id",
                    "WO-SAME-ID",
                    "--tier",
                    "sod-cell",
                    "--role",
                    role_arg,
                    "--outcome",
                    "approved_first_pass",
                )
                self.assertEqual(code, 0)

            code, idem_sc = run_cli("scorecard", "--ledger", str(idem_ledger), "--root", str(REPO_ROOT))
            self.assertEqual(code, 0)
            self.assertEqual(idem_sc["multi_agent_leverage"]["multi_agent_work_orders"], 1)
            self.assertEqual(idem_sc["multi_agent_leverage"]["avg_delegated_roles_tier2_plus"], 1.0)
            self.assertEqual(idem_sc["multi_agent_leverage"]["under_delegated_work_orders"], 1)

            # 4. Tier 3 map-reduce-swarm exact boundary: 2 delegated -> True, 3 delegated -> False
            t3_ledger = tmp_path / "t3-boundary.jsonl"
            code, t3_under = run_cli(
                "post-eval",
                "--ledger",
                str(t3_ledger),
                "--work-order-id",
                "WO-T3-TWO",
                "--tier",
                "map-reduce-swarm",
                "--role",
                "sogf-orchestrator,backend-developer,sogf-checker",
                "--outcome",
                "approved_first_pass",
            )
            self.assertEqual(code, 0)
            self.assertEqual(t3_under["delegated_subagent_count"], 2)
            self.assertTrue(t3_under["under_delegated"])
            self.assertIn("expected >= 3", t3_under["delegation_advisory"])

            code, t3_ok = run_cli(
                "post-eval",
                "--ledger",
                str(t3_ledger),
                "--work-order-id",
                "WO-T3-THREE",
                "--tier",
                "map-reduce-swarm",
                "--role",
                "sogf-orchestrator,backend-developer,frontend-developer,sogf-checker",
                "--outcome",
                "approved_first_pass",
            )
            self.assertEqual(code, 0)
            self.assertEqual(t3_ok["delegated_subagent_count"], 3)
            self.assertFalse(t3_ok["under_delegated"])
            self.assertNotIn("delegation_advisory", t3_ok)

    def test_stop_hook_turn_aware_transcript_and_anti_collapse_reason(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            ws_dir = tmp_path / "git-ws"
            ws_dir.mkdir()
            subprocess.run(["git", "-C", str(ws_dir), "init", "-q"], check=True)
            subprocess.run(
                ["git", "-C", str(ws_dir), "config", "user.email", "test@example.com"],
                check=True,
            )
            subprocess.run(
                ["git", "-C", str(ws_dir), "config", "user.name", "SOGF Test"],
                check=True,
            )

            tracked = ws_dir / "app.py"
            tracked.write_text("v1\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(ws_dir), "add", "app.py"], check=True)
            subprocess.run(
                ["git", "-C", str(ws_dir), "commit", "-q", "-m", "init"], check=True
            )

            # Pre-existing historical dirty file, old work-order, and old ledger (2 hours old)
            old_ts = 1798760000.0
            tracked.write_text("v2-dirty-hours-ago\n", encoding="utf-8")
            os.utime(tracked, (old_ts, old_ts))

            wo_dir = ws_dir / ".sogf" / "work-orders"
            wo_dir.mkdir(parents=True)
            old_wo = wo_dir / "WO-OLD.json"
            old_wo.write_text("{}", encoding="utf-8")
            os.utime(old_wo, (old_ts, old_ts))

            ledger = ws_dir / ".sogf" / "ledger.jsonl"
            ledger.write_text('{"work_order_id":"WO-OLD"}\n', encoding="utf-8")
            os.utime(ledger, (old_ts + 10.0, old_ts + 10.0))

            # 1. Pure Q&A turn after old mutations (with malformed JSON line, prior turn edit,
            #    Stop-hook system message, Antigravity quoted TypeName='"sogf-scout"', and read-only run_command)
            turn_ts = old_ts + 3600.0
            turn_iso = datetime.fromtimestamp(turn_ts, tz=timezone.utc).strftime(
                "%Y-%m-%dT%H:%M:%SZ"
            )
            qa_transcript = tmp_path / "qa_transcript.jsonl"
            qa_transcript.write_text(
                "\n".join(
                    [
                        "{malformed-json-line-must-not-crash",
                        json.dumps(
                            {
                                "step_index": 0,
                                "source": "USER_EXPLICIT",
                                "type": "USER_INPUT",
                                "created_at": "2026-12-30T23:00:00Z",
                                "content": "Old engineering task",
                            }
                        ),
                        json.dumps(
                            {
                                "step_index": 1,
                                "source": "MODEL",
                                "type": "PLANNER_RESPONSE",
                                "created_at": "2026-12-30T23:00:05Z",
                                "tool_calls": [{"name": "edit_file", "args": {"Path": "app.py"}}],
                            }
                        ),
                        json.dumps(
                            {
                                "step_index": 2,
                                "role": "user",
                                "content": "Stop hook blocked termination: run post-eval",
                            }
                        ),
                        json.dumps(
                            {
                                "step_index": 3,
                                "source": "USER_EXPLICIT",
                                "type": "USER_INPUT",
                                "created_at": turn_iso,
                                "content": "现在仅解释一下 scorecard 的指标计算逻辑",
                            }
                        ),
                        json.dumps(
                            {
                                "step_index": 4,
                                "source": "MODEL",
                                "type": "PLANNER_RESPONSE",
                                "created_at": turn_iso,
                                "tool_calls": [
                                    {"name": "read_file", "args": {"Path": "app.py"}},
                                    {
                                        "name": "invoke_subagent",
                                        "args": {"TypeName": '"sogf-scout"', "Role": "Scout"},
                                    },
                                    {
                                        "name": "run_command",
                                        "args": {"CommandLine": "git status"},
                                    },
                                ],
                            }
                        ),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )

            qa_payload = json.dumps(
                {
                    "conversationId": "conv-qa-1",
                    "transcriptPath": str(qa_transcript),
                    "cwd": str(ws_dir),
                    "artifactDirectoryPath": str(tmp_path / "art-qa"),
                    "lastUserInput": "现在仅解释一下 scorecard 的指标计算逻辑",
                    "terminationReason": "NO_TOOL_CALL",
                }
            )
            code, qa_res = run_cli("stop-hook", "--input-json", qa_payload)
            self.assertEqual(code, 0)
            self.assertEqual(qa_res, {})

            # 2. Engineering turn delegating to a Maker subagent ('"backend-developer"') triggers
            #    continuation with CRITICAL ANTI-COLLAPSE UI RULE
            mut_transcript = tmp_path / "mut_transcript.jsonl"
            mut_transcript.write_text(
                "\n".join(
                    [
                        json.dumps(
                            {
                                "step_index": 0,
                                "source": "USER_EXPLICIT",
                                "type": "USER_INPUT",
                                "created_at": turn_iso,
                                "content": "实现三层架构 CLI 校验",
                            }
                        ),
                        json.dumps(
                            {
                                "step_index": 1,
                                "source": "MODEL",
                                "type": "PLANNER_RESPONSE",
                                "created_at": turn_iso,
                                "tool_calls": [
                                    {
                                        "name": "invoke_subagent",
                                        "args": {
                                            "TypeName": '"backend-developer"',
                                            "Role": "Maker",
                                        },
                                    }
                                ],
                            }
                        ),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            mut_payload = json.dumps(
                {
                    "conversationId": "conv-mut-1",
                    "transcriptPath": str(mut_transcript),
                    "cwd": str(ws_dir),
                    "artifactDirectoryPath": str(tmp_path / "art-mut"),
                    "lastUserInput": "实现三层架构 CLI 校验",
                    "terminationReason": "NO_TOOL_CALL",
                }
            )
            code, mut_res = run_cli("stop-hook", "--input-json", mut_payload)
            self.assertEqual(code, 0)
            self.assertEqual(mut_res.get("decision"), "continue")
            self.assertIn("CRITICAL ANTI-COLLAPSE UI RULE", mut_res.get("reason", ""))
            self.assertIn(
                "MUST re-emit your COMPLETE user-facing answer or delivery summary IN FULL first",
                mut_res.get("reason", ""),
            )
            self.assertIn("Worked for", mut_res.get("reason", ""))
            self.assertIn("do NOT use HTML `<details>` tags", mut_res.get("reason", ""))
            self.assertIn("subagent", mut_res.get("reason", ""))
            self.assertIn(
                "NEVER output only the evaluation block alone.",
                mut_res.get("reason", ""),
            )

            # 3. Turn where edit_file ran AND sogf post-eval already ran afterwards does NOT re-nudge
            eval_done_ts = time.time()
            eval_done_iso = datetime.fromtimestamp(
                eval_done_ts - 2.0, tz=timezone.utc
            ).strftime("%Y-%m-%dT%H:%M:%SZ")
            done_transcript = tmp_path / "done_transcript.jsonl"
            done_transcript.write_text(
                "\n".join(
                    [
                        json.dumps(
                            {
                                "type": "USER_INPUT",
                                "created_at": eval_done_iso,
                                "content": "修改并完成自评",
                            }
                        ),
                        json.dumps(
                            {
                                "type": "PLANNER_RESPONSE",
                                "created_at": eval_done_iso,
                                "tool_calls": [{"name": "edit_file", "args": {"Path": "app.py"}}],
                            }
                        ),
                        json.dumps(
                            {
                                "type": "PLANNER_RESPONSE",
                                "created_at": eval_done_iso,
                                "tool_calls": [
                                    {
                                        "name": "run_command",
                                        "args": {"CommandLine": "sogf post-eval --work-order-id WO-DONE"},
                                    }
                                ],
                            }
                        ),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            ledger.write_text('{"work_order_id":"WO-DONE"}\n', encoding="utf-8")
            os.utime(ledger, (eval_done_ts, eval_done_ts))

            done_payload = json.dumps(
                {
                    "conversationId": "conv-done-1",
                    "transcriptPath": str(done_transcript),
                    "cwd": str(ws_dir),
                    "artifactDirectoryPath": str(tmp_path / "art-done"),
                    "lastUserInput": "修改并完成自评",
                    "terminationReason": "NO_TOOL_CALL",
                }
            )
            code, done_res = run_cli("stop-hook", "--input-json", done_payload)
            self.assertEqual(code, 0)
            self.assertEqual(done_res, {})

            # 4. Turn with run_command only that creates/modifies a file on disk after baseline_ts triggers gate
            shell_turn_ts = eval_done_ts + 10.0
            shell_turn_iso = datetime.fromtimestamp(
                shell_turn_ts, tz=timezone.utc
            ).strftime("%Y-%m-%dT%H:%M:%SZ")
            new_untracked = ws_dir / "generated.txt"
            new_untracked.write_text("created via shell\n", encoding="utf-8")
            os.utime(new_untracked, (shell_turn_ts + 2.0, shell_turn_ts + 2.0))

            shell_transcript = tmp_path / "shell_transcript.jsonl"
            shell_transcript.write_text(
                "\n".join(
                    [
                        json.dumps(
                            {
                                "type": "USER_INPUT",
                                "created_at": shell_turn_iso,
                                "content": "通过脚本生成配置",
                            }
                        ),
                        json.dumps(
                            {
                                "type": "PLANNER_RESPONSE",
                                "created_at": shell_turn_iso,
                                "tool_calls": [
                                    {
                                        "name": "run_command",
                                        "args": {"CommandLine": "echo hi > generated.txt"},
                                    }
                                ],
                            }
                        ),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            shell_payload = json.dumps(
                {
                    "conversationId": "conv-shell-1",
                    "transcriptPath": str(shell_transcript),
                    "cwd": str(ws_dir),
                    "artifactDirectoryPath": str(tmp_path / "art-shell"),
                    "lastUserInput": "通过脚本生成配置",
                    "terminationReason": "NO_TOOL_CALL",
                }
            )
            code, shell_res = run_cli("stop-hook", "--input-json", shell_payload)
            self.assertEqual(code, 0)
            self.assertEqual(shell_res.get("decision"), "continue")

    def test_stop_hook_ledger_mtime_fallback_without_transcript(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            ws_dir = tmp_path / "fallback-ws"
            (ws_dir / "sub").mkdir(parents=True)
            subprocess.run(["git", "-C", str(ws_dir), "init", "-q"], check=True)
            subprocess.run(
                ["git", "-C", str(ws_dir), "config", "user.email", "test@example.com"],
                check=True,
            )
            subprocess.run(
                ["git", "-C", str(ws_dir), "config", "user.name", "SOGF Test"],
                check=True,
            )

            f_mod = ws_dir / "mod.py"
            f_del = ws_dir / "sub" / "obsolete.py"
            f_mod.write_text("base\n", encoding="utf-8")
            f_del.write_text("remove me\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(ws_dir), "add", "."], check=True)
            subprocess.run(
                ["git", "-C", str(ws_dir), "commit", "-q", "-m", "seed"], check=True
            )

            base_ts = 1798750000.0
            wo_dir = ws_dir / ".sogf" / "work-orders"
            wo_dir.mkdir(parents=True)
            wo_hist = wo_dir / "WO-HIST.json"
            wo_hist.write_text("{}", encoding="utf-8")
            f_mod.write_text("historical edit\n", encoding="utf-8")
            os.utime(wo_hist, (base_ts, base_ts))
            os.utime(f_mod, (base_ts, base_ts))

            ledger = ws_dir / ".sogf" / "ledger.jsonl"
            ledger_ts = base_ts + 60.0
            ledger.write_text('{"work_order_id":"WO-HIST"}\n', encoding="utf-8")
            os.utime(ledger, (ledger_ts, ledger_ts))

            # 1. Historical work order and dirty file older than ledger_mtime -> silent {}
            code, res_hist = run_cli(
                "stop-hook",
                "--input-json",
                json.dumps(
                    {
                        "conversationId": "fb-1",
                        "cwd": str(ws_dir),
                        "artifactDirectoryPath": str(tmp_path / "fb-art-1"),
                        "lastUserInput": "查询架构状态",
                        "terminationReason": "NO_TOOL_CALL",
                    }
                ),
            )
            self.assertEqual(code, 0)
            self.assertEqual(res_hist, {})

            # 2. Tracked file deleted AFTER ledger_mtime -> parent dir mtime > ledger_mtime -> continue
            f_del.unlink()
            os.utime(ws_dir / "sub", (ledger_ts + 30.0, ledger_ts + 30.0))
            code, res_del = run_cli(
                "stop-hook",
                "--input-json",
                json.dumps(
                    {
                        "conversationId": "fb-2",
                        "cwd": str(ws_dir),
                        "artifactDirectoryPath": str(tmp_path / "fb-art-2"),
                        "lastUserInput": "清理废弃模块",
                        "terminationReason": "NO_TOOL_CALL",
                    }
                ),
            )
            self.assertEqual(code, 0)
            self.assertEqual(res_del.get("decision"), "continue")

            # Advance ledger past the deletion -> silent again
            ledger_ts_2 = ledger_ts + 100.0
            os.utime(ledger, (ledger_ts_2, ledger_ts_2))
            code, res_after_eval = run_cli(
                "stop-hook",
                "--input-json",
                json.dumps(
                    {
                        "conversationId": "fb-3",
                        "cwd": str(ws_dir),
                        "artifactDirectoryPath": str(tmp_path / "fb-art-3"),
                        "lastUserInput": "继续问答",
                        "terminationReason": "NO_TOOL_CALL",
                    }
                ),
            )
            self.assertEqual(code, 0)
            self.assertEqual(res_after_eval, {})

            # 3. Fresh work order newer than ledger -> continue
            wo_new = wo_dir / "WO-NEW.json"
            wo_new.write_text("{}", encoding="utf-8")
            os.utime(wo_new, (ledger_ts_2 + 20.0, ledger_ts_2 + 20.0))
            code, res_new_wo = run_cli(
                "stop-hook",
                "--input-json",
                json.dumps(
                    {
                        "conversationId": "fb-4",
                        "cwd": str(ws_dir),
                        "artifactDirectoryPath": str(tmp_path / "fb-art-4"),
                        "lastUserInput": "新工单变更",
                        "terminationReason": "NO_TOOL_CALL",
                    }
                ),
            )
            self.assertEqual(code, 0)
            self.assertEqual(res_new_wo.get("decision"), "continue")

    def test_lint_enforces_three_layer_subagent_tool_boundaries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sandbox = Path(tmp) / "SOGF-sandbox"
            sandbox.mkdir()
            for rel in ("AGENTS.md", "plugin.json", "skills", "docs"):
                if (REPO_ROOT / rel).exists():
                    (sandbox / rel).symlink_to(REPO_ROOT / rel)
            shutil.copytree(REPO_ROOT / "agents", sandbox / "agents")

            orch_md = sandbox / "agents" / "sogf-orchestrator.md"
            orch_toml = sandbox / "agents" / "codex" / "sogf-orchestrator.toml"
            maker_md = sandbox / "agents" / "sogf-maker.md"
            maker_toml = sandbox / "agents" / "codex" / "sogf-maker.toml"

            orig_orch_md = orch_md.read_text(encoding="utf-8")
            orig_orch_toml = orch_toml.read_text(encoding="utf-8")
            orig_maker_md = maker_md.read_text(encoding="utf-8")
            orig_maker_toml = maker_toml.read_text(encoding="utf-8")

            # 1. Coordinator `sogf-orchestrator` MAY enable invoke_subagent, manage_subagents, send_message & subagent_tools = true
            orch_md.write_text(
                orig_orch_md.replace(
                    "tools: [",
                    "tools: [invoke_subagent, manage_subagents, send_message, ",
                    1,
                ),
                encoding="utf-8",
            )
            if "subagent_tools" not in orig_orch_toml:
                orch_toml.write_text(
                    'subagent_tools = true\n' + orig_orch_toml, encoding="utf-8"
                )
            code, ok_orch = run_cli("lint", "--root", str(sandbox))
            self.assertEqual(code, 0, msg=f"Unexpected lint failure: {ok_orch}")

            # 2. `define_subagent` is forbidden even on `sogf-orchestrator`
            orch_md.write_text(
                orig_orch_md.replace("tools: [", "tools: [define_subagent, ", 1),
                encoding="utf-8",
            )
            code, bad_def = run_cli("lint", "--root", str(sandbox))
            self.assertEqual(code, 1)
            self.assertTrue(
                any("define_subagent" in issue for issue in bad_def.get("issues", []))
            )
            orch_md.write_text(orig_orch_md, encoding="utf-8")

            # 3. Leaf role `sogf-maker.md` granting `invoke_subagent` is rejected
            maker_md.write_text(
                orig_maker_md.replace("tools: [", "tools: [invoke_subagent, ", 1),
                encoding="utf-8",
            )
            code, bad_leaf_md = run_cli("lint", "--root", str(sandbox))
            self.assertEqual(code, 1)
            self.assertTrue(
                any("sogf-maker" in issue and "invoke_subagent" in issue for issue in bad_leaf_md.get("issues", []))
            )
            maker_md.write_text(orig_maker_md, encoding="utf-8")

            # 4. Leaf role `sogf-maker.toml` setting `subagent_tools = true` or `can_spawn_subagents = true` is rejected
            for toml_flag in ("subagent_tools = true", "can_spawn_subagents = true"):
                maker_toml.write_text(
                    f"{toml_flag}\n{orig_maker_toml}", encoding="utf-8"
                )
                code, bad_leaf_toml = run_cli("lint", "--root", str(sandbox))
                self.assertEqual(code, 1)
                self.assertTrue(
                    any("sogf-maker" in issue for issue in bad_leaf_toml.get("issues", []))
                )
            maker_toml.write_text(orig_maker_toml, encoding="utf-8")

    def test_three_layer_dispatch_occams_razor_and_parent_scope_chain(self) -> None:
        # 1. Occam's Razor: standard Tier 3 defaults to <= 2 layers unless --federated, --max-layers 3, or extreme complexity
        code, std_t3 = run_cli(
            "dispatch",
            "--title",
            "3-module web feature",
            "--coupling",
            "2",
            "--pollution",
            "3",
            "--blast-radius",
            "3",
            "--parallelism",
            "3",
        )
        self.assertEqual(code, 0)
        self.assertEqual(std_t3["tier"], "map-reduce-swarm")
        self.assertEqual(std_t3["max_layers_ceiling"], 3)
        self.assertEqual(std_t3["recommended_max_layers"], 2)
        self.assertFalse(std_t3["federated_sub_orchestrator_enabled"])
        self.assertIn("Default to <= 2 layers", std_t3["layer_policy"])

        # Explicit --federated opens Layer 3
        code, fed_t3 = run_cli(
            "dispatch",
            "--title",
            "Federated cross-domain migration",
            "--coupling",
            "2",
            "--pollution",
            "3",
            "--blast-radius",
            "3",
            "--parallelism",
            "4",
            "--federated",
        )
        self.assertEqual(code, 0)
        self.assertEqual(fed_t3["recommended_max_layers"], 3)
        self.assertTrue(fed_t3["federated_sub_orchestrator_enabled"])

        # Extreme complexity (parallelism=5, pollution>=4, blast_radius>=4, coupling<=2) auto-opens Layer 3
        code, ext_t3 = run_cli(
            "dispatch",
            "--title",
            "5-subsystem high-risk platform cutover",
            "--coupling",
            "2",
            "--pollution",
            "4",
            "--blast-radius",
            "4",
            "--parallelism",
            "5",
        )
        self.assertEqual(code, 0)
        self.assertEqual(ext_t3["recommended_max_layers"], 3)
        self.assertTrue(ext_t3["federated_sub_orchestrator_enabled"])

        # 2. Layer 4+ and contradictory bounds exit with code 2
        for bad_flags in [
            ["--layer", "0"],
            ["--layer", "4"],
            ["--max-layers", "4"],
            ["--max-layers", "-1"],
            ["--layer", "3", "--max-layers", "2"],
            ["--federated", "--max-layers", "2"],
        ]:
            code, err = run_cli(
                "dispatch",
                "--title",
                "Invalid layer bounds",
                "--coupling",
                "2",
                "--pollution",
                "3",
                "--blast-radius",
                "3",
                "--parallelism",
                "3",
                *bad_flags,
            )
            self.assertEqual(code, 2, msg=f"Expected exit 2 for {bad_flags}, got {code}: {err}")
            self.assertIn("error", err)

        # 3. Parent -> Child Work Order chain (L1 -> L2 -> L3 allowed; L3 -> L4 & scope escape blocked)
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            wo_l1 = tmp_path / "wo-l1.json"
            wo_l2 = tmp_path / "wo-l2.json"
            wo_l3 = tmp_path / "wo-l3.json"
            wo_l4 = tmp_path / "wo-l4.json"

            code, _ = run_cli(
                "dispatch",
                "--title",
                "L1 Root Mission",
                "--coupling",
                "2",
                "--pollution",
                "4",
                "--blast-radius",
                "4",
                "--parallelism",
                "5",
                "--federated",
                "--allowed-path",
                "services/**",
                "--forbidden-path",
                "services/secrets/**",
                "--emit-work-order",
                str(wo_l1),
            )
            self.assertEqual(code, 0)
            l1_json = json.loads(wo_l1.read_text(encoding="utf-8"))
            self.assertEqual(l1_json["hierarchy"], {"layer": 1, "max_layers": 3, "parent_work_order_id": None})

            # L1 -> L2 subdomain Work Order
            code, _ = run_cli(
                "dispatch",
                "--title",
                "L2 Billing Sub-Orchestrator",
                "--coupling",
                "2",
                "--pollution",
                "3",
                "--blast-radius",
                "3",
                "--parallelism",
                "3",
                "--parent-work-order",
                str(wo_l1),
                "--allowed-path",
                "services/billing/**",
                "--forbidden-path",
                "services/billing/secrets/**",
                "--emit-work-order",
                str(wo_l2),
            )
            self.assertEqual(code, 0)
            l2_json = json.loads(wo_l2.read_text(encoding="utf-8"))
            self.assertEqual(l2_json["hierarchy"]["layer"], 2)
            self.assertEqual(l2_json["hierarchy"]["parent_work_order_id"], "WO-L1")
            self.assertIn("services/secrets/**", l2_json["scope"]["forbidden_paths"])
            self.assertIn("services/billing/secrets/**", l2_json["scope"]["forbidden_paths"])

            # Child allowed-path escaping L2 scope or touching L2 forbidden_paths is rejected (exit 2)
            for illegal_path in ("frontend/**", "services/auth/**", "services/billing/secrets/**"):
                code, esc_err = run_cli(
                    "dispatch",
                    "--title",
                    "Escaping L3 child",
                    "--coupling",
                    "2",
                    "--pollution",
                    "2",
                    "--blast-radius",
                    "3",
                    "--parallelism",
                    "2",
                    "--parent-work-order",
                    str(wo_l2),
                    "--allowed-path",
                    illegal_path,
                )
                self.assertEqual(code, 2, msg=f"Expected rejection for {illegal_path}")
                self.assertIn("error", esc_err)

            # Valid L2 -> L3 leaf Work Order
            code, l3_disp = run_cli(
                "dispatch",
                "--title",
                "L3 Billing Invoice Maker",
                "--coupling",
                "2",
                "--pollution",
                "2",
                "--blast-radius",
                "3",
                "--parallelism",
                "2",
                "--parent-work-order",
                str(wo_l2),
                "--allowed-path",
                "services/billing/invoices/**",
                "--emit-work-order",
                str(wo_l3),
            )
            self.assertEqual(code, 0)
            l3_json = json.loads(wo_l3.read_text(encoding="utf-8"))
            self.assertEqual(l3_json["hierarchy"]["layer"], 3)
            self.assertEqual(l3_json["hierarchy"]["max_layers"], 3)
            self.assertEqual(l3_json["hierarchy"]["parent_work_order_id"], "WO-L2")

            # L3 -> L4 recursion is strictly blocked (exit 2)
            code, l4_err = run_cli(
                "dispatch",
                "--title",
                "Illegal L4 grandchild",
                "--coupling",
                "2",
                "--pollution",
                "2",
                "--blast-radius",
                "2",
                "--parallelism",
                "1",
                "--parent-work-order",
                str(wo_l3),
                "--emit-work-order",
                str(wo_l4),
            )
            self.assertEqual(code, 2)
            self.assertIn("3 layers", l4_err.get("error", ""))
            self.assertFalse(wo_l4.exists())

    def test_verify_handoff_parent_scope_and_three_layer_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            parent_wo = {
                "work_order_id": "WO-L2-BACKEND",
                "tier": "map-reduce-swarm",
                "hierarchy": {"layer": 2, "max_layers": 3, "parent_work_order_id": "WO-L1-ROOT"},
                "raci": {
                    "accountable": "sogf-orchestrator",
                    "responsible": "backend-sub-orchestrator",
                    "verifier": "sogf-checker-1",
                },
                "scope": {
                    "allowed_paths": ["backend/**"],
                    "forbidden_paths": ["backend/secrets/**"],
                },
                "budget": {"max_rework_rounds": 2},
            }
            child_wo = {
                "work_order_id": "WO-L3-API",
                "tier": "sod-cell",
                "hierarchy": {"layer": 3, "max_layers": 3, "parent_work_order_id": "WO-L2-BACKEND"},
                "raci": {
                    "accountable": "backend-sub-orchestrator",
                    "responsible": "backend-developer-1",
                    "verifier": "sogf-checker-1",
                },
                "scope": {
                    "allowed_paths": ["backend/api/**"],
                    "forbidden_paths": ["backend/secrets/**"],
                },
                "budget": {"max_rework_rounds": 2},
            }
            handoff = {
                "work_order_id": "WO-L3-API",
                "maker_id": "backend-developer-1",
                "rework_round": 0,
                "changed_files": ["backend/api/orders.py"],
                "verification_runs": [{"command": "pytest", "exit_code": 0}],
            }

            p_file = tmp_path / "parent.json"
            c_file = tmp_path / "child.json"
            h_file = tmp_path / "handoff.json"
            p_file.write_text(json.dumps(parent_wo), encoding="utf-8")
            c_file.write_text(json.dumps(child_wo), encoding="utf-8")
            h_file.write_text(json.dumps(handoff), encoding="utf-8")

            # 1. Compliant L3 handoff within L2 parent subdomain passes
            code, ok = run_cli(
                "verify-handoff",
                "--work-order",
                str(c_file),
                "--parent-work-order",
                str(p_file),
                "--handoff",
                str(h_file),
            )
            self.assertEqual(code, 0, msg=f"Violations: {ok.get('violations')}")
            self.assertEqual(ok["status"], "APPROVED")

            # 2. Tampered child WO widening scope outside parent allowed_paths is caught
            widened_child = json.loads(json.dumps(child_wo))
            widened_child["scope"]["allowed_paths"] = ["backend/**", "frontend/**"]
            widened_handoff = json.loads(json.dumps(handoff))
            widened_handoff["changed_files"] = ["frontend/App.tsx"]
            c_file.write_text(json.dumps(widened_child), encoding="utf-8")
            h_file.write_text(json.dumps(widened_handoff), encoding="utf-8")

            code, esc = run_cli(
                "verify-handoff",
                "--work-order",
                str(c_file),
                "--parent-work-order",
                str(p_file),
                "--handoff",
                str(h_file),
            )
            self.assertEqual(code, 1)
            self.assertTrue(
                any("Parent scope escape" in v for v in esc.get("violations", []))
            )

            # 3. Tampered child WO dropping parent forbidden_paths triggers ANDON_ESCALATE
            forb_child = json.loads(json.dumps(child_wo))
            forb_child["scope"]["allowed_paths"] = ["backend/**"]
            forb_child["scope"]["forbidden_paths"] = []
            forb_handoff = json.loads(json.dumps(handoff))
            forb_handoff["changed_files"] = ["backend/secrets/prod.key"]
            c_file.write_text(json.dumps(forb_child), encoding="utf-8")
            h_file.write_text(json.dumps(forb_handoff), encoding="utf-8")

            code, forb_res = run_cli(
                "verify-handoff",
                "--work-order",
                str(c_file),
                "--parent-work-order",
                str(p_file),
                "--handoff",
                str(h_file),
            )
            self.assertEqual(code, 1)
            self.assertEqual(forb_res["status"], "ANDON_ESCALATE")
            self.assertTrue(
                any("Parent forbidden path touched" in v for v in forb_res.get("violations", []))
            )

            # 4. Layer 4 Work Order is blocked by 3-layer ceiling gate
            l4_child = json.loads(json.dumps(child_wo))
            l4_child["hierarchy"] = {"layer": 4, "max_layers": 4}
            c_file.write_text(json.dumps(l4_child), encoding="utf-8")
            h_file.write_text(json.dumps(handoff), encoding="utf-8")

            code, l4_res = run_cli(
                "verify-handoff",
                "--work-order",
                str(c_file),
                "--handoff",
                str(h_file),
            )
            self.assertEqual(code, 1)
            self.assertEqual(l4_res["status"], "ANDON_ESCALATE")
            self.assertIn(
                "Hierarchy exceeds SOGF 3-layer ceiling (max_layers <= 3)",
                l4_res.get("violations", []),
            )

    def test_post_eval_and_scorecard_three_layer_telemetry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "layers.jsonl"

            # Out-of-bounds --layers-used exits 2
            for bad_val in ("-1", "4"):
                code, err = run_cli(
                    "post-eval",
                    "--ledger",
                    str(ledger),
                    "--layers-used",
                    bad_val,
                )
                self.assertEqual(code, 2)
                self.assertIn("error", err)

            # 1-layer inferred when no delegated subagents
            code, l1 = run_cli(
                "post-eval",
                "--ledger",
                str(ledger),
                "--work-order-id",
                "WO-L1-MONO",
                "--tier",
                "monolith-jit",
                "--role",
                "primary-agent",
            )
            self.assertEqual(code, 0)
            self.assertEqual(l1["layers_used"], 1)
            self.assertEqual(l1["delegated_subagent_count"], 0)

            # 2-layer inferred for standard specialist delegation
            code, l2 = run_cli(
                "post-eval",
                "--ledger",
                str(ledger),
                "--work-order-id",
                "WO-L2-STD",
                "--tier",
                "sod-cell",
                "--role",
                "primary-orchestrator,backend-developer,sogf-checker",
            )
            self.assertEqual(code, 0)
            self.assertEqual(l2["layers_used"], 2)
            self.assertEqual(l2["delegated_subagent_count"], 2)

            # 3-layer inferred when sub-orchestrator / domain-orchestrator is present
            code, l3_auto = run_cli(
                "post-eval",
                "--ledger",
                str(ledger),
                "--work-order-id",
                "WO-L3-AUTO",
                "--tier",
                "map-reduce-swarm",
                "--role",
                "primary-orchestrator,domain-orchestrator,backend-developer,sogf-checker",
            )
            self.assertEqual(code, 0)
            self.assertEqual(l3_auto["layers_used"], 3)
            self.assertEqual(l3_auto["delegated_subagent_count"], 3)
            self.assertFalse(l3_auto["under_delegated"])

            # Explicit --layers-used 3 counts delegated `sogf-orchestrator` alongside leaf roles
            code, l3_exp = run_cli(
                "post-eval",
                "--ledger",
                str(ledger),
                "--work-order-id",
                "WO-L3-EXPLICIT",
                "--tier",
                "map-reduce-swarm",
                "--layers-used",
                "3",
                "--role",
                "primary-orchestrator,sogf-orchestrator,rust-engineer,sogf-checker",
            )
            self.assertEqual(code, 0)
            self.assertEqual(l3_exp["layers_used"], 3)
            self.assertEqual(l3_exp["delegated_subagent_count"], 3)
            self.assertFalse(l3_exp["under_delegated"])

            # Verify ledger JSONL records carry layers_used and scorecard agrees 0 under-delegated WOs
            persisted = [
                json.loads(line)
                for line in ledger.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            l3_records = [
                r for r in persisted if r["work_order_id"].startswith("WO-L3-EXPLICIT:")
            ]
            self.assertEqual(len(l3_records), 4)
            self.assertTrue(all(r.get("layers_used") == 3 for r in l3_records))

            code, sc = run_cli("scorecard", "--ledger", str(ledger), "--root", str(REPO_ROOT))
            self.assertEqual(code, 0)
            self.assertEqual(sc["multi_agent_leverage"]["under_delegated_work_orders"], 0)

    def test_adversarial_path_traversal_dotfile_overlap_and_transcript_alias(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)

            parent_wo = {
                "work_order_id": "WO-DOM-A-PARENT",
                "tier": "map-reduce-swarm",
                "hierarchy": {"layer": 2, "max_layers": 3, "parent_work_order_id": "WO-ROOT"},
                "raci": {
                    "accountable": "sogf-orchestrator",
                    "responsible": "sub-orchestrator-a",
                    "verifier": "sogf-checker-1",
                },
                "scope": {
                    "allowed_paths": ["src/domain_a/**"],
                    "forbidden_paths": ["src/domain_a/secrets/*.pem"],
                },
                "budget": {"max_rework_rounds": 2},
            }
            child_wo = {
                "work_order_id": "WO-DOM-A-CHILD",
                "tier": "sod-cell",
                "hierarchy": {"layer": 3, "max_layers": 3, "parent_work_order_id": "WO-DOM-A-PARENT"},
                "raci": {
                    "accountable": "sub-orchestrator-a",
                    "responsible": "backend-developer-1",
                    "verifier": "sogf-checker-1",
                },
                "scope": {
                    "allowed_paths": ["src/domain_a/**"],
                    "forbidden_paths": ["src/domain_a/secrets/*.pem"],
                },
                "budget": {"max_rework_rounds": 2},
            }
            p_file = tmp_path / "parent.json"
            c_file = tmp_path / "child.json"
            h_file = tmp_path / "handoff.json"
            p_file.write_text(json.dumps(parent_wo), encoding="utf-8")
            c_file.write_text(json.dumps(child_wo), encoding="utf-8")

            def verify_files(files: list[str], extra_args: list[str] | None = None) -> tuple[int, dict]:
                h_file.write_text(
                    json.dumps(
                        {
                            "work_order_id": "WO-DOM-A-CHILD",
                            "maker_id": "backend-developer-1",
                            "rework_round": 0,
                            "changed_files": files,
                            "verification_runs": [{"command": "pytest", "exit_code": 0}],
                        }
                    ),
                    encoding="utf-8",
                )
                return run_cli(
                    "verify-handoff",
                    "--work-order",
                    str(c_file),
                    "--parent-work-order",
                    str(p_file),
                    "--handoff",
                    str(h_file),
                    *(extra_args or []),
                )

            # 1. Sibling traversal `src/domain_a/../domain_b/hack.py` rejected by verify-handoff --parent-work-order
            code, res_trav = verify_files(["src/domain_a/../domain_b/hack.py"])
            self.assertEqual(code, 1)
            self.assertNotEqual(res_trav["status"], "APPROVED")
            self.assertGreaterEqual(len(res_trav["violations"]), 1)

            # 2. Forbidden-secret bypass via `..`, `./`, and `//` triggers ANDON_ESCALATE
            for sneaky_secret in (
                "src/domain_a/safe/../secrets/key.pem",
                "src/domain_a/./secrets/key.pem",
                "src/domain_a//secrets/key.pem",
            ):
                code, res_sec = verify_files([sneaky_secret])
                self.assertEqual(code, 1, msg=f"Failed to block {sneaky_secret}")
                self.assertEqual(res_sec["status"], "ANDON_ESCALATE")

            # 3. Root-escaping `../../`, absolute `/...`, and backslash `..\\` paths trigger ANDON_ESCALATE
            for escaping_path in (
                "../../src/domain_a/evil.py",
                "/src/domain_a/foo.py",
                "..\\evil.py",
            ):
                code, res_esc = verify_files([escaping_path])
                self.assertEqual(code, 1, msg=f"Failed to block {escaping_path}")
                self.assertEqual(res_esc["status"], "ANDON_ESCALATE")

            # Repo symlink escaping outside repo_root is also blocked
            repo_dir = tmp_path / "repo"
            (repo_dir / "src" / "domain_a").mkdir(parents=True)
            outside_file = tmp_path / "outside_secret.txt"
            outside_file.write_text("external\n", encoding="utf-8")
            (repo_dir / "src" / "domain_a" / "link.py").symlink_to(outside_file)
            code, res_sym = verify_files(
                ["src/domain_a/link.py"], extra_args=["--repo", str(repo_dir)]
            )
            self.assertEqual(code, 1)
            self.assertEqual(res_sym["status"], "ANDON_ESCALATE")

            # 4. dispatch --parent-work-order rejects traversal, root-escape, and wildcard forbidden overlap (exit 2)
            for bad_child_glob in (
                "src/domain_a/../domain_b/**",
                "../../src/domain_a/**",
                "/src/domain_a/**",
                "src\\domain_a\\**",
                "src/domain_a/secrets/**",
            ):
                code, disp_err = run_cli(
                    "dispatch",
                    "--title",
                    "Adversarial child dispatch",
                    "--coupling",
                    "2",
                    "--pollution",
                    "2",
                    "--blast-radius",
                    "3",
                    "--parallelism",
                    "2",
                    "--parent-work-order",
                    str(p_file),
                    "--allowed-path",
                    bad_child_glob,
                )
                self.assertEqual(
                    code, 2, msg=f"Expected exit 2 for {bad_child_glob}, got {code}: {disp_err}"
                )
                self.assertIn("error", disp_err)

            # Disjoint safe subdirectory under src/domain_a/** succeeds
            code, disp_ok = run_cli(
                "dispatch",
                "--title",
                "Clean child dispatch",
                "--coupling",
                "2",
                "--pollution",
                "2",
                "--blast-radius",
                "3",
                "--parallelism",
                "2",
                "--parent-work-order",
                str(p_file),
                "--allowed-path",
                "src/domain_a/handlers/**",
            )
            self.assertEqual(code, 0, msg=f"Unexpected rejection: {disp_ok}")

            # 5. Dotfile regression: `.env*` & `.github/workflows/**` must NOT block `environment.py` or `github/workflows/notes.md`
            dot_wo_file = tmp_path / "dot-wo.json"
            dot_handoff_file = tmp_path / "dot-handoff.json"
            dot_wo_file.write_text(
                json.dumps(
                    {
                        "work_order_id": "WO-DOTFILE",
                        "tier": "sod-cell",
                        "raci": {
                            "accountable": "sogf-orchestrator",
                            "responsible": "backend-developer-1",
                            "verifier": "sogf-checker-1",
                        },
                        "scope": {
                            "allowed_paths": ["**"],
                            "forbidden_paths": [".github/workflows/**", ".env*"],
                        },
                        "budget": {"max_rework_rounds": 2},
                    }
                ),
                encoding="utf-8",
            )
            dot_handoff_file.write_text(
                json.dumps(
                    {
                        "work_order_id": "WO-DOTFILE",
                        "maker_id": "backend-developer-1",
                        "rework_round": 0,
                        "changed_files": ["environment.py", "github/workflows/notes.md"],
                        "verification_runs": [{"command": "pytest", "exit_code": 0}],
                    }
                ),
                encoding="utf-8",
            )
            code, dot_ok = run_cli(
                "verify-handoff",
                "--work-order",
                str(dot_wo_file),
                "--handoff",
                str(dot_handoff_file),
            )
            self.assertEqual(code, 0, msg=f"Dotfile false positive: {dot_ok}")
            self.assertEqual(dot_ok["status"], "APPROVED")

            for real_dotfile in (".env", ".env.local", ".github/workflows/ci.yml"):
                dot_handoff_file.write_text(
                    json.dumps(
                        {
                            "work_order_id": "WO-DOTFILE",
                            "maker_id": "backend-developer-1",
                            "rework_round": 0,
                            "changed_files": [real_dotfile],
                            "verification_runs": [{"command": "pytest", "exit_code": 0}],
                        }
                    ),
                    encoding="utf-8",
                )
                code, dot_blocked = run_cli(
                    "verify-handoff",
                    "--work-order",
                    str(dot_wo_file),
                    "--handoff",
                    str(dot_handoff_file),
                )
                self.assertEqual(code, 1, msg=f"Failed to block dotfile {real_dotfile}")
                self.assertEqual(dot_blocked["status"], "ANDON_ESCALATE")

            # 6. `transcript_path` snake_case alias works identically to `transcriptPath`
            ws_alias = tmp_path / "ws-alias"
            (ws_alias / ".sogf" / "work-orders").mkdir(parents=True)
            old_wo = ws_alias / ".sogf" / "work-orders" / "WO-OLD.json"
            old_wo.write_text("{}", encoding="utf-8")
            os.utime(old_wo, (1798750000.0, 1798750000.0))

            qa_tp = tmp_path / "snake_qa.jsonl"
            qa_tp.write_text(
                "\n".join(
                    [
                        json.dumps(
                            {
                                "type": "USER_INPUT",
                                "created_at": "2026-12-31T03:00:00Z",
                                "content": "Read-only check via snake_case transcript_path",
                            }
                        ),
                        json.dumps(
                            {
                                "type": "PLANNER_RESPONSE",
                                "created_at": "2026-12-31T03:00:01Z",
                                "tool_calls": [{"name": "read_file", "args": {"Path": "README.md"}}],
                            }
                        ),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            code, snake_qa_res = run_cli(
                "stop-hook",
                "--input-json",
                json.dumps(
                    {
                        "conversationId": "snake-qa",
                        "transcript_path": str(qa_tp),
                        "cwd": str(ws_alias),
                        "artifactDirectoryPath": str(tmp_path / "art-snake-qa"),
                        "lastUserInput": "Read-only check via snake_case transcript_path",
                        "terminationReason": "NO_TOOL_CALL",
                    }
                ),
            )
            self.assertEqual(code, 0)
            self.assertEqual(snake_qa_res, {})

            mut_tp = tmp_path / "snake_mut.jsonl"
            mut_tp.write_text(
                "\n".join(
                    [
                        json.dumps(
                            {
                                "type": "USER_INPUT",
                                "created_at": "2026-12-31T03:01:00Z",
                                "content": "Mutate via snake_case transcript_path",
                            }
                        ),
                        json.dumps(
                            {
                                "type": "PLANNER_RESPONSE",
                                "created_at": "2026-12-31T03:01:02Z",
                                "tool_calls": [{"name": "write_file", "args": {"Path": "x.py"}}],
                            }
                        ),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            code, snake_mut_res = run_cli(
                "stop-hook",
                "--input-json",
                json.dumps(
                    {
                        "conversationId": "snake-mut",
                        "transcript_path": str(mut_tp),
                        "cwd": str(ws_alias),
                        "artifactDirectoryPath": str(tmp_path / "art-snake-mut"),
                        "lastUserInput": "Mutate via snake_case transcript_path",
                        "terminationReason": "NO_TOOL_CALL",
                    }
                ),
            )
            self.assertEqual(code, 0)
            self.assertEqual(snake_mut_res.get("decision"), "continue")


if __name__ == "__main__":
    unittest.main()
