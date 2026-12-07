#!/usr/bin/env python3
"""Unit test suite for middle-out Dynamic Sealed Gate Engine, scaffolder, atlas renderer, and live examples."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "skills" / "middle-out" / "scripts"
EXAMPLES_DIR = ROOT / "examples"

sys.path.insert(0, str(SCRIPTS_DIR))
import verify_middle_out as vmo  # noqa: E402
import render_atlas as ra  # noqa: E402


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


class TestDynamicGateProfiles(unittest.TestCase):
    def test_gate_counts_scale_with_lens_scope_and_features(self):
        # L4 + micro + exec_brief (atlas off) -> 7 gates
        h_l4_micro = {
            "lens": "L4", "scope": "micro", "topology": "bridge", "format_preset": "exec_brief",
            "include_atlas": False, "cutoff_date": "", "forbid_terms": [], "redact_terms": [],
        }
        p1 = vmo.compile_gate_plan(h_l4_micro)
        self.assertEqual(p1["gate_count"], 7)
        self.assertNotIn("S01_COLLISION_AXES", p1["active_gates"])
        self.assertIn("D_L4_PRIMARY_GAP_AUDIT", p1["active_gates"])

        # L1 + standard + threads_4p -> 10 gates
        h_l1_std = {
            "lens": "L1", "scope": "standard", "topology": "bridge", "format_preset": "threads_4p",
            "cutoff_date": "", "forbid_terms": [], "redact_terms": [],
        }
        p2 = vmo.compile_gate_plan(h_l1_std)
        self.assertEqual(p2["gate_count"], 10)
        self.assertIn("D_L1_THREAD_LINK_HYGIENE", p2["active_gates"])
        self.assertIn("S01_COLLISION_AXES", p2["active_gates"])

        # L2 + standard + cutoff_date -> 10 gates
        h_l2_cutoff = {
            "lens": "L2", "scope": "standard", "topology": "symmetric_n", "format_preset": "stage_script",
            "cutoff_date": "2025-06-01", "forbid_terms": [], "redact_terms": [],
        }
        p3 = vmo.compile_gate_plan(h_l2_cutoff)
        self.assertEqual(p3["gate_count"], 10)
        self.assertIn("F01_TEMPORAL_ISOLATION", p3["active_gates"])
        self.assertIn("D_L2_ENTITY_BALANCE", p3["active_gates"])

        # L3 + deep + redact_terms -> 11 gates
        h_l3_deep = {
            "lens": "L3", "scope": "deep", "topology": "bridge", "format_preset": "exec_brief",
            "cutoff_date": "", "forbid_terms": [], "redact_terms": ["InternalCodeName"],
        }
        p4 = vmo.compile_gate_plan(h_l3_deep)
        self.assertEqual(p4["gate_count"], 11)
        self.assertIn("D_L3_OBJECTION_COVERAGE", p4["active_gates"])
        self.assertIn("D_L3_HONEST_TRADEOFF", p4["active_gates"])
        self.assertIn("F02_REDACTION_GUARD", p4["active_gates"])

    def test_seal_detects_post_hoc_gate_or_constraint_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "run"
            shutil.copytree(EXAMPLES_DIR / "01-uv-vs-pip-micro", dst)
            hinge_path = dst / "hinge.json"
            hinge = json.loads(hinge_path.read_text(encoding="utf-8"))
            # Tamper 1: drop a gate from active_gates
            hinge["gate_plan"]["active_gates"] = hinge["gate_plan"]["active_gates"][:-1]
            write_json(hinge_path, hinge)
            rep = vmo.verify_run(dst)
            self.assertEqual(rep["result"], "FAIL")
            self.assertTrue(any("E_GATE_SEAL_MISMATCH" in e for e in rep["errors"]))

            # Tamper 2: relax copy_budget without re-sealing
            shutil.rmtree(dst)
            shutil.copytree(EXAMPLES_DIR / "01-uv-vs-pip-micro", dst)
            hinge = json.loads(hinge_path.read_text(encoding="utf-8"))
            hinge["copy_budget"]["block_max_chars"] = 99999
            write_json(hinge_path, hinge)
            rep2 = vmo.verify_run(dst)
            self.assertEqual(rep2["result"], "FAIL")
            self.assertTrue(any("E_GATE_SEAL_MISMATCH" in e for e in rep2["errors"]))


class TestLiveExamplesPass(unittest.TestCase):
    def test_all_four_live_examples_pass_with_distinct_gate_counts(self):
        expected_counts = {
            "01-uv-vs-pip-micro": 8,
            "02-git-worktree-threads": 10,
            "03-oss-creators-roast": 9,
            "04-sqlite-wal-essay-micro": 7,
        }
        for name, expected_k in expected_counts.items():
            run_dir = EXAMPLES_DIR / name
            rep = vmo.verify_run(run_dir)
            self.assertEqual(rep["result"], "PASS", f"{name} failed: {rep['errors']}")
            self.assertEqual(rep["profile"]["active_gate_count"], expected_k)


class TestScaffoldAndNegativeViolations(unittest.TestCase):
    def test_scaffold_creates_expected_files_and_valid_seal(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "fresh_run"
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "scaffold.py"), str(target), "--lens", "L3", "--scope", "micro", "--title", "RFC Test"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            hinge = json.loads((target / "hinge.json").read_text(encoding="utf-8"))
            self.assertEqual(hinge["gate_plan"]["seal_sha256"], vmo.compile_gate_plan(hinge)["seal_sha256"])
            self.assertTrue((target / "raw_scouts").is_dir())

    def _copy_and_mutate(self, src_name: str, mutator):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "mut"
            shutil.copytree(EXAMPLES_DIR / src_name, dst)
            mutator(dst)
            return vmo.verify_run(dst)

    def test_rejects_spec_dump_and_empty_empathy(self):
        def make_spec_dump(d: Path):
            col = json.loads((d / "collisions.json").read_text(encoding="utf-8"))
            col["triggers"][0]["right_ids"] = []
            write_json(d / "collisions.json", col)

        rep1 = self._copy_and_mutate("01-uv-vs-pip-micro", make_spec_dump)
        self.assertEqual(rep1["result"], "FAIL")
        self.assertTrue(any("E_SPEC_DUMP" in e for e in rep1["errors"]))

        def make_empty_empathy(d: Path):
            col = json.loads((d / "collisions.json").read_text(encoding="utf-8"))
            col["triggers"][0]["left_ids"] = []
            write_json(d / "collisions.json", col)

        rep2 = self._copy_and_mutate("01-uv-vs-pip-micro", make_empty_empathy)
        self.assertEqual(rep2["result"], "FAIL")
        self.assertTrue(any("E_EMPTY_EMPATHY" in e for e in rep2["errors"]))

    def test_rejects_one_dimensional_symmetric_attack(self):
        def make_1d(d: Path):
            col = json.loads((d / "collisions.json").read_text(encoding="utf-8"))
            col["triggers"][0]["left_ids"] = ["L01", "L02"]  # both linus only
            write_json(d / "collisions.json", col)

        rep = self._copy_and_mutate("03-oss-creators-roast", make_1d)
        self.assertEqual(rep["result"], "FAIL")
        self.assertTrue(any("E_ONE_DIMENSIONAL" in e for e in rep["errors"]))

    def test_rejects_early_thread_link_in_L1(self):
        def add_early_link(d: Path):
            txt = (d / "draft.md").read_text(encoding="utf-8")
            txt = txt.replace("기본 내장 명령어입니다.", "기본 내장 명령어입니다. https://example.com/early")
            (d / "draft.md").write_text(txt, encoding="utf-8")

        rep = self._copy_and_mutate("02-git-worktree-threads", add_early_link)
        self.assertEqual(rep["result"], "FAIL")
        self.assertTrue(any("E_EARLY_LINK" in e for e in rep["errors"]))

    def test_rejects_unanswered_objection_in_L3(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "l3_run"
            d.mkdir()
            hinge = {
                "run_id": "l3", "title": "Proposal", "lens": "L3", "scope": "micro",
                "topology": "bridge", "format_preset": "exec_brief", "include_atlas": False,
                "hinge_statement": "Adopt deterministic CI gate", "objective": "Cut flaky CI hours",
                "copy_budget": {"hook_min_chars": 40, "hook_max_chars": 400, "block_max_chars": 900},
                "cutoff_date": "", "forbid_terms": [], "redact_terms": [], "entities": [],
            }
            hinge["gate_plan"] = vmo.compile_gate_plan(hinge)
            write_json(d / "hinge.json", hinge)
            write_json(d / "left_ledger.json", {"atoms": [
                {"atom_id": "L01", "category": "PILOT_METRIC", "title": "A", "fact": "Cut runtime 40%", "confidence": "med", "source_ref": "log"},
                {"atom_id": "L02", "category": "SAFETY_GUARD", "title": "B", "fact": "Deterministic check", "confidence": "med", "source_ref": "log"},
                {"atom_id": "L03", "category": "TRADEOFF", "title": "C", "fact": "Narrower visual scope", "confidence": "med", "source_ref": "log"},
            ]})
            write_json(d / "right_reality.json", {"atoms": [
                {"atom_id": "R01", "category": "STATUS_QUO_COST", "title": "A", "fact": "Flaky reruns waste hours", "confidence": "med", "source_ref": "ci"},
                {"atom_id": "R02", "category": "OBJECTION", "title": "B", "fact": "What if UI breaks silently?", "confidence": "med", "source_ref": "review"},
                {"atom_id": "R03", "category": "DECISION_KPI", "title": "C", "fact": "Weekly release velocity", "confidence": "med", "source_ref": "okr"},
            ]})
            # Notice R02 (OBJECTION) is never cited in triggers!
            write_json(d / "collisions.json", {"collision_axes": [], "triggers": [
                {"trigger_id": "T01", "mechanism": "C01_SCALE_IRONY", "left_ids": ["L01"], "right_ids": ["R01"], "collision_logic": "c", "usable_hook": "A" * 60},
                {"trigger_id": "T02", "mechanism": "C03_JUJITSU_FLIP", "left_ids": ["L02"], "right_ids": ["R03"], "collision_logic": "c", "usable_hook": "B" * 60},
                {"trigger_id": "T03", "mechanism": "C07_COUNTER_MYTH", "left_ids": ["L03"], "right_ids": ["R01"], "collision_logic": "c", "usable_hook": "C" * 60},
            ]})
            (d / "draft.md").write_text("# RFC\n\n## [1/1] Brief\nShort brief body.\n", encoding="utf-8")
            rep = vmo.verify_run(d)
            self.assertEqual(rep["result"], "FAIL")
            self.assertTrue(any("E_UNANSWERED_OBJECTION" in e for e in rep["errors"]))

    def test_rejects_shallow_comparison_in_L4_and_no_mistake_in_L5(self):
        def strip_gap(d: Path):
            r = json.loads((d / "right_reality.json").read_text(encoding="utf-8"))
            for a in r["atoms"]:
                a["category"] = "VENDOR_REALITY"
            write_json(d / "right_reality.json", r)

        rep4 = self._copy_and_mutate("01-uv-vs-pip-micro", strip_gap)
        self.assertEqual(rep4["result"], "FAIL")
        self.assertTrue(any("E_SHALLOW_COMPARISON" in e for e in rep4["errors"]))

        def strip_mistake(d: Path):
            l = json.loads((d / "left_ledger.json").read_text(encoding="utf-8"))
            for a in l["atoms"]:
                if a["category"] == "MISTAKE_LOG":
                    a["category"] = "ARTIFACT_DETAIL"
            write_json(d / "left_ledger.json", l)

        rep5 = self._copy_and_mutate("04-sqlite-wal-essay-micro", strip_mistake)
        self.assertEqual(rep5["result"], "FAIL")
        self.assertTrue(any("E_NO_SELF_SCAR" in e for e in rep5["errors"]))

    def test_temporal_isolation_redaction_slop_budget_and_external_atlas(self):
        # Temporal leak + same-month no false positive
        def add_cutoff_leak(d: Path):
            h = json.loads((d / "hinge.json").read_text(encoding="utf-8"))
            h["cutoff_date"] = "2025-06"
            h["gate_plan"] = vmo.compile_gate_plan(h)
            write_json(d / "hinge.json", h)
            # draft.md mentions 2026-07-01
            (d / "draft.md").write_text((d / "draft.md").read_text(encoding="utf-8") + "\n2026-07-01 update\n", encoding="utf-8")

        rep_t = self._copy_and_mutate("04-sqlite-wal-essay-micro", add_cutoff_leak)
        self.assertEqual(rep_t["result"], "FAIL")
        self.assertTrue(any("TEMPORAL_LEAK" in e for e in rep_t["errors"]))

        # Redaction leak inside draft
        def add_redact_leak(d: Path):
            h = json.loads((d / "hinge.json").read_text(encoding="utf-8"))
            h["redact_terms"] = ["SQLITE_BUSY_SNAPSHOT"]
            h["gate_plan"] = vmo.compile_gate_plan(h)
            write_json(d / "hinge.json", h)

        rep_r = self._copy_and_mutate("04-sqlite-wal-essay-micro", add_redact_leak)
        self.assertEqual(rep_r["result"], "FAIL")
        self.assertTrue(any("LEAKAGE" in e for e in rep_r["errors"]))

        # AI slop detection
        def add_slop(d: Path):
            (d / "draft.md").write_text((d / "draft.md").read_text(encoding="utf-8") + "\n흥미로운 대목은 판도를 바꿀 게임 체인저다.\n", encoding="utf-8")

        rep_s = self._copy_and_mutate("04-sqlite-wal-essay-micro", add_slop)
        self.assertEqual(rep_s["result"], "FAIL")
        self.assertTrue(any("E_AI_SLOP" in e for e in rep_s["errors"]))

        # Budget overflow detection
        def overflow_budget(d: Path):
            txt = (d / "draft.md").read_text(encoding="utf-8")
            (d / "draft.md").write_text(txt + ("가" * 1300) + "\n", encoding="utf-8")

        rep_b = self._copy_and_mutate("04-sqlite-wal-essay-micro", overflow_budget)
        self.assertEqual(rep_b["result"], "FAIL")
        self.assertTrue(any("E_BUDGET_OVERFLOW" in e for e in rep_b["errors"]))

        # External CDN inside atlas.html blocked
        def inject_cdn(d: Path):
            ra.render_atlas(d)
            html_txt = (d / "atlas.html").read_text(encoding="utf-8")
            (d / "atlas.html").write_text(html_txt.replace("</head>", '<script src="https://cdn.example.com/x.js"></script></head>'), encoding="utf-8")

        rep_a = self._copy_and_mutate("01-uv-vs-pip-micro", inject_cdn)
        self.assertEqual(rep_a["result"], "FAIL")
        self.assertTrue(any("E_ATLAS_EXTERNAL" in e for e in rep_a["errors"]))


if __name__ == "__main__":
    unittest.main()
