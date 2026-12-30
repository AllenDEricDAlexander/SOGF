import json
from pathlib import Path
import subprocess
import sys
import tempfile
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


if __name__ == "__main__":
    unittest.main()
