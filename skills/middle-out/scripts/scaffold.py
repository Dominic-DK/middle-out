#!/usr/bin/env python3
"""Scaffold or re-seal a middle-out collision research run workspace (Python 3.9+ stdlib only)."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_middle_out import SCOPE_THRESHOLDS, compile_gate_plan

LENS_DEFAULTS = {
    "L1": {
        "name": "Product Positioning & Launch",
        "topology": "bridge",
        "format": "threads_4p",
        "left_label": "Left Ledger — Builder & Product Truth",
        "right_label": "Right Reality — Target Irony & Alternatives",
        "left_cats": ["ORIGIN_SPARK", "METRIC", "SCAR", "CONSTRAINT", "MECHANISM"],
        "right_cats": ["DAILY_IRONY", "ALT_FAILURE", "HIDDEN_ANXIETY", "VERNACULAR"],
    },
    "L2": {
        "name": "Multi-Entity Cast, Roast & Panel",
        "topology": "symmetric_n",
        "format": "stage_script",
        "left_label": "Left Ledger — Set-Conditioned Entity Facts",
        "right_label": "Right Reality — Stage Dynamics & Tension",
        "left_cats": ["METRIC", "TRAJECTORY", "CONTROVERSY", "RELATION", "PERSONA_MEME", "PHYSICAL_TRAIT"],
        "right_cats": ["STAGE_DYNAMICS", "AUDIENCE_TENSION", "ROLE_ASYMMETRY"],
    },
    "L3": {
        "name": "Internal Proposal & Executive Pitch",
        "topology": "bridge",
        "format": "exec_brief",
        "left_label": "Left Ledger — Pilot Proof & Guardrails",
        "right_label": "Right Reality — Decision KPIs & Objections",
        "left_cats": ["PILOT_METRIC", "UNIT_ECONOMICS", "SAFETY_GUARD", "TRADEOFF"],
        "right_cats": ["DECISION_KPI", "STATUS_QUO_COST", "OBJECTION", "ORG_CONSTRAINT"],
    },
    "L4": {
        "name": "Comparative Strategy & Build-vs-Buy",
        "topology": "bridge",
        "format": "exec_brief",
        "left_label": "Left Ledger — Real Workload & Ceilings",
        "right_label": "Right Reality — Vendor Audit & Traps",
        "left_cats": ["WORKLOAD_REALITY", "BOTTLENECK_DATA", "OPS_CEILING", "MUST_KEEP"],
        "right_cats": ["VENDOR_REALITY", "DOC_CODE_GAP", "LICENSE_TRAP", "FAILURE_CASE"],
    },
    "L5": {
        "name": "Myth-Busting Essay & Keynote",
        "topology": "bridge",
        "format": "essay_outline",
        "left_label": "Left Ledger — First-Hand Trail & Mistakes",
        "right_label": "Right Reality — Conventional Myths & Fatigue",
        "left_cats": ["TURNING_POINT", "MISTAKE_LOG", "MEASURED_DELTA", "ARTIFACT_DETAIL"],
        "right_cats": ["CONVENTIONAL_MYTH", "SILENT_FATIGUE", "SHIFTING_TIDE"],
    },
}

FORMAT_BUDGETS = {
    "threads_4p": {"hook_min_chars": 60, "hook_max_chars": 420, "block_max_chars": 500},
    "cold_email": {"hook_min_chars": 60, "hook_max_chars": 420, "block_max_chars": 1100},
    "exec_brief": {"hook_min_chars": 70, "hook_max_chars": 460, "block_max_chars": 900},
    "stage_script": {"hook_min_chars": 80, "hook_max_chars": 520, "block_max_chars": 1400},
    "essay_outline": {"hook_min_chars": 70, "hook_max_chars": 480, "block_max_chars": 1200},
    "freeform": {"hook_min_chars": 50, "hook_max_chars": 600, "block_max_chars": 2000},
}


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", text.strip().lower()).strip("-")
    return slug or "middle-out-run"


def write_json(path: Path, data: dict, force: bool) -> None:
    if path.exists() and not force:
        return
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def reseal_hinge(run_dir: Path) -> None:
    hinge_path = run_dir / "hinge.json"
    hinge = json.loads(hinge_path.read_text(encoding="utf-8"))
    plan = compile_gate_plan(hinge)
    hinge["gate_plan"] = plan
    hinge_path.write_text(json.dumps(hinge, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"RESEAL_OK: {hinge_path} (lens={hinge.get('lens')}, scope={hinge.get('scope')}, "
        f"gates={plan['gate_count']}, seal={plan['seal_sha256'][:12]})"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Scaffold or re-seal a middle-out run workspace.")
    ap.add_argument("run_dir", help="Target directory for this run")
    ap.add_argument("--lens", choices=sorted(LENS_DEFAULTS.keys()), help="Domain lens (L1..L5)")
    ap.add_argument("--scope", choices=sorted(SCOPE_THRESHOLDS.keys()), default="standard", help="Run scope tier")
    ap.add_argument("--title", default="Untitled Middle-Out Run", help="Run title")
    ap.add_argument("--topology", choices=["bridge", "symmetric_n"], default="", help="Override default topology")
    ap.add_argument("--format", dest="fmt", choices=sorted(FORMAT_BUDGETS.keys()), default="", help="Override format preset")
    ap.add_argument("--include-atlas", action="store_true", help="Include F04_OFFLINE_ATLAS even in micro scope")
    ap.add_argument("--re-seal", action="store_true", help="Recompute and seal gate_plan on an existing hinge.json")
    ap.add_argument("--force", action="store_true", help="Overwrite existing template files")
    args = ap.parse_args()

    run_dir = Path(args.run_dir).resolve()
    if args.re_seal:
        reseal_hinge(run_dir)
        return

    if not args.lens:
        ap.error("--lens is required unless --re-seal is specified")

    meta = LENS_DEFAULTS[args.lens]
    topology = args.topology or meta["topology"]
    fmt = args.fmt or meta["format"]
    include_atlas = True if args.include_atlas else SCOPE_THRESHOLDS[args.scope]["default_include_atlas"]

    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "raw_scouts").mkdir(exist_ok=True)

    entities = []
    if topology == "symmetric_n":
        entities = [
            {"id": "entity_a", "name": "Entity A", "role": "Host / Moderator", "disambiguation_hint": "Field or channel"},
            {"id": "entity_b", "name": "Entity B", "role": "Panelist / Guest", "disambiguation_hint": "Field or channel"},
        ]

    hinge = {
        "run_id": slugify(run_dir.name),
        "title": args.title,
        "lens": args.lens,
        "lens_name": meta["name"],
        "scope": args.scope,
        "topology": topology,
        "format_preset": fmt,
        "include_atlas": include_atlas,
        "hinge_statement": "TODO: Define the exact center hinge (product, proposal, cast event, decision, or thesis).",
        "objective": "TODO: Define what must shift in the audience or room after collision.",
        "left_label": meta["left_label"],
        "right_label": meta["right_label"],
        "entities": entities,
        "copy_budget": FORMAT_BUDGETS[fmt],
        "cutoff_date": "",
        "forbid_terms": [],
        "redact_terms": [],
    }
    hinge["gate_plan"] = compile_gate_plan(hinge)

    write_json(run_dir / "hinge.json", hinge, args.force)
    write_json(run_dir / "left_ledger.json", {"side": "left", "allowed_categories": meta["left_cats"], "atoms": []}, args.force)
    write_json(run_dir / "right_reality.json", {"side": "right", "allowed_categories": meta["right_cats"], "atoms": []}, args.force)
    write_json(run_dir / "collisions.json", {"collision_axes": [], "triggers": []}, args.force)

    draft_path = run_dir / "draft.md"
    if not draft_path.exists() or args.force:
        draft_path.write_text(
            f"# {args.title}\n\n"
            "## [1/3] Beat 1\n"
            "> triggers: T01\n\n"
            "TODO: Draft grounded surface copy after collisions pass verify_middle_out.py.\n",
            encoding="utf-8",
        )

    plan = hinge["gate_plan"]
    print(
        f"SCAFFOLD_OK: {run_dir} (lens={args.lens}, scope={args.scope}, topology={topology}, "
        f"format={fmt}, sealed_gates={plan['gate_count']})"
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"SCAFFOLD_ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
