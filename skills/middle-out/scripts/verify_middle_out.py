#!/usr/bin/env python3
"""Dynamic Sealed Gate Engine for middle-out v2.0 collision research runs (Python 3.9+ stdlib only)."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

LENS_CATEGORIES = {
    "L1": {
        "left": {"ORIGIN_SPARK", "METRIC", "SCAR", "CONSTRAINT", "MECHANISM"},
        "right": {"DAILY_IRONY", "ALT_FAILURE", "HIDDEN_ANXIETY", "VERNACULAR"},
    },
    "L2": {
        "left": {"PRIMARY_FACT", "MECHANISM_DETAIL", "EMPIRICAL_DELTA", "BOUNDARY_CASE", "HISTORICAL_CONTEXT"},
        "right": {"COMMON_ASSUMPTION", "LISTENER_QUESTION", "INTERPRETIVE_SPLIT", "PRACTICAL_DILEMMA"},
    },
    "L3": {
        "left": {"PILOT_METRIC", "UNIT_ECONOMICS", "SAFETY_GUARD", "TRADEOFF"},
        "right": {"DECISION_KPI", "STATUS_QUO_COST", "OBJECTION", "ORG_CONSTRAINT"},
    },
    "L4": {
        "left": {"WORKLOAD_REALITY", "BOTTLENECK_DATA", "OPS_CEILING", "MUST_KEEP"},
        "right": {"VENDOR_REALITY", "DOC_CODE_GAP", "LICENSE_TRAP", "FAILURE_CASE"},
    },
    "L5": {
        "left": {"TURNING_POINT", "MISTAKE_LOG", "MEASURED_DELTA", "ARTIFACT_DETAIL"},
        "right": {"CONVENTIONAL_MYTH", "SILENT_FATIGUE", "SHIFTING_TIDE"},
    },
    "L6": {
        "left": {"METRIC", "TRAJECTORY", "CONTROVERSY", "RELATION", "PERSONA_MEME", "PHYSICAL_TRAIT"},
        "right": {"STAGE_DYNAMICS", "AUDIENCE_TENSION", "ROLE_ASYMMETRY"},
    },
}

LENS_EVENT_TYPES = {
    "L1": {
        "WORKFLOW_GAP_OPEN",
        "WORKAROUND_ELIMINATION",
        "HIDDEN_TRAP_REVEAL",
        "GUARDRAIL_TRUST_BRIDGE",
        "PROOF_ACTION_CALLBACK",
    },
    "L2": {
        "COUNTERINTUITIVE_OPEN",
        "LISTENER_QUESTION_BRIDGE",
        "PERSPECTIVE_SPLIT",
        "CAUSE_MECHANISM_UNPACK",
        "BOUNDARY_CHECK",
        "SYNTHESIS_CALLBACK",
    },
    "L3": {
        "STATUS_QUO_COST_OPEN",
        "OBJECTION_DEFENSE",
        "GUARDRAIL_ASSURANCE",
        "EXPLICIT_TRADEOFF",
        "ROLLBACK_COMMIT_CLOSE",
    },
    "L4": {
        "WORKLOAD_MYTH_CHECK",
        "PRIMARY_GAP_DISQUALIFY",
        "ARCHITECTURE_CONTRAST",
        "CUTLINE_AND_BORROW",
    },
    "L5": {
        "DOGMA_BREAK_OPEN",
        "FAILED_HYPOTHESIS_CONFESSION",
        "COUNTERINTUITIVE_REVERSAL",
        "FULL_CIRCLE_PRINCIPLE",
    },
    "L6": {
        "TABLE_TENSION_OPEN",
        "RICOCHET_JAB",
        "PERSONA_GAP_ROAST",
        "SELF_DEPRECATION_FLIP",
        "CAST_CALLBACK_FINALE",
    },
}

LENS_EVENT_META = {
    "L1": {"event_domain": "positioning", "event_stream_label": "Positioning & Conversion Events"},
    "L2": {"event_domain": "dialogue_inquiry", "event_stream_label": "Dialogue & Inquiry Events"},
    "L3": {"event_domain": "decision_governance", "event_stream_label": "Decision & Defense Events"},
    "L4": {"event_domain": "comparative_audit", "event_stream_label": "Audit & Cutline Events"},
    "L5": {"event_domain": "narrative_thesis", "event_stream_label": "Narrative & Turn Events"},
    "L6": {"event_domain": "roast_stage", "event_stream_label": "Roast Stage Events"},
}

SCOPE_THRESHOLDS = {
    "micro": {
        "min_left_atoms": 3,
        "min_right_atoms": 3,
        "min_left_cats": 2,
        "min_right_cats": 2,
        "min_entity_atoms": 2,
        "min_symmetric_right_atoms": 1,
        "min_events": 3,
        "min_join_operators": 2,
        "min_event_types": 2,
        "min_axes": 0,
        "require_axes": False,
        "default_include_atlas": False,
    },
    "standard": {
        "min_left_atoms": 5,
        "min_right_atoms": 5,
        "min_left_cats": 3,
        "min_right_cats": 3,
        "min_entity_atoms": 3,
        "min_symmetric_right_atoms": 2,
        "min_events": 6,
        "min_join_operators": 3,
        "min_event_types": 3,
        "min_axes": 3,
        "require_axes": True,
        "default_include_atlas": True,
    },
    "deep": {
        "min_left_atoms": 8,
        "min_right_atoms": 8,
        "min_left_cats": 4,
        "min_right_cats": 3,
        "min_entity_atoms": 4,
        "min_symmetric_right_atoms": 3,
        "min_events": 10,
        "min_join_operators": 4,
        "min_event_types": 4,
        "min_axes": 4,
        "require_axes": True,
        "default_include_atlas": True,
    },
}

VALID_TOPOLOGIES = {"bridge", "symmetric_n"}
VALID_SCOPES = set(SCOPE_THRESHOLDS.keys())
VALID_JOIN_OPERATORS = {
    "J01_PROPORTION_CONTRAST",
    "J02_CONSTRAINT_ELIMINATION",
    "J03_BOUNDARY_REFRAME",
    "J04_HIDDEN_CAUSE_LINK",
    "J05_SYMMETRIC_DIVERGENCE",
    "J06_ASSUMPTION_INVERSION",
    "J07_COMPOUND_CALLBACK",
}

BANNED_SLOP_PHRASES = [
    "흥미로운 대목은",
    "변화의 씨앗",
    "판도를 바꿀",
    "판도를 완전히",
    "혁신적인 패러다임",
    "게임 체인저",
    "결이 다르다",
    "무거운 청구서",
    "새로운 지평을 열",
    "당신 탓이 아닙니다",
    "단순한 도구가 아니라",
    "delve into",
    "game-changer",
    "paradigm shift",
    "testament to",
    "in today's fast-paced world",
    "revolutionize the way",
    "unlock the full potential",
    "seamless synergy",
    "not just a tool, but",
]

FABRICATED_EXPERIENCE_PATS = [
    re.compile(r"(?:제가|저도|나도)\s*(?:직접\s*)?(?:써\s*봤|해\s*봤|겪어\s*봤|당해\s*봤|운영해\s*봤|도입해\s*봤)"),
    re.compile(r"\bI\s+(?:personally\s+)?(?:tried|ran into|experienced|deployed)\b", re.IGNORECASE),
]

SPEAKER_LINE_PAT = re.compile(r"^\[([a-zA-Z0-9_-]+)\]:\s*(.+)$")
DATE_PAT = re.compile(r"\b(20[0-9]{2})[-./](0[1-9]|1[0-2])(?:[-./](0[1-9]|[12][0-9]|3[01]))?\b")
KO_DATE_PAT = re.compile(r"(20[0-9]{2})\s*년\s*(1[0-2]|0?[1-9])\s*월(?:\s*([12][0-9]|3[01]|0?[1-9])\s*일)?")
EN_MONTHS = {
    "january": "01", "february": "02", "march": "03", "april": "04",
    "may": "05", "june": "06", "july": "07", "august": "08",
    "september": "09", "october": "10", "november": "11", "december": "12",
}
EN_DATE_PAT = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+(20[0-9]{2})\b",
    re.IGNORECASE,
)
YEAR_ONLY_PAT = re.compile(r"^\s*(20[0-9]{2})\s*$")
HTTP_URL_PAT = re.compile(r"^https?://[^\s/$.?#].[^\s]*$", re.IGNORECASE)
URL_IN_TEXT_PAT = re.compile(r"https?://\S+", re.IGNORECASE)
EXTERNAL_ASSET_PATS = [
    re.compile(r"<(?:script|img|iframe|audio|video|source)[^>]+src=[\"'](?:https?:)?//", re.IGNORECASE),
    re.compile(r"<link[^>]+href=[\"'](?:https?:)?//", re.IGNORECASE),
    re.compile(r"@import\s+url\([\"']?(?:https?:)?//", re.IGNORECASE),
    re.compile(r"url\([\"']?(?:https?:)?//", re.IGNORECASE),
]

INPUT_STAGE_GATES = {"K01_HINGE_AND_SEAL", "K02_PROVENANCE_LOCK", "F01_TEMPORAL_ISOLATION", "F02_REDACTION_GUARD"}
DRAFT_ATLAS_GATES = {"D_L1_THREAD_LINK_HYGIENE", "D_L2_DIALOGUE_BALANCE", "F04_OFFLINE_ATLAS"}


def normalize_cutoff(cutoff_date: str) -> str:
    """Normalize cutoff date to upper bound YYYY-MM-DD so same-month atoms are not false-flagged."""
    c = cutoff_date.strip().replace(".", "-").replace("/", "-")
    if re.fullmatch(r"20[0-9]{2}", c):
        return f"{c}-12-31"
    if re.fullmatch(r"20[0-9]{2}-[0-9]{2}", c):
        return f"{c}-31"
    return c


def compile_gate_plan(hinge: dict) -> dict:
    """Deterministically compile active gate list, sealed category event types, thresholds, and SHA-256 seal."""
    lens = str(hinge.get("lens", "")).strip()
    scope = str(hinge.get("scope", "standard")).strip()
    topology = str(hinge.get("topology", "bridge")).strip()
    fmt = str(hinge.get("format_preset", "freeform")).strip()
    cutoff_date = str(hinge.get("cutoff_date", "") or "").strip()
    forbid_terms = sorted(str(t).strip() for t in (hinge.get("forbid_terms") or []) if str(t).strip())
    redact_terms = sorted(str(t).strip() for t in (hinge.get("redact_terms") or []) if str(t).strip())
    copy_budget = hinge.get("copy_budget", {}) or {}
    allow_fp = bool(hinge.get("allow_first_person_experience", False))
    entity_ids = sorted(
        str(e.get("id")).strip()
        for e in (hinge.get("entities") or [])
        if isinstance(e, dict) and str(e.get("id", "")).strip()
    )

    event_meta = LENS_EVENT_META.get(lens, {"event_domain": "", "event_stream_label": ""})
    event_domain = event_meta["event_domain"]
    allowed_event_types = sorted(LENS_EVENT_TYPES.get(lens, set()))

    thresholds = dict(SCOPE_THRESHOLDS.get(scope, SCOPE_THRESHOLDS["standard"]))
    include_atlas = hinge.get("include_atlas")
    if include_atlas is None:
        include_atlas = thresholds["default_include_atlas"]
    else:
        include_atlas = bool(include_atlas)

    active = [
        "K01_HINGE_AND_SEAL",
        "K02_PROVENANCE_LOCK",
        "K03_MULTI_HOP_JOIN",
        "K04_ANTI_SLOP_VOICE",
    ]
    if thresholds["require_axes"]:
        active.append("S01_COLLISION_AXES")
    active.append("S02_EVENT_AND_JOIN_SPREAD")

    if lens == "L1":
        active.append("D_L1_SCAR_OR_CONSTRAINT")
        if fmt == "threads_4p":
            active.append("D_L1_THREAD_LINK_HYGIENE")
    elif lens == "L2":
        active.append("D_L2_PERSPECTIVE_AND_INQUIRY")
        if fmt == "dialogue_script" or len(entity_ids) >= 2:
            active.append("D_L2_DIALOGUE_BALANCE")
    elif lens == "L3":
        active.append("D_L3_OBJECTION_COVERAGE")
        if scope in ("standard", "deep"):
            active.append("D_L3_HONEST_TRADEOFF")
    elif lens == "L4":
        active.append("D_L4_PRIMARY_GAP_AUDIT")
    elif lens == "L5":
        active.append("D_L5_SELF_MISTAKE")
        if scope in ("standard", "deep"):
            active.append("D_L5_CALLBACK_CLOSURE")

    if lens == "L6" or topology == "symmetric_n":
        active.append("D_L6_ENTITY_BALANCE")

    if cutoff_date:
        active.append("F01_TEMPORAL_ISOLATION")
    if forbid_terms or redact_terms:
        active.append("F02_REDACTION_GUARD")
    if fmt != "freeform":
        active.append("F03_COPY_BUDGET")
    if include_atlas:
        active.append("F04_OFFLINE_ATLAS")

    seal_material = {
        "lens": lens,
        "scope": scope,
        "topology": topology,
        "format_preset": fmt,
        "include_atlas": include_atlas,
        "cutoff_date": cutoff_date,
        "forbid_terms": forbid_terms,
        "redact_terms": redact_terms,
        "copy_budget": copy_budget,
        "allow_first_person_experience": allow_fp,
        "entity_ids": entity_ids,
        "event_domain": event_domain,
        "allowed_event_types": allowed_event_types,
        "active_gates": active,
        "thresholds": thresholds,
    }
    seal_sha256 = hashlib.sha256(
        json.dumps(seal_material, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()

    return {
        "gate_count": len(active),
        "event_domain": event_domain,
        "allowed_event_types": allowed_event_types,
        "active_gates": active,
        "thresholds": thresholds,
        "include_atlas": include_atlas,
        "seal_sha256": seal_sha256,
    }


def load_json(path: Path, label: str, errors: list):
    if not path.exists():
        errors.append(f"[MISSING_FILE] {label} not found: {path.name}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"[INVALID_JSON] {label} parse failed: {exc}")
        return None


def check_terms(text: str, terms: list, label: str, errors: list) -> None:
    low = text.lower()
    for term in terms:
        if not term:
            continue
        if term.lower() in low:
            errors.append(f"[LEAKAGE] Forbidden/redacted term '{term}' found in {label}")


def scan_text_dates(text: str, cutoff_norm: str, label: str, errors: list, check_year_only: bool = False) -> None:
    cutoff_year = int(cutoff_norm[:4]) if re.match(r"^20[0-9]{2}", cutoff_norm) else 9999
    for m in DATE_PAT.finditer(text):
        y, mo, d = m.group(1), m.group(2), m.group(3) or "01"
        found = f"{y}-{mo}-{d}"
        if found > cutoff_norm:
            errors.append(f"[TEMPORAL_LEAK] {label} contains date {found} > cutoff {cutoff_norm}")
    for m in KO_DATE_PAT.finditer(text):
        y, mo, d = m.group(1), f"{int(m.group(2)):02d}", f"{int(m.group(3)):02d}" if m.group(3) else "01"
        found = f"{y}-{mo}-{d}"
        if found > cutoff_norm:
            errors.append(f"[TEMPORAL_LEAK] {label} contains date {found} > cutoff {cutoff_norm}")
    for m in EN_DATE_PAT.finditer(text):
        mo = EN_MONTHS[m.group(1).lower()]
        y = m.group(2)
        found = f"{y}-{mo}-01"
        if found > cutoff_norm:
            errors.append(f"[TEMPORAL_LEAK] {label} contains date {found} > cutoff {cutoff_norm}")
    if check_year_only:
        ym = YEAR_ONLY_PAT.match(text)
        if ym and int(ym.group(1)) > cutoff_year:
            errors.append(f"[TEMPORAL_LEAK] {label} contains year {ym.group(1)} > cutoff year {cutoff_year}")


def check_cutoff_dates_in_atoms(atoms: list, cutoff_norm: str, side_label: str, errors: list) -> None:
    for atom in atoms:
        aid = atom.get("atom_id", "?")
        for field in ("date_or_era", "fact", "title", "source_ref", "metric_or_detail"):
            val = str(atom.get(field, ""))
            scan_text_dates(val, cutoff_norm, f"{side_label}.{aid}.{field}", errors, check_year_only=(field == "date_or_era"))


def check_slop(text: str, label: str, errors: list) -> None:
    low = text.lower()
    for phrase in BANNED_SLOP_PHRASES:
        if phrase.lower() in low:
            errors.append(f"[E_AI_SLOP] Banned AI slop phrase '{phrase}' found in {label}")


def parse_draft_sections_with_refs(draft_text: str) -> tuple:
    """Return (preamble_text, list_of_(heading, body_text, event_refs))."""
    preamble_lines = []
    blocks = []
    cur_heading = None
    cur_lines = []
    cur_refs = []
    block_re = re.compile(r"^##\s+\[\d+/\d+\].*$")
    meta_re = re.compile(r"^>\s*(events|triggers|atoms|meta)\s*:\s*(.*)$", re.IGNORECASE)

    for line in draft_text.splitlines():
        stripped = line.strip()
        if block_re.match(stripped):
            if cur_heading is not None:
                blocks.append((cur_heading, "\n".join(cur_lines).strip(), cur_refs))
            cur_heading = stripped
            cur_lines = []
            cur_refs = []
        elif cur_heading is None:
            if not stripped.startswith("# ") and not meta_re.match(stripped) and not stripped.startswith("<!--"):
                preamble_lines.append(line)
        else:
            m = meta_re.match(stripped)
            if m:
                key = m.group(1).lower()
                if key == "events":
                    refs = [tok.strip() for tok in re.split(r"[,\s]+", m.group(2).strip()) if tok.strip()]
                    cur_refs.extend(refs)
                continue
            if stripped.startswith("<!--"):
                continue
            cur_lines.append(line)
    if cur_heading is not None:
        blocks.append((cur_heading, "\n".join(cur_lines).strip(), cur_refs))
    return "\n".join(preamble_lines).strip(), blocks


def parse_draft_sections(draft_text: str) -> tuple:
    """Backward-friendly helper returning (preamble_text, list_of_(heading, body_text))."""
    preamble, blocks_with_refs = parse_draft_sections_with_refs(draft_text)
    return preamble, [(h, b) for h, b, _ in blocks_with_refs]


def verify_run(run_dir: Path, stage: str = "all", require_atlas: bool = False) -> dict:
    errors = []
    stats = {}

    hinge = load_json(run_dir / "hinge.json", "hinge.json", errors)
    if hinge is None:
        return {
            "result": "FAIL",
            "error_count": len(errors),
            "profile": {},
            "gates": {"K01_HINGE_AND_SEAL": "FAIL"},
            "stats": stats,
            "errors": errors,
        }

    expected_plan = compile_gate_plan(hinge)
    active_gates = list(expected_plan["active_gates"])
    if require_atlas and "F04_OFFLINE_ATLAS" not in active_gates:
        active_gates.append("F04_OFFLINE_ATLAS")
    thresholds = expected_plan["thresholds"]
    gate_status = {g: "DEFERRED" for g in active_gates}

    def should_run(gate_name: str) -> bool:
        if gate_name not in active_gates:
            return False
        if stage == "inputs":
            return gate_name in INPUT_STAGE_GATES
        if stage == "collisions":
            return gate_name not in DRAFT_ATLAS_GATES
        return True

    def mark_gate(gate_name: str, before_err: int) -> None:
        gate_status[gate_name] = "PASS" if len(errors) == before_err else "FAIL"

    lens = str(hinge.get("lens", "")).strip()
    scope = str(hinge.get("scope", "standard")).strip()
    topology = str(hinge.get("topology", "")).strip()
    fmt = str(hinge.get("format_preset", "freeform")).strip()
    copy_budget = hinge.get("copy_budget", {}) or {}
    cutoff_date = str(hinge.get("cutoff_date", "") or "").strip()
    cutoff_norm = normalize_cutoff(cutoff_date) if cutoff_date else ""
    blocked_terms = [t for t in (list(hinge.get("forbid_terms") or []) + list(hinge.get("redact_terms") or [])) if str(t).strip()]
    entities = hinge.get("entities", []) or []
    entity_ids = {e.get("id") for e in entities if isinstance(e, dict) and e.get("id")}
    valid_event_types = LENS_EVENT_TYPES.get(lens, set())

    # K01_HINGE_AND_SEAL
    b = len(errors)
    if lens not in LENS_CATEGORIES:
        errors.append(f"[K01_LENS] Invalid lens '{lens}'; expected {sorted(LENS_CATEGORIES)}")
    if scope not in VALID_SCOPES:
        errors.append(f"[K01_SCOPE] Invalid scope '{scope}'; expected {sorted(VALID_SCOPES)}")
    if topology not in VALID_TOPOLOGIES:
        errors.append(f"[K01_TOPOLOGY] Invalid topology '{topology}'; expected bridge or symmetric_n")
    if not str(hinge.get("title", "")).strip() or not str(hinge.get("hinge_statement", "")).strip():
        errors.append("[K01_HINGE] title and hinge_statement must be non-empty")
    if topology == "symmetric_n" and len(entity_ids) < 2:
        errors.append("[K01_ENTITIES] symmetric_n topology requires at least 2 entities")

    sealed = hinge.get("gate_plan")
    if not isinstance(sealed, dict):
        errors.append("[E_GATE_SEAL_MISMATCH] Missing sealed gate_plan in hinge.json (run scaffold.py --re-seal)")
    else:
        if (
            sealed.get("seal_sha256") != expected_plan["seal_sha256"]
            or sealed.get("active_gates") != expected_plan["active_gates"]
            or sealed.get("allowed_event_types") != expected_plan["allowed_event_types"]
        ):
            errors.append(
                "[E_GATE_SEAL_MISMATCH] Sealed gate_plan does not match hinge constraints "
                f"(expected {expected_plan['gate_count']} gates; seal {expected_plan['seal_sha256'][:12]})"
            )
    mark_gate("K01_HINGE_AND_SEAL", b)

    # K02_PROVENANCE_LOCK
    b = len(errors)
    left_doc = load_json(run_dir / "left_ledger.json", "left_ledger.json", errors)
    right_doc = load_json(run_dir / "right_reality.json", "right_reality.json", errors)
    left_map = {}
    right_map = {}
    left_cats_seen = set()
    right_cats_seen = set()
    per_entity_counts = {eid: 0 for eid in entity_ids}
    valid_left_cats = LENS_CATEGORIES.get(lens, {}).get("left", set())
    valid_right_cats = LENS_CATEGORIES.get(lens, {}).get("right", set())

    def validate_atom_provenance(atom: dict, aid: str, side_tag: str) -> None:
        conf = atom.get("confidence")
        if conf not in ("high", "med"):
            errors.append(f"[K02_{side_tag}_CONF] {aid} confidence must be 'high' or 'med'")
        s_url = str(atom.get("source_url", "") or "").strip()
        s_ref = str(atom.get("source_ref", "") or "").strip()
        if not s_url and not s_ref:
            errors.append(f"[K02_{side_tag}_SRC] {aid} missing source_url/source_ref")
        if s_url and not HTTP_URL_PAT.match(s_url):
            errors.append(f"[K02_INVALID_URL] {aid} has malformed source_url '{s_url}'")
        if conf == "high" and not s_url:
            errors.append(f"[K02_HIGH_REQUIRES_URL] {aid} marked confidence='high' without primary source_url (use 'med' for unlinked notes)")
        if not str(atom.get("fact", "")).strip():
            errors.append(f"[K02_{side_tag}_FACT] {aid} missing fact body")

    if left_doc is not None:
        for atom in left_doc.get("atoms", []):
            aid = atom.get("atom_id", "")
            if not aid or not aid.startswith("L") or aid in left_map:
                errors.append(f"[K02_LEFT_ID] Missing, non-L*, or duplicate left atom_id: '{aid}'")
                continue
            left_map[aid] = atom
            cat = atom.get("category", "")
            if valid_left_cats and cat not in valid_left_cats:
                errors.append(f"[K02_LEFT_CAT] {aid} invalid category '{cat}' for lens {lens}")
            else:
                left_cats_seen.add(cat)
            validate_atom_provenance(atom, aid, "LEFT")
            if topology == "symmetric_n":
                eid = atom.get("entity_id", "")
                if eid not in entity_ids:
                    errors.append(f"[K02_LEFT_ENTITY] {aid} has invalid entity_id '{eid}'")
                else:
                    per_entity_counts[eid] += 1

    if right_doc is not None:
        for atom in right_doc.get("atoms", []):
            aid = atom.get("atom_id", "")
            if not aid or not aid.startswith("R") or aid in right_map:
                errors.append(f"[K02_RIGHT_ID] Missing, non-R*, or duplicate right atom_id: '{aid}'")
                continue
            right_map[aid] = atom
            cat = atom.get("category", "")
            if valid_right_cats and cat not in valid_right_cats:
                errors.append(f"[K02_RIGHT_CAT] {aid} invalid category '{cat}' for lens {lens}")
            else:
                right_cats_seen.add(cat)
            validate_atom_provenance(atom, aid, "RIGHT")

    if topology == "bridge":
        if len(left_map) < thresholds["min_left_atoms"]:
            errors.append(f"[K02_LEFT_MIN] Scope '{scope}' requires >={thresholds['min_left_atoms']} left atoms, got {len(left_map)}")
        if len(left_cats_seen) < thresholds["min_left_cats"]:
            errors.append(f"[K02_LEFT_CATS] Scope '{scope}' requires >={thresholds['min_left_cats']} left categories, got {len(left_cats_seen)}")
        if len(right_map) < thresholds["min_right_atoms"]:
            errors.append(f"[K02_RIGHT_MIN] Scope '{scope}' requires >={thresholds['min_right_atoms']} right atoms, got {len(right_map)}")
        if len(right_cats_seen) < thresholds["min_right_cats"]:
            errors.append(f"[K02_RIGHT_CATS] Scope '{scope}' requires >={thresholds['min_right_cats']} right categories, got {len(right_cats_seen)}")
    elif topology == "symmetric_n":
        if len(left_cats_seen) < thresholds["min_left_cats"]:
            errors.append(f"[K02_LEFT_CATS] Scope '{scope}' requires >={thresholds['min_left_cats']} left categories, got {len(left_cats_seen)}")
        if len(right_map) < thresholds["min_symmetric_right_atoms"]:
            errors.append(
                f"[K02_RIGHT_MIN] Scope '{scope}' symmetric_n requires >={thresholds['min_symmetric_right_atoms']} right atoms, got {len(right_map)}"
            )
    mark_gate("K02_PROVENANCE_LOCK", b)

    # Load downstream artifacts when stage requires them
    collisions_doc = None
    draft_text = None
    atlas_text = None
    if stage in ("collisions", "all"):
        collisions_doc = load_json(run_dir / "collisions.json", "collisions.json", errors)
    if stage == "all":
        draft_path = run_dir / "draft.md"
        if not draft_path.exists():
            errors.append("[MISSING_FILE] draft.md required for stage='all'")
        else:
            draft_text = draft_path.read_text(encoding="utf-8")
        atlas_path = run_dir / "atlas.html"
        if atlas_path.exists():
            atlas_text = atlas_path.read_text(encoding="utf-8")

    # F01_TEMPORAL_ISOLATION
    if should_run("F01_TEMPORAL_ISOLATION"):
        b = len(errors)
        if left_doc is not None:
            check_cutoff_dates_in_atoms(left_doc.get("atoms", []), cutoff_norm, "left_ledger", errors)
        if right_doc is not None:
            check_cutoff_dates_in_atoms(right_doc.get("atoms", []), cutoff_norm, "right_reality", errors)
        if collisions_doc is not None:
            scan_text_dates(json.dumps(collisions_doc, ensure_ascii=False), cutoff_norm, "collisions.json", errors)
        if draft_text is not None:
            scan_text_dates(draft_text, cutoff_norm, "draft.md", errors)
        if atlas_text is not None:
            scan_text_dates(atlas_text, cutoff_norm, "atlas.html", errors)
        mark_gate("F01_TEMPORAL_ISOLATION", b)

    # F02_REDACTION_GUARD
    if should_run("F02_REDACTION_GUARD"):
        b = len(errors)
        safe_hinge_scan = {k: v for k, v in hinge.items() if k not in ("forbid_terms", "redact_terms", "gate_plan")}
        check_terms(json.dumps(safe_hinge_scan, ensure_ascii=False), blocked_terms, "hinge.json", errors)
        if left_doc is not None:
            check_terms(json.dumps(left_doc, ensure_ascii=False), blocked_terms, "left_ledger.json", errors)
        if right_doc is not None:
            check_terms(json.dumps(right_doc, ensure_ascii=False), blocked_terms, "right_reality.json", errors)
        if collisions_doc is not None:
            check_terms(json.dumps(collisions_doc, ensure_ascii=False), blocked_terms, "collisions.json", errors)
        if draft_text is not None:
            check_terms(draft_text, blocked_terms, "draft.md", errors)
        if atlas_text is not None:
            check_terms(atlas_text, blocked_terms, "atlas.html", errors)
        mark_gate("F02_REDACTION_GUARD", b)

    events = []
    if collisions_doc is not None and isinstance(collisions_doc.get("events"), list):
        events = collisions_doc["events"]
    axes = (collisions_doc or {}).get("collision_axes", []) if collisions_doc is not None else []
    axis_ids = {ax.get("axis_id") for ax in axes if ax.get("axis_id")}
    event_ids = []
    event_id_set = set()
    used_left_ids = set()
    used_right_ids = set()
    covered_entities = set()
    event_type_counts = {}
    join_op_counts = {}

    # K03_MULTI_HOP_JOIN (includes Category-Typed Event Emission + Draft-Event Traceability)
    if should_run("K03_MULTI_HOP_JOIN"):
        b = len(errors)
        if collisions_doc is None:
            errors.append("[K03_MISSING] collisions.json required for K03_MULTI_HOP_JOIN")
        else:
            if "triggers" in collisions_doc and "events" not in collisions_doc:
                errors.append(
                    "[E_LEGACY_TRIGGERS_KEY] collisions.json uses deprecated roast 'triggers'; emit category-typed 'events'"
                )
            elif not isinstance(collisions_doc.get("events"), list):
                errors.append("[K03_EVENTS_LIST] collisions.json must contain an 'events' list")

            declared_allowed = collisions_doc.get("allowed_event_types")
            if declared_allowed is not None:
                if not isinstance(declared_allowed, list):
                    errors.append("[K03_ALLOWED_EVENTS] collisions.json allowed_event_types must be a list")
                else:
                    foreign_declared = [et for et in declared_allowed if valid_event_types and et not in valid_event_types]
                    if foreign_declared:
                        errors.append(
                            f"[E_WRONG_CATEGORY_EVENT] collisions.json allowed_event_types contains foreign types for lens {lens}: {foreign_declared}"
                        )

            for ax in axes:
                axid = ax.get("axis_id", "?")
                for lid in (ax.get("left_ids") or []):
                    if lid not in left_map:
                        errors.append(f"[E_DANGLING_REF] Axis {axid} unknown left_id '{lid}'")
                for rid in (ax.get("right_ids") or []):
                    if rid not in right_map:
                        errors.append(f"[E_DANGLING_REF] Axis {axid} unknown right_id '{rid}'")

            seen_eids = set()
            for ev in events:
                eid = str(ev.get("event_id", "")).strip()
                if not eid or not eid.startswith("E") or eid in seen_eids:
                    errors.append(f"[K03_ID] Missing, non-E*, or duplicate event_id: '{eid}'")
                    continue
                seen_eids.add(eid)
                event_ids.append(eid)
                event_id_set.add(eid)

                etype = str(ev.get("event_type", "")).strip()
                if not etype or (valid_event_types and etype not in valid_event_types):
                    errors.append(
                        f"[E_WRONG_CATEGORY_EVENT] {eid} event_type '{etype}' is not valid for lens {lens}; "
                        f"allowed: {sorted(valid_event_types)}"
                    )
                else:
                    event_type_counts[etype] = event_type_counts.get(etype, 0) + 1

                l_ids = list(ev.get("left_ids", []) or [])
                r_ids = list(ev.get("right_ids", []) or [])
                for lid in l_ids:
                    if lid not in left_map:
                        errors.append(f"[E_DANGLING_REF] {eid} references unknown left atom '{lid}'")
                    else:
                        used_left_ids.add(lid)
                for rid in r_ids:
                    if rid not in right_map:
                        errors.append(f"[E_DANGLING_REF] {eid} references unknown right atom '{rid}'")
                    else:
                        used_right_ids.add(rid)

                if topology == "bridge":
                    if len(l_ids) >= 1 and len(r_ids) == 0:
                        errors.append(f"[E_SPEC_DUMP] {eid} cites only Left atoms ({l_ids}) with zero Right atoms")
                    elif len(r_ids) >= 1 and len(l_ids) == 0:
                        errors.append(f"[E_EMPTY_EMPATHY] {eid} cites only Right atoms ({r_ids}) with zero Left atoms")
                    elif len(l_ids) == 0 and len(r_ids) == 0:
                        errors.append(f"[E_UNGROUNDED] {eid} cites neither Left nor Right atoms")
                elif topology == "symmetric_n":
                    joined_ents = {left_map[lid].get("entity_id") for lid in l_ids if lid in left_map and left_map[lid].get("entity_id")}
                    covered_entities.update(joined_ents)
                    if len(l_ids) + len(r_ids) < 2 or len(joined_ents) < 2:
                        errors.append(
                            f"[E_ONE_DIMENSIONAL] {eid} covers only {sorted(joined_ents)} across {l_ids}; requires >=2 distinct entities"
                        )

                beat_text = str(ev.get("emitted_beat", "")).strip()
                if not str(ev.get("collision_logic", "")).strip() or not beat_text:
                    errors.append(f"[K03_BODY] {eid} missing collision_logic or emitted_beat")
                if ev.get("axis_id") and axis_ids and ev["axis_id"] not in axis_ids:
                    errors.append(f"[K03_AXIS_REF] {eid} references unknown axis_id '{ev['axis_id']}'")

            if topology == "symmetric_n" and right_map and not used_right_ids:
                errors.append("[K03_UNUSED_STAGE_CONTEXT] symmetric_n events must bind at least 1 Right context atom")

            if stage == "all" and fmt != "freeform" and draft_text is not None:
                _, draft_blocks_refs = parse_draft_sections_with_refs(draft_text)
                for heading, _, refs in draft_blocks_refs:
                    if not refs:
                        errors.append(f"[E_UNMAPPED_DRAFT_BLOCK] draft.md block '{heading}' missing '> events: E...' traceability line")
                    else:
                        for ref in refs:
                            if ref not in event_id_set:
                                errors.append(f"[E_DANGLING_DRAFT_EVENT] draft.md block '{heading}' references unknown event_id '{ref}'")
        mark_gate("K03_MULTI_HOP_JOIN", b)

    # K04_ANTI_SLOP_VOICE
    if should_run("K04_ANTI_SLOP_VOICE"):
        b = len(errors)
        check_slop(str(hinge.get("hinge_statement", "")), "hinge.hinge_statement", errors)
        if collisions_doc is None:
            errors.append("[K04_MISSING] collisions.json required for voice scan")
        else:
            for ax in axes:
                check_slop(str(ax.get("summary", "")), f"axis.{ax.get('axis_id', '?')}.summary", errors)
            for ev in events:
                eid = ev.get("event_id", "?")
                check_slop(str(ev.get("collision_logic", "")), f"event.{eid}.collision_logic", errors)
                check_slop(str(ev.get("emitted_beat", "")), f"event.{eid}.emitted_beat", errors)
        if stage == "all" and draft_text is None:
            errors.append("[K04_MISSING_DRAFT] draft.md required for voice scan")
        elif draft_text is not None:
            check_slop(draft_text, "draft.md", errors)
        mark_gate("K04_ANTI_SLOP_VOICE", b)

    # S01_COLLISION_AXES (only active for standard / deep)
    if should_run("S01_COLLISION_AXES"):
        b = len(errors)
        if collisions_doc is None:
            errors.append("[S01_MISSING] collisions.json required for S01_COLLISION_AXES")
        else:
            if len(axes) < thresholds["min_axes"]:
                errors.append(f"[S01_MIN_AXES] Scope '{scope}' requires >={thresholds['min_axes']} collision_axes, got {len(axes)}")
            for ax in axes:
                axid = ax.get("axis_id", "?")
                ax_l = list(ax.get("left_ids", []) or [])
                ax_r = list(ax.get("right_ids", []) or [])
                if topology == "bridge" and (len(ax_l) < 1 or len(ax_r) < 1):
                    errors.append(f"[S01_AXIS_BRIDGE] Axis {axid} must connect >=1 left_id and >=1 right_id")
                if topology == "symmetric_n":
                    ax_ents = {left_map[lid].get("entity_id") for lid in ax_l if lid in left_map and left_map[lid].get("entity_id")}
                    if len(ax_ents) < 2:
                        errors.append(f"[S01_AXIS_ENTITIES] Axis {axid} must span >=2 distinct entities")
            for ev in events:
                if not str(ev.get("axis_id", "")).strip():
                    errors.append(f"[S01_MISSING_AXIS_BINDING] {ev.get('event_id', '?')} missing axis_id in {scope} scope")
        mark_gate("S01_COLLISION_AXES", b)

    # S02_EVENT_AND_JOIN_SPREAD
    if should_run("S02_EVENT_AND_JOIN_SPREAD"):
        b = len(errors)
        if collisions_doc is None:
            errors.append("[S02_MISSING] collisions.json required for S02_EVENT_AND_JOIN_SPREAD")
        else:
            for ev in events:
                eid = ev.get("event_id", "?")
                op = str(ev.get("join_operator", "")).strip()
                if op not in VALID_JOIN_OPERATORS:
                    errors.append(
                        f"[S02_INVALID_OPERATOR] {eid} invalid join_operator '{op}'; expected {sorted(VALID_JOIN_OPERATORS)}"
                    )
                else:
                    join_op_counts[op] = join_op_counts.get(op, 0) + 1
            if len(events) < thresholds["min_events"]:
                errors.append(f"[S02_MIN_EVENTS] Scope '{scope}' requires >={thresholds['min_events']} events, got {len(events)}")
            if len(join_op_counts) < thresholds["min_join_operators"]:
                errors.append(
                    f"[S02_MIN_OPERATORS] Scope '{scope}' requires >={thresholds['min_join_operators']} distinct join_operators, got {sorted(join_op_counts)}"
                )
            if len(event_type_counts) < thresholds["min_event_types"]:
                errors.append(
                    f"[S02_MIN_EVENT_TYPES] Scope '{scope}' requires >={thresholds['min_event_types']} distinct category event_types, got {sorted(event_type_counts)}"
                )
        mark_gate("S02_EVENT_AND_JOIN_SPREAD", b)

    # Domain lens-specific gates
    if should_run("D_L1_SCAR_OR_CONSTRAINT"):
        b = len(errors)
        scar_ids = {aid for aid, a in left_map.items() if a.get("category") in ("SCAR", "CONSTRAINT")}
        if not scar_ids:
            errors.append("[E_L1_NO_SCAR_OR_CONSTRAINT] L1 requires >=1 Left SCAR or CONSTRAINT atom")
        elif not (scar_ids & used_left_ids):
            errors.append("[E_L1_UNUSED_SCAR] Left SCAR/CONSTRAINT atom exists but is never joined in any event")
        mark_gate("D_L1_SCAR_OR_CONSTRAINT", b)

    if should_run("D_L1_THREAD_LINK_HYGIENE"):
        b = len(errors)
        if draft_text is None:
            errors.append("[E_EARLY_LINK_NO_DRAFT] draft.md required for D_L1_THREAD_LINK_HYGIENE")
        else:
            preamble, blocks = parse_draft_sections(draft_text)
            if URL_IN_TEXT_PAT.search(preamble):
                errors.append("[E_EARLY_LINK] External URL placed in draft.md preamble before final thread block")
            if len(blocks) < 2:
                errors.append(f"[E_THREAD_STRUCTURE] threads_4p requires >=2 '## [k/N]' blocks, got {len(blocks)}")
            else:
                for heading, body in blocks[:-1]:
                    if URL_IN_TEXT_PAT.search(body):
                        errors.append(f"[E_EARLY_LINK] External URL placed before final thread block in '{heading}'")
        mark_gate("D_L1_THREAD_LINK_HYGIENE", b)

    if should_run("D_L2_PERSPECTIVE_AND_INQUIRY"):
        b = len(errors)
        inquiry_r_ids = {aid for aid, a in right_map.items() if a.get("category") in ("LISTENER_QUESTION", "INTERPRETIVE_SPLIT")}
        has_inquiry_event = any(
            ev.get("event_type") in ("PERSPECTIVE_SPLIT", "LISTENER_QUESTION_BRIDGE") for ev in events
        )
        if not inquiry_r_ids or not (inquiry_r_ids & used_right_ids) or not has_inquiry_event:
            errors.append(
                "[E_L2_NO_INQUIRY_OR_SPLIT] L2 requires >=1 joined Right LISTENER_QUESTION/INTERPRETIVE_SPLIT atom "
                "and >=1 PERSPECTIVE_SPLIT or LISTENER_QUESTION_BRIDGE event"
            )
        mark_gate("D_L2_PERSPECTIVE_AND_INQUIRY", b)

    speaker_stats = {}
    if should_run("D_L2_DIALOGUE_BALANCE"):
        b = len(errors)
        allow_fp = bool(hinge.get("allow_first_person_experience", False))
        if len(entity_ids) < 2:
            errors.append("[E_L2_MIN_SPEAKERS] D_L2_DIALOGUE_BALANCE requires >=2 speakers in hinge.json.entities")
        if draft_text is None:
            errors.append("[E_L2_MISSING_DRAFT] draft.md required for D_L2_DIALOGUE_BALANCE")
        else:
            _, blocks = parse_draft_sections(draft_text)
            char_counts = {sid: 0 for sid in sorted(entity_ids)}
            q_counts = {sid: 0 for sid in sorted(entity_ids)}
            turn_counts = {sid: 0 for sid in sorted(entity_ids)}
            total_spoken = 0
            for _, body in blocks:
                for line in body.splitlines():
                    s = line.strip()
                    if not s:
                        continue
                    m = SPEAKER_LINE_PAT.match(s)
                    if not m:
                        continue
                    sid, utt = m.group(1), m.group(2).strip()
                    if sid not in entity_ids:
                        errors.append(f"[E_L2_UNKNOWN_SPEAKER] Speaker '[{sid}]' in draft.md not declared in hinge.json.entities")
                        continue
                    ulen = len(utt)
                    char_counts[sid] += ulen
                    turn_counts[sid] += 1
                    q_counts[sid] += utt.count("?")
                    total_spoken += ulen
                    if not allow_fp:
                        for pat in FABRICATED_EXPERIENCE_PATS:
                            if pat.search(utt):
                                errors.append(
                                    f"[E_L2_FABRICATED_EXPERIENCE] Unverified 1st-person experience claim by [{sid}] in draft.md: '{pat.search(utt).group(0)}'"
                                )
            if not allow_fp:
                for ev in events:
                    beat = str(ev.get("emitted_beat", ""))
                    for pat in FABRICATED_EXPERIENCE_PATS:
                        m_fp = pat.search(beat)
                        if m_fp:
                            errors.append(
                                f"[E_L2_FABRICATED_EXPERIENCE] Unverified 1st-person experience claim in {ev.get('event_id', '?')}.emitted_beat: '{m_fp.group(0)}'"
                            )

            if total_spoken == 0:
                errors.append("[E_L2_NO_SPEAKER_LINES] dialogue_script draft.md must contain '[speaker_id]: ...' dialogue lines")
            else:
                n_sp = len(entity_ids)
                lo_bound, hi_bound = (0.30, 0.70) if n_sp == 2 else (0.15, 0.60)
                for sid in sorted(entity_ids):
                    share = char_counts[sid] / total_spoken
                    speaker_stats[sid] = {
                        "chars": char_counts[sid],
                        "share": round(share, 3),
                        "turns": turn_counts[sid],
                        "questions": q_counts[sid],
                    }
                    if turn_counts[sid] == 0:
                        errors.append(f"[E_L2_SILENT_SPEAKER] Declared speaker '{sid}' has 0 spoken lines in draft.md")
                    elif share < lo_bound or share > hi_bound:
                        errors.append(
                            f"[E_L2_SPEAKER_IMBALANCE] Speaker '{sid}' char share {share:.1%} outside [{lo_bound:.0%}, {hi_bound:.0%}]"
                        )
                    if q_counts[sid] < 1:
                        errors.append(
                            f"[E_L2_NO_SPEAKER_QUESTION] Speaker '{sid}' asked 0 questions ('?') across draft.md"
                        )
        mark_gate("D_L2_DIALOGUE_BALANCE", b)

    if should_run("D_L3_OBJECTION_COVERAGE"):
        b = len(errors)
        obj_ids = {aid for aid, a in right_map.items() if a.get("category") == "OBJECTION"}
        if not obj_ids:
            errors.append("[E_UNANSWERED_OBJECTION] L3 requires >=1 Right OBJECTION atom")
        else:
            unanswered = obj_ids - used_right_ids
            if unanswered:
                errors.append(f"[E_UNANSWERED_OBJECTION] Unanswered Right OBJECTION atoms: {sorted(unanswered)}")
        mark_gate("D_L3_OBJECTION_COVERAGE", b)

    if should_run("D_L3_HONEST_TRADEOFF"):
        b = len(errors)
        guard_ids = {aid for aid, a in left_map.items() if a.get("category") in ("TRADEOFF", "SAFETY_GUARD")}
        if not (guard_ids & used_left_ids):
            errors.append("[E_L3_NO_TRADEOFF] L3 standard/deep requires >=1 TRADEOFF or SAFETY_GUARD atom joined in events")
        mark_gate("D_L3_HONEST_TRADEOFF", b)

    if should_run("D_L4_PRIMARY_GAP_AUDIT"):
        b = len(errors)
        gap_ids = {aid for aid, a in right_map.items() if a.get("category") in ("DOC_CODE_GAP", "LICENSE_TRAP", "FAILURE_CASE")}
        if not gap_ids or not (gap_ids & used_right_ids):
            errors.append(
                "[E_SHALLOW_COMPARISON] L4 requires >=1 Right DOC_CODE_GAP, LICENSE_TRAP, or FAILURE_CASE atom joined in events"
            )
        mark_gate("D_L4_PRIMARY_GAP_AUDIT", b)

    if should_run("D_L5_SELF_MISTAKE"):
        b = len(errors)
        mistake_ids = {aid for aid, a in left_map.items() if a.get("category") == "MISTAKE_LOG"}
        if not mistake_ids or not (mistake_ids & used_left_ids):
            errors.append("[E_NO_SELF_SCAR] L5 requires >=1 Left MISTAKE_LOG atom joined in events")
        mark_gate("D_L5_SELF_MISTAKE", b)

    if should_run("D_L5_CALLBACK_CLOSURE"):
        b = len(errors)
        if not events or (
            events[-1].get("join_operator") != "J07_COMPOUND_CALLBACK"
            and events[-1].get("event_type") != "FULL_CIRCLE_PRINCIPLE"
        ):
            errors.append(
                "[E_NO_CALLBACK_CLOSURE] L5 standard/deep requires final event to use J07_COMPOUND_CALLBACK or FULL_CIRCLE_PRINCIPLE"
            )
        mark_gate("D_L5_CALLBACK_CLOSURE", b)

    if should_run("D_L6_ENTITY_BALANCE"):
        b = len(errors)
        for eid, cnt in per_entity_counts.items():
            if cnt < thresholds["min_entity_atoms"]:
                errors.append(
                    f"[E_ENTITY_UNDERMINED] Entity '{eid}' has {cnt} left atoms (min {thresholds['min_entity_atoms']} for scope '{scope}')"
                )
        uncovered = entity_ids - covered_entities
        if uncovered:
            errors.append(f"[E_UNCOVERED_ENTITY] Entities never joined in events: {sorted(uncovered)}")
        mark_gate("D_L6_ENTITY_BALANCE", b)

    # F03_COPY_BUDGET
    block_stats = []
    if should_run("F03_COPY_BUDGET"):
        b = len(errors)
        b_min = int(copy_budget.get("beat_min_chars", copy_budget.get("hook_min_chars", 0)) or 0)
        b_max_beat = int(copy_budget.get("beat_max_chars", copy_budget.get("hook_max_chars", 0)) or 0)
        blk_max = int(copy_budget.get("block_max_chars", 0) or 0)
        if collisions_doc is None:
            errors.append("[F03_MISSING] collisions.json required for F03_COPY_BUDGET")
        else:
            for ev in events:
                beat = str(ev.get("emitted_beat", "")).strip()
                eid = ev.get("event_id", "?")
                if b_min and len(beat) < b_min:
                    errors.append(f"[E_BUDGET_UNDERFLOW] {eid}.emitted_beat length {len(beat)} < min {b_min}")
                if b_max_beat and len(beat) > b_max_beat:
                    errors.append(f"[E_BUDGET_OVERFLOW] {eid}.emitted_beat length {len(beat)} > max {b_max_beat}")
        if stage == "all":
            if draft_text is None:
                errors.append("[F03_MISSING_DRAFT] draft.md required for F03_COPY_BUDGET")
            else:
                _, blocks = parse_draft_sections(draft_text)
                if not blocks:
                    errors.append("[E_MISSING_BLOCKS] Structured format_preset requires '## [k/N]' blocks in draft.md")
                for heading, body in blocks:
                    blen = len(body)
                    block_stats.append({"heading": heading, "chars": blen})
                    if blk_max and blen > blk_max:
                        errors.append(f"[E_BUDGET_OVERFLOW] draft.md block '{heading}' length {blen} > max {blk_max}")
        mark_gate("F03_COPY_BUDGET", b)

    # F04_OFFLINE_ATLAS
    if should_run("F04_OFFLINE_ATLAS"):
        b = len(errors)
        atlas_path = run_dir / "atlas.html"
        if not atlas_path.exists():
            errors.append("[E_ATLAS_MISSING] atlas.html required by gate plan (run render_atlas.py first)")
        else:
            html_content = atlas_text if atlas_text is not None else atlas_path.read_text(encoding="utf-8")
            for pat in EXTERNAL_ASSET_PATS:
                if pat.search(html_content):
                    errors.append(f"[E_ATLAS_EXTERNAL] External HTTP asset reference detected in atlas.html ({pat.pattern})")
            for eid in event_ids:
                if f'"{eid}"' not in html_content:
                    errors.append(f"[E_ATLAS_PARITY] Event '{eid}' missing from atlas.html payload")
            for etype in event_type_counts:
                if f'"{etype}"' not in html_content:
                    errors.append(f"[E_ATLAS_PARITY] Event type '{etype}' missing from atlas.html payload")
            for lid in left_map:
                if f'"{lid}"' not in html_content:
                    errors.append(f"[E_ATLAS_PARITY] Left atom '{lid}' missing from atlas.html payload")
            for rid in right_map:
                if f'"{rid}"' not in html_content:
                    errors.append(f"[E_ATLAS_PARITY] Right atom '{rid}' missing from atlas.html payload")
            stats["atlas_bytes"] = len(html_content.encode("utf-8"))
        mark_gate("F04_OFFLINE_ATLAS", b)

    stats.update(
        {
            "left_atoms": len(left_map),
            "right_atoms": len(right_map),
            "collision_axes": len(axes),
            "events": len(events),
            "event_types": event_type_counts,
            "join_operators": join_op_counts,
            "draft_blocks": block_stats,
        }
    )
    if speaker_stats:
        stats["speakers"] = speaker_stats

    return {
        "result": "PASS" if not errors else "FAIL",
        "error_count": len(errors),
        "profile": {
            "lens": lens,
            "event_domain": expected_plan["event_domain"],
            "allowed_event_types": expected_plan["allowed_event_types"],
            "scope": scope,
            "topology": topology,
            "format_preset": fmt,
            "active_gate_count": len(active_gates),
            "active_gates": active_gates,
            "seal_sha256": expected_plan["seal_sha256"],
        },
        "gates": gate_status,
        "stats": stats,
        "errors": errors,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Dynamic Sealed Gate verifier for middle-out v2.0 runs.")
    ap.add_argument("run_dir", help="Path to middle-out run directory")
    ap.add_argument("--stage", choices=["inputs", "collisions", "all"], default="all")
    ap.add_argument("--require-atlas", action="store_true", help="Force F04_OFFLINE_ATLAS even on micro runs")
    ap.add_argument("--print-plan", action="store_true", help="Only print the compiled dynamic gate plan for hinge.json")
    ap.add_argument("--json", dest="as_json", action="store_true", help="Emit structured JSON report")
    args = ap.parse_args()

    run_dir = Path(args.run_dir).resolve()
    if args.print_plan:
        hinge = json.loads((run_dir / "hinge.json").read_text(encoding="utf-8"))
        print(json.dumps(compile_gate_plan(hinge), ensure_ascii=False, indent=2))
        return

    report = verify_run(run_dir, stage=args.stage, require_atlas=args.require_atlas)
    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        prof = report.get("profile", {})
        print(
            f"GATE_PROFILE: lens={prof.get('lens')} event_domain={prof.get('event_domain')} "
            f"scope={prof.get('scope')} topology={prof.get('topology')} active_gates={prof.get('active_gate_count')}"
        )
        print(f"GATE_RESULT: {report['result']} ({report['error_count']} errors)")
        for gname, gstate in report["gates"].items():
            print(f"  [{gstate:8s}] {gname}")
        if report["errors"]:
            print("ERRORS:")
            for err in report["errors"]:
                print(" -", err)
        else:
            print("STATS:", json.dumps(report["stats"], ensure_ascii=False))
    sys.exit(0 if report["result"] == "PASS" else 1)


if __name__ == "__main__":
    main()
