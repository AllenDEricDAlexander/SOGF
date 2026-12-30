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
            self.assertTrue(wo_file.is_file())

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


if __name__ == "__main__":
    unittest.main()
