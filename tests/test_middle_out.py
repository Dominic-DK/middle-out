#!/usr/bin/env python3
"""Unit test suite for middle-out v2.0 Dynamic Sealed Gate Engine, category-typed events, scaffolder, atlas renderer, and live examples."""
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
    def test_gate_counts_and_allowed_events_scale_across_L1_to_L6(self):
        # L4 + micro + exec_brief (atlas off) -> 7 gates
        h_l4_micro = {
            "lens": "L4", "scope": "micro", "topology": "bridge", "format_preset": "exec_brief",
            "include_atlas": False, "cutoff_date": "", "forbid_terms": [], "redact_terms": [],
        }
        p1 = vmo.compile_gate_plan(h_l4_micro)
        self.assertEqual(p1["gate_count"], 7)
        self.assertEqual(p1["event_domain"], "comparative_audit")
        self.assertNotIn("RICOCHET_JAB", p1["allowed_event_types"])
        self.assertNotIn("S01_COLLISION_AXES", p1["active_gates"])
        self.assertIn("D_L4_PRIMARY_GAP_AUDIT", p1["active_gates"])

        # L1 + standard + threads_4p -> 10 gates
        h_l1_std = {
            "lens": "L1", "scope": "standard", "topology": "bridge", "format_preset": "threads_4p",
            "cutoff_date": "", "forbid_terms": [], "redact_terms": [],
        }
        p2 = vmo.compile_gate_plan(h_l1_std)
        self.assertEqual(p2["gate_count"], 10)
        self.assertEqual(p2["event_domain"], "positioning")
        self.assertIn("D_L1_THREAD_LINK_HYGIENE", p2["active_gates"])
        self.assertIn("S01_COLLISION_AXES", p2["active_gates"])

        # L2 + standard + dialogue_script -> 10 gates (non-roast dialogue)
        h_l2_std = {
            "lens": "L2", "scope": "standard", "topology": "bridge", "format_preset": "dialogue_script",
            "entities": [{"id": "a"}, {"id": "b"}],
            "cutoff_date": "", "forbid_terms": [], "redact_terms": [],
        }
        p3 = vmo.compile_gate_plan(h_l2_std)
        self.assertEqual(p3["gate_count"], 10)
        self.assertEqual(p3["event_domain"], "dialogue_inquiry")
        self.assertIn("PERSPECTIVE_SPLIT", p3["allowed_event_types"])
        self.assertNotIn("RICOCHET_JAB", p3["allowed_event_types"])
        self.assertIn("D_L2_PERSPECTIVE_AND_INQUIRY", p3["active_gates"])
        self.assertIn("D_L2_DIALOGUE_BALANCE", p3["active_gates"])

        # L6 + standard + cutoff_date -> 10 gates (opt-in roast isolated to L6)
        h_l6_cutoff = {
            "lens": "L6", "scope": "standard", "topology": "symmetric_n", "format_preset": "stage_script",
            "cutoff_date": "2025-06-01", "forbid_terms": [], "redact_terms": [],
        }
        p4 = vmo.compile_gate_plan(h_l6_cutoff)
        self.assertEqual(p4["gate_count"], 10)
        self.assertEqual(p4["event_domain"], "roast_stage")
        self.assertIn("RICOCHET_JAB", p4["allowed_event_types"])
        self.assertIn("F01_TEMPORAL_ISOLATION", p4["active_gates"])
        self.assertIn("D_L6_ENTITY_BALANCE", p4["active_gates"])

        # L3 + deep + redact_terms -> 11 gates
        h_l3_deep = {
            "lens": "L3", "scope": "deep", "topology": "bridge", "format_preset": "exec_brief",
            "cutoff_date": "", "forbid_terms": [], "redact_terms": ["InternalCodeName"],
        }
        p5 = vmo.compile_gate_plan(h_l3_deep)
        self.assertEqual(p5["gate_count"], 11)
        self.assertIn("D_L3_OBJECTION_COVERAGE", p5["active_gates"])
        self.assertIn("D_L3_HONEST_TRADEOFF", p5["active_gates"])
        self.assertIn("F02_REDACTION_GUARD", p5["active_gates"])

    def test_seal_detects_post_hoc_gate_budget_or_event_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "run"
            shutil.copytree(EXAMPLES_DIR / "01-uv-vs-pip-micro", dst)
            hinge_path = dst / "hinge.json"

            # Tamper 1: drop a gate from active_gates
            hinge = json.loads(hinge_path.read_text(encoding="utf-8"))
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

            # Tamper 3: inject foreign event type into sealed gate_plan.allowed_event_types
            shutil.rmtree(dst)
            shutil.copytree(EXAMPLES_DIR / "01-uv-vs-pip-micro", dst)
            hinge = json.loads(hinge_path.read_text(encoding="utf-8"))
            hinge["gate_plan"]["allowed_event_types"].append("RICOCHET_JAB")
            write_json(hinge_path, hinge)
            rep3 = vmo.verify_run(dst)
            self.assertEqual(rep3["result"], "FAIL")
            self.assertTrue(any("E_GATE_SEAL_MISMATCH" in e for e in rep3["errors"]))


class TestLiveExamplesPass(unittest.TestCase):
    def test_all_five_live_examples_pass_with_distinct_gate_counts(self):
        expected_counts = {
            "01-uv-vs-pip-micro": (8, "comparative_audit"),
            "02-git-worktree-threads": (10, "positioning"),
            "03-etag-caching-dialogue": (10, "dialogue_inquiry"),
            "04-sqlite-wal-essay-micro": (7, "narrative_thesis"),
            "05-oss-creators-roast": (9, "roast_stage"),
        }
        for name, (expected_k, expected_domain) in expected_counts.items():
            run_dir = EXAMPLES_DIR / name
            rep = vmo.verify_run(run_dir)
            self.assertEqual(rep["result"], "PASS", f"{name} failed: {rep['errors']}")
            self.assertEqual(rep["profile"]["active_gate_count"], expected_k)
            self.assertEqual(rep["profile"]["event_domain"], expected_domain)


class TestCategoryEventsAndDialogueGates(unittest.TestCase):
    def _copy_and_mutate(self, src_name: str, mutator):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "mut"
            shutil.copytree(EXAMPLES_DIR / src_name, dst)
            mutator(dst)
            return vmo.verify_run(dst)

    def test_rejects_roast_event_injected_into_dialogue_or_strategy(self):
        def inject_roast_event(d: Path):
            col = json.loads((d / "collisions.json").read_text(encoding="utf-8"))
            col["events"][0]["event_type"] = "RICOCHET_JAB"
            write_json(d / "collisions.json", col)

        rep_l2 = self._copy_and_mutate("03-etag-caching-dialogue", inject_roast_event)
        self.assertEqual(rep_l2["result"], "FAIL")
        self.assertTrue(any("E_WRONG_CATEGORY_EVENT" in e for e in rep_l2["errors"]))

        rep_l4 = self._copy_and_mutate("01-uv-vs-pip-micro", inject_roast_event)
        self.assertEqual(rep_l4["result"], "FAIL")
        self.assertTrue(any("E_WRONG_CATEGORY_EVENT" in e for e in rep_l4["errors"]))

    def test_rejects_legacy_triggers_key(self):
        def make_legacy(d: Path):
            col = json.loads((d / "collisions.json").read_text(encoding="utf-8"))
            col["triggers"] = col.pop("events")
            write_json(d / "collisions.json", col)

        rep = self._copy_and_mutate("01-uv-vs-pip-micro", make_legacy)
        self.assertEqual(rep["result"], "FAIL")
        self.assertTrue(any("E_LEGACY_TRIGGERS_KEY" in e for e in rep["errors"]))

    def test_l2_dialogue_rejects_monologue_zero_questions_and_fabricated_experience(self):
        # 1. Monologue imbalance (>70% one speaker)
        def make_imbalance(d: Path):
            txt = (d / "draft.md").read_text(encoding="utf-8")
            txt = txt.replace("[jimin]:", "[hyunwoo]:")
            # Leave one tiny jimin turn with a question so only imbalance triggers
            txt += "\n[jimin]: 맞나요?\n"
            (d / "draft.md").write_text(txt, encoding="utf-8")

        rep_imb = self._copy_and_mutate("03-etag-caching-dialogue", make_imbalance)
        self.assertEqual(rep_imb["result"], "FAIL")
        self.assertTrue(any("E_L2_SPEAKER_IMBALANCE" in e for e in rep_imb["errors"]))

        # 2. Explainer asks 0 questions
        def strip_explainer_questions(d: Path):
            lines = (d / "draft.md").read_text(encoding="utf-8").splitlines()
            out = [ln.replace("?", ".") if ln.startswith("[hyunwoo]:") else ln for ln in lines]
            (d / "draft.md").write_text("\n".join(out) + "\n", encoding="utf-8")

        rep_q = self._copy_and_mutate("03-etag-caching-dialogue", strip_explainer_questions)
        self.assertEqual(rep_q["result"], "FAIL")
        self.assertTrue(any("E_L2_NO_SPEAKER_QUESTION" in e for e in rep_q["errors"]))

        # 3. Fabricated 1st-person personal experience blocked (while opinion stays allowed)
        def add_fake_experience(d: Path):
            txt = (d / "draft.md").read_text(encoding="utf-8")
            txt = txt.replace("많은 개발자가 이름 그대로", "저도 직접 써 봤는데 많은 개발자가 이름 그대로")
            (d / "draft.md").write_text(txt, encoding="utf-8")

        rep_fp = self._copy_and_mutate("03-etag-caching-dialogue", add_fake_experience)
        self.assertEqual(rep_fp["result"], "FAIL")
        self.assertTrue(any("E_L2_FABRICATED_EXPERIENCE" in e for e in rep_fp["errors"]))

    def test_rejects_unmapped_or_dangling_draft_events(self):
        def break_draft_ref(d: Path):
            txt = (d / "draft.md").read_text(encoding="utf-8").replace("> events: E01", "> events: E99")
            (d / "draft.md").write_text(txt, encoding="utf-8")

        rep = self._copy_and_mutate("01-uv-vs-pip-micro", break_draft_ref)
        self.assertEqual(rep["result"], "FAIL")
        self.assertTrue(any("E_DANGLING_DRAFT_EVENT" in e for e in rep["errors"]))


class TestScaffoldAndNegativeViolations(unittest.TestCase):
    def test_scaffold_creates_category_typed_collisions_and_valid_seal(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "fresh_dialogue"
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "scaffold.py"), str(target), "--lens", "L2", "--scope", "standard", "--title", "Podcast Test"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            hinge = json.loads((target / "hinge.json").read_text(encoding="utf-8"))
            col = json.loads((target / "collisions.json").read_text(encoding="utf-8"))
            self.assertEqual(hinge["gate_plan"]["seal_sha256"], vmo.compile_gate_plan(hinge)["seal_sha256"])
            self.assertEqual(col["event_domain"], "dialogue_inquiry")
            self.assertIn("PERSPECTIVE_SPLIT", col["allowed_event_types"])
            self.assertIn("events", col)
            self.assertNotIn("triggers", col)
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
            col["events"][0]["right_ids"] = []
            write_json(d / "collisions.json", col)

        rep1 = self._copy_and_mutate("01-uv-vs-pip-micro", make_spec_dump)
        self.assertEqual(rep1["result"], "FAIL")
        self.assertTrue(any("E_SPEC_DUMP" in e for e in rep1["errors"]))

        def make_empty_empathy(d: Path):
            col = json.loads((d / "collisions.json").read_text(encoding="utf-8"))
            col["events"][0]["left_ids"] = []
            write_json(d / "collisions.json", col)

        rep2 = self._copy_and_mutate("01-uv-vs-pip-micro", make_empty_empathy)
        self.assertEqual(rep2["result"], "FAIL")
        self.assertTrue(any("E_EMPTY_EMPATHY" in e for e in rep2["errors"]))

    def test_rejects_one_dimensional_symmetric_attack_in_L6(self):
        def make_1d(d: Path):
            col = json.loads((d / "collisions.json").read_text(encoding="utf-8"))
            col["events"][0]["left_ids"] = ["L01", "L02"]  # both linus only
            write_json(d / "collisions.json", col)

        rep = self._copy_and_mutate("05-oss-creators-roast", make_1d)
        self.assertEqual(rep["result"], "FAIL")
        self.assertTrue(any("E_ONE_DIMENSIONAL" in e for e in rep["errors"]))

    def test_rejects_early_thread_link_in_L1(self):
        def add_early_link(d: Path):
            txt = (d / "draft.md").read_text(encoding="utf-8")
            txt = txt.replace("기본 내장된 명령어입니다.", "기본 내장된 명령어입니다. https://example.com/early")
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
                "copy_budget": {"beat_min_chars": 40, "beat_max_chars": 400, "block_max_chars": 900},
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
            write_json(d / "collisions.json", {"collision_axes": [], "events": [
                {"event_id": "E01", "event_type": "STATUS_QUO_COST_OPEN", "join_operator": "J01_PROPORTION_CONTRAST", "left_ids": ["L01"], "right_ids": ["R01"], "collision_logic": "c", "emitted_beat": "A" * 60},
                {"event_id": "E02", "event_type": "GUARDRAIL_ASSURANCE", "join_operator": "J03_BOUNDARY_REFRAME", "left_ids": ["L02"], "right_ids": ["R03"], "collision_logic": "c", "emitted_beat": "B" * 60},
                {"event_id": "E03", "event_type": "EXPLICIT_TRADEOFF", "join_operator": "J06_ASSUMPTION_INVERSION", "left_ids": ["L03"], "right_ids": ["R01"], "collision_logic": "c", "emitted_beat": "C" * 60},
            ]})
            (d / "draft.md").write_text("# RFC\n\n## [1/1] Brief\n> events: E01, E02, E03\n\nShort brief body.\n", encoding="utf-8")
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
        def add_cutoff_leak(d: Path):
            h = json.loads((d / "hinge.json").read_text(encoding="utf-8"))
            h["cutoff_date"] = "2025-06"
            h["gate_plan"] = vmo.compile_gate_plan(h)
            write_json(d / "hinge.json", h)
            (d / "draft.md").write_text((d / "draft.md").read_text(encoding="utf-8") + "\n2026-07-01 update\n", encoding="utf-8")

        rep_t = self._copy_and_mutate("04-sqlite-wal-essay-micro", add_cutoff_leak)
        self.assertEqual(rep_t["result"], "FAIL")
        self.assertTrue(any("TEMPORAL_LEAK" in e for e in rep_t["errors"]))

        def add_redact_leak(d: Path):
            h = json.loads((d / "hinge.json").read_text(encoding="utf-8"))
            h["redact_terms"] = ["SQLITE_BUSY_SNAPSHOT"]
            h["gate_plan"] = vmo.compile_gate_plan(h)
            write_json(d / "hinge.json", h)

        rep_r = self._copy_and_mutate("04-sqlite-wal-essay-micro", add_redact_leak)
        self.assertEqual(rep_r["result"], "FAIL")
        self.assertTrue(any("LEAKAGE" in e for e in rep_r["errors"]))

        def add_slop(d: Path):
            (d / "draft.md").write_text((d / "draft.md").read_text(encoding="utf-8") + "\n흥미로운 대목은 판도를 바꿀 게임 체인저다.\n", encoding="utf-8")

        rep_s = self._copy_and_mutate("04-sqlite-wal-essay-micro", add_slop)
        self.assertEqual(rep_s["result"], "FAIL")
        self.assertTrue(any("E_AI_SLOP" in e for e in rep_s["errors"]))

        def overflow_budget(d: Path):
            txt = (d / "draft.md").read_text(encoding="utf-8")
            (d / "draft.md").write_text(txt + ("가" * 1300) + "\n", encoding="utf-8")

        rep_b = self._copy_and_mutate("04-sqlite-wal-essay-micro", overflow_budget)
        self.assertEqual(rep_b["result"], "FAIL")
        self.assertTrue(any("E_BUDGET_OVERFLOW" in e for e in rep_b["errors"]))

        def inject_cdn(d: Path):
            ra.render_atlas(d)
            html_txt = (d / "atlas.html").read_text(encoding="utf-8")
            (d / "atlas.html").write_text(html_txt.replace("</head>", '<script src="https://cdn.example.com/x.js"></script></head>'), encoding="utf-8")

        rep_a = self._copy_and_mutate("01-uv-vs-pip-micro", inject_cdn)
        self.assertEqual(rep_a["result"], "FAIL")
        self.assertTrue(any("E_ATLAS_EXTERNAL" in e for e in rep_a["errors"]))


if __name__ == "__main__":
    unittest.main()
