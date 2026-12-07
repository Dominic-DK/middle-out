#!/usr/bin/env python3
"""Scaffold or re-seal a middle-out v2.0 collision research run workspace (Python 3.9+ stdlib only)."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_middle_out import LENS_EVENT_META, LENS_EVENT_TYPES, SCOPE_THRESHOLDS, compile_gate_plan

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
        "name": "Informational Dialogue, Podcast & Analytical Panel",
        "topology": "bridge",
        "format": "dialogue_script",
        "left_label": "Left Ledger — Primary Facts & Mechanisms",
        "right_label": "Right Reality — Listener Questions & Perspective Splits",
        "left_cats": ["PRIMARY_FACT", "MECHANISM_DETAIL", "EMPIRICAL_DELTA", "BOUNDARY_CASE", "HISTORICAL_CONTEXT"],
        "right_cats": ["COMMON_ASSUMPTION", "LISTENER_QUESTION", "INTERPRETIVE_SPLIT", "PRACTICAL_DILEMMA"],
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
        "name": "Investigative Essay, Postmortem & Keynote",
        "topology": "bridge",
        "format": "essay_outline",
        "left_label": "Left Ledger — First-Hand Trail & Mistakes",
        "right_label": "Right Reality — Conventional Myths & Fatigue",
        "left_cats": ["TURNING_POINT", "MISTAKE_LOG", "MEASURED_DELTA", "ARTIFACT_DETAIL"],
        "right_cats": ["CONVENTIONAL_MYTH", "SILENT_FATIGUE", "SHIFTING_TIDE"],
    },
    "L6": {
        "name": "Comedy Roast & Satire Table (Opt-In)",
        "topology": "symmetric_n",
        "format": "stage_script",
        "left_label": "Left Ledger — Set-Conditioned Cast Facts",
        "right_label": "Right Reality — Stage Dynamics & Room Tension",
        "left_cats": ["METRIC", "TRAJECTORY", "CONTROVERSY", "RELATION", "PERSONA_MEME", "PHYSICAL_TRAIT"],
        "right_cats": ["STAGE_DYNAMICS", "AUDIENCE_TENSION", "ROLE_ASYMMETRY"],
    },
}

FORMAT_BUDGETS = {
    "threads_4p": {"beat_min_chars": 60, "beat_max_chars": 420, "block_max_chars": 500},
    "cold_email": {"beat_min_chars": 60, "beat_max_chars": 420, "block_max_chars": 1100},
    "exec_brief": {"beat_min_chars": 70, "beat_max_chars": 460, "block_max_chars": 900},
    "dialogue_script": {"beat_min_chars": 60, "beat_max_chars": 480, "block_max_chars": 1300},
    "stage_script": {"beat_min_chars": 80, "beat_max_chars": 520, "block_max_chars": 1400},
    "essay_outline": {"beat_min_chars": 70, "beat_max_chars": 480, "block_max_chars": 1200},
    "freeform": {"beat_min_chars": 50, "beat_max_chars": 600, "block_max_chars": 2000},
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
    lens = str(hinge.get("lens", "")).strip()
    if lens in LENS_EVENT_META:
        hinge["event_domain"] = LENS_EVENT_META[lens]["event_domain"]
        hinge["event_stream_label"] = LENS_EVENT_META[lens]["event_stream_label"]
    plan = compile_gate_plan(hinge)
    hinge["gate_plan"] = plan
    hinge_path.write_text(json.dumps(hinge, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"RESEAL_OK: {hinge_path} (lens={lens}, event_domain={plan['event_domain']}, "
        f"scope={hinge.get('scope')}, gates={plan['gate_count']}, seal={plan['seal_sha256'][:12]})"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Scaffold or re-seal a middle-out v2.0 run workspace.")
    ap.add_argument("run_dir", help="Target directory for this run")
    ap.add_argument("--lens", choices=sorted(LENS_DEFAULTS.keys()), help="Domain lens (L1..L6)")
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
    ev_meta = LENS_EVENT_META[args.lens]
    allowed_events = sorted(LENS_EVENT_TYPES[args.lens])
    topology = args.topology or meta["topology"]
    fmt = args.fmt or meta["format"]
    include_atlas = True if args.include_atlas else SCOPE_THRESHOLDS[args.scope]["default_include_atlas"]

    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "raw_scouts").mkdir(exist_ok=True)

    entities = []
    if args.lens == "L2" or fmt == "dialogue_script":
        entities = [
            {"id": "host_a", "name": "Host A", "role": "Host / Listener Proxy", "disambiguation_hint": "Drives pacing and listener questions"},
            {"id": "host_b", "name": "Host B", "role": "Explainer / Counterpart", "disambiguation_hint": "Unpacks primary mechanisms and counter-checks"},
        ]
    elif topology == "symmetric_n":
        entities = [
            {"id": "entity_a", "name": "Entity A", "role": "Host / Moderator", "disambiguation_hint": "Field or channel"},
            {"id": "entity_b", "name": "Entity B", "role": "Guest / Panelist", "disambiguation_hint": "Field or channel"},
        ]

    hinge = {
        "run_id": slugify(run_dir.name),
        "title": args.title,
        "lens": args.lens,
        "lens_name": meta["name"],
        "event_domain": ev_meta["event_domain"],
        "event_stream_label": ev_meta["event_stream_label"],
        "scope": args.scope,
        "topology": topology,
        "format_preset": fmt,
        "include_atlas": include_atlas,
        "hinge_statement": "TODO: Define the exact center hinge (product, dialogue tension, proposal, decision, thesis, or cast event).",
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
    write_json(
        run_dir / "collisions.json",
        {
            "event_domain": ev_meta["event_domain"],
            "event_stream_label": ev_meta["event_stream_label"],
            "allowed_event_types": allowed_events,
            "collision_axes": [],
            "events": [],
        },
        args.force,
    )

    draft_path = run_dir / "draft.md"
    if not draft_path.exists() or args.force:
        if fmt == "dialogue_script":
            starter = (
                f"# {args.title}\n\n"
                "## [1/3] Opening — Counterintuitive Hook\n"
                "> events: E01\n\n"
                "[host_a]: TODO: Open with the listener assumption and ask a sharp question?\n"
                "[host_b]: TODO: Ground the mechanism and ask a reciprocal check question?\n"
            )
        else:
            starter = (
                f"# {args.title}\n\n"
                "## [1/3] Beat 1\n"
                "> events: E01\n\n"
                "TODO: Draft grounded surface copy after collisions pass verify_middle_out.py.\n"
            )
        draft_path.write_text(starter, encoding="utf-8")

    plan = hinge["gate_plan"]
    print(
        f"SCAFFOLD_OK: {run_dir} (lens={args.lens}, event_domain={ev_meta['event_domain']}, "
        f"scope={args.scope}, topology={topology}, format={fmt}, sealed_gates={plan['gate_count']})"
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"SCAFFOLD_ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
