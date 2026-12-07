#!/usr/bin/env python3
"""Render a 100% offline (file://) 3-column interactive Middle-Out Collision Atlas."""
import argparse
import html
import json
import sys
from pathlib import Path

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Middle-Out Collision Atlas — __PAGE_TITLE__</title>
<style>
  :root {
    --bg: #F5F4F0;
    --surface: #FDFCFA;
    --surface-2: #ECEAE2;
    --ink: #141413;
    --muted: #5F5D57;
    --line: #D6D3C8;
    --vermilion: #B83A28;
    --cobalt: #1E4B85;
    --pine: #1F5B48;
    --amber: #8C5E08;
    --plum: #693668;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: -apple-system, BlinkMacSystemFont, "Pretendard", "Apple SD Gothic Neo", "Segoe UI", sans-serif;
    line-height: 1.52;
    font-variant-numeric: tabular-nums;
  }
  header {
    padding: 22px 28px 18px;
    border-bottom: 1.5px solid var(--ink);
    background: var(--surface);
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 20px;
    flex-wrap: wrap;
  }
  .kicker {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 11px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--muted);
    font-weight: 700;
  }
  .pill {
    display: inline-block;
    padding: 2px 7px;
    border: 1px solid var(--ink);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.05em;
    background: var(--bg);
    color: var(--ink);
  }
  .pill.accent { background: var(--ink); color: var(--bg); }
  h1 {
    margin: 6px 0 4px;
    font-size: 22px;
    font-weight: 700;
    letter-spacing: -0.02em;
  }
  .hinge-sub {
    margin: 0;
    font-size: 13px;
    color: var(--muted);
    max-width: 780px;
  }
  .stats-bar {
    display: flex;
    gap: 18px;
    font-size: 12px;
    color: var(--muted);
  }
  .stat-item strong {
    display: block;
    font-size: 19px;
    color: var(--ink);
    line-height: 1.1;
  }
  .filter-strip {
    padding: 10px 28px;
    border-bottom: 1px solid var(--line);
    background: var(--bg);
    display: flex;
    gap: 8px;
    align-items: center;
    flex-wrap: wrap;
  }
  .strip-label {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--muted);
    margin-right: 4px;
  }
  .chip {
    border: 1px solid var(--line);
    background: var(--surface);
    color: var(--ink);
    padding: 4px 10px;
    font-size: 12px;
    cursor: pointer;
    transition: background 0.12s ease, border-color 0.12s ease;
  }
  .chip:hover { border-color: var(--ink); }
  .chip.active {
    background: var(--ink);
    color: var(--bg);
    border-color: var(--ink);
  }
  .tri-grid {
    display: grid;
    grid-template-columns: minmax(270px, 1fr) minmax(270px, 0.95fr) minmax(350px, 1.35fr);
    min-height: calc(100vh - 150px);
  }
  @media (max-width: 1060px) {
    .tri-grid { grid-template-columns: 1fr; }
    .col { border-right: none; border-bottom: 1.5px solid var(--ink); }
  }
  .col {
    border-right: 1px solid var(--line);
    display: flex;
    flex-direction: column;
    min-width: 0;
  }
  .col:last-child { border-right: none; }
  .col-head {
    padding: 12px 18px;
    border-bottom: 1px solid var(--ink);
    background: var(--surface);
    position: sticky;
    top: 0;
    z-index: 3;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
  }
  .col-step {
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--muted);
  }
  .col-title {
    font-size: 14px;
    font-weight: 700;
    margin-top: 2px;
  }
  .col-body {
    padding: 14px 16px 28px;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .tab-bar {
    display: flex;
    gap: 4px;
  }
  .tab-btn {
    border: 1px solid var(--line);
    background: var(--bg);
    color: var(--ink);
    padding: 4px 10px;
    font-size: 11px;
    font-weight: 700;
    cursor: pointer;
  }
  .tab-btn.active {
    background: var(--ink);
    color: var(--bg);
    border-color: var(--ink);
  }
  .card {
    background: var(--surface);
    border: 1px solid var(--line);
    padding: 12px 14px;
    cursor: pointer;
    transition: border-color 0.12s ease, opacity 0.12s ease, transform 0.12s ease;
  }
  .card:hover { border-color: var(--ink); }
  .card.dimmed { opacity: 0.28; }
  .card.focused {
    border-color: var(--vermilion);
    box-shadow: inset 3px 0 0 var(--vermilion);
    opacity: 1;
  }
  .card.linked {
    border-color: var(--cobalt);
    box-shadow: inset 3px 0 0 var(--cobalt);
    opacity: 1;
  }
  .card-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 5px;
    flex-wrap: wrap;
  }
  .atom-id {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 11px;
    font-weight: 700;
    color: var(--cobalt);
  }
  .trigger-id {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 11px;
    font-weight: 700;
    color: var(--vermilion);
  }
  .tag {
    font-size: 10px;
    font-weight: 700;
    padding: 1px 6px;
    background: var(--surface-2);
    color: var(--ink);
    letter-spacing: 0.03em;
  }
  .tag.mech { background: var(--ink); color: var(--bg); }
  .tag.conf-high { background: #E4EFEA; color: var(--pine); }
  .tag.conf-med { background: #F4ECD9; color: var(--amber); }
  .card-title {
    font-size: 13px;
    font-weight: 700;
    margin: 0 0 4px;
  }
  .card-text {
    font-size: 12.5px;
    margin: 0;
    color: var(--ink);
  }
  .card-meta {
    margin-top: 7px;
    font-size: 11px;
    color: var(--muted);
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  .hook-box {
    margin-top: 8px;
    padding: 10px 12px;
    background: var(--bg);
    border-left: 2.5px solid var(--ink);
    font-size: 13px;
    white-space: pre-wrap;
  }
  .logic-line {
    font-size: 12px;
    color: var(--muted);
    margin: 4px 0 0;
  }
  .ref-badges {
    margin-top: 8px;
    display: flex;
    gap: 5px;
    flex-wrap: wrap;
  }
  .ref-chip {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 10px;
    padding: 1px 6px;
    border: 1px solid var(--line);
    background: var(--surface);
  }
  .ref-chip.left { border-color: var(--cobalt); color: var(--cobalt); }
  .ref-chip.right { border-color: var(--pine); color: var(--pine); }
  .hinge-box {
    background: var(--ink);
    color: var(--bg);
    padding: 14px 16px;
  }
  .hinge-box .kicker { color: #C5C2B8; }
  .hinge-box p { margin: 6px 0 0; font-size: 13px; }
  .section-divider {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--muted);
    margin: 6px 0 2px;
    padding-bottom: 4px;
    border-bottom: 1px solid var(--line);
  }
  .draft-block {
    background: var(--surface);
    border: 1px solid var(--line);
    padding: 14px 16px;
  }
  .draft-block h3 {
    margin: 0 0 8px;
    font-size: 13px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .draft-body {
    margin: 0;
    font-size: 13.5px;
    white-space: pre-wrap;
  }
  .hidden { display: none !important; }
</style>
</head>
<body>
<header>
  <div>
    <div class="kicker">
      <span class="pill accent">MIDDLE-OUT ATLAS</span>
      <span class="pill" id="lens-pill"></span>
      <span class="pill" id="scope-pill"></span>
      <span class="pill" id="topo-pill"></span>
      <span class="pill" id="gate-pill"></span>
    </div>
    <h1 id="page-title"></h1>
    <p class="hinge-sub" id="hinge-sub"></p>
  </div>
  <div class="stats-bar" id="stats-bar"></div>
</header>

<div class="filter-strip" id="gate-strip">
  <span class="strip-label">Sealed Gates</span>
</div>
<div class="filter-strip" id="axis-strip">
  <span class="strip-label">Collision Axes</span>
</div>
<div class="filter-strip" id="mech-strip">
  <span class="strip-label">Mechanisms</span>
</div>

<main class="tri-grid">
  <section class="col">
    <div class="col-head">
      <div>
        <div class="col-step">Step 1A · Left Ledger</div>
        <div class="col-title" id="left-col-title"></div>
      </div>
    </div>
    <div class="col-body" id="left-col"></div>
  </section>

  <section class="col">
    <div class="col-head">
      <div>
        <div class="col-step">Step 0 + 1B · Hinge &amp; Counterpart</div>
        <div class="col-title" id="mid-col-title"></div>
      </div>
    </div>
    <div class="col-body" id="mid-col"></div>
  </section>

  <section class="col">
    <div class="col-head">
      <div>
        <div class="col-step">Step 2 + 3 · Compiled Output</div>
        <div class="col-title">Collision Arsenal &amp; Surface Draft</div>
      </div>
      <div class="tab-bar">
        <button class="tab-btn active" id="tab-arsenal" type="button">Arsenal</button>
        <button class="tab-btn" id="tab-draft" type="button">Draft</button>
      </div>
    </div>
    <div class="col-body" id="right-arsenal"></div>
    <div class="col-body hidden" id="right-draft"></div>
  </section>
</main>

<script>
const DATA = __PAYLOAD_JSON__;

let activeAxis = "ALL";
let activeMech = "ALL";
let selectedNode = null; // { kind: "left"|"right"|"entity"|"trigger", id: string }

function esc(s) {
  return String(s || "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}

function initHeader() {
  const h = DATA.hinge;
  const gp = h.gate_plan || {};
  const gates = gp.active_gates || [];
  document.getElementById("lens-pill").textContent = h.lens + " · " + (h.lens_name || "");
  document.getElementById("scope-pill").textContent = "scope: " + (h.scope || "standard");
  document.getElementById("topo-pill").textContent = h.topology;
  document.getElementById("gate-pill").textContent = gates.length + " sealed gates";
  document.getElementById("page-title").textContent = h.title;
  document.getElementById("hinge-sub").textContent = h.hinge_statement;
  document.getElementById("left-col-title").textContent = h.left_label || "Left Ledger";
  document.getElementById("mid-col-title").textContent = h.right_label || "Right Reality & Hinge";

  const gateStrip = document.getElementById("gate-strip");
  gates.forEach(g => {
    const s = document.createElement("span");
    s.className = "tag conf-high";
    s.textContent = g;
    gateStrip.appendChild(s);
  });

  const stats = [
    [DATA.left.atoms.length, "Left Atoms"],
    [DATA.right.atoms.length, "Right Atoms"],
    [DATA.collisions.collision_axes.length, "Axes"],
    [DATA.collisions.triggers.length, "Triggers"],
    [gates.length, "Gates"],
  ];
  document.getElementById("stats-bar").innerHTML = stats
    .map(([v, l]) => `<div class="stat-item"><strong>${v}</strong>${esc(l)}</div>`)
    .join("");
}

function initFilters() {
  const axisStrip = document.getElementById("axis-strip");
  const allBtn = document.createElement("button");
  allBtn.className = "chip active";
  allBtn.textContent = "All Axes";
  allBtn.onclick = () => { activeAxis = "ALL"; selectedNode = null; render(); };
  axisStrip.appendChild(allBtn);

  DATA.collisions.collision_axes.forEach(ax => {
    const b = document.createElement("button");
    b.className = "chip";
    b.dataset.axis = ax.axis_id;
    b.textContent = `${ax.axis_id}: ${ax.title}`;
    b.title = ax.summary || "";
    b.onclick = () => {
      activeAxis = activeAxis === ax.axis_id ? "ALL" : ax.axis_id;
      selectedNode = null;
      render();
    };
    axisStrip.appendChild(b);
  });

  const mechStrip = document.getElementById("mech-strip");
  const allM = document.createElement("button");
  allM.className = "chip active";
  allM.textContent = "All Mechanisms";
  allM.onclick = () => { activeMech = "ALL"; selectedNode = null; render(); };
  mechStrip.appendChild(allM);

  const mechs = [...new Set(DATA.collisions.triggers.map(t => t.mechanism))].sort();
  mechs.forEach(m => {
    const b = document.createElement("button");
    b.className = "chip";
    b.dataset.mech = m;
    b.textContent = m;
    b.onclick = () => {
      activeMech = activeMech === m ? "ALL" : m;
      selectedNode = null;
      render();
    };
    mechStrip.appendChild(b);
  });

  const tabA = document.getElementById("tab-arsenal");
  const tabD = document.getElementById("tab-draft");
  tabA.onclick = () => {
    tabA.classList.add("active"); tabD.classList.remove("active");
    document.getElementById("right-arsenal").classList.remove("hidden");
    document.getElementById("right-draft").classList.add("hidden");
  };
  tabD.onclick = () => {
    tabD.classList.add("active"); tabA.classList.remove("active");
    document.getElementById("right-draft").classList.remove("hidden");
    document.getElementById("right-arsenal").classList.add("hidden");
  };
}

function getLinkedSets() {
  const leftSet = new Set();
  const rightSet = new Set();
  const trigSet = new Set();
  const entSet = new Set();

  const visibleTriggers = DATA.collisions.triggers.filter(t => {
    if (activeAxis !== "ALL" && t.axis_id !== activeAxis) return false;
    if (activeMech !== "ALL" && t.mechanism !== activeMech) return false;
    return true;
  });

  if (!selectedNode) {
    if (activeAxis === "ALL" && activeMech === "ALL") {
      return { filtering: false, leftSet, rightSet, trigSet, entSet, visibleTriggers };
    }
    visibleTriggers.forEach(t => {
      trigSet.add(t.trigger_id);
      (t.left_ids || []).forEach(id => leftSet.add(id));
      (t.right_ids || []).forEach(id => rightSet.add(id));
    });
    DATA.left.atoms.forEach(a => { if (leftSet.has(a.atom_id) && a.entity_id) entSet.add(a.entity_id); });
    return { filtering: true, leftSet, rightSet, trigSet, entSet, visibleTriggers };
  }

  const { kind, id } = selectedNode;
  if (kind === "trigger") {
    const tr = DATA.collisions.triggers.find(t => t.trigger_id === id);
    if (tr) {
      trigSet.add(tr.trigger_id);
      (tr.left_ids || []).forEach(x => leftSet.add(x));
      (tr.right_ids || []).forEach(x => rightSet.add(x));
    }
  } else if (kind === "left") {
    leftSet.add(id);
    DATA.collisions.triggers.forEach(tr => {
      if ((tr.left_ids || []).includes(id)) {
        trigSet.add(tr.trigger_id);
        (tr.left_ids || []).forEach(x => leftSet.add(x));
        (tr.right_ids || []).forEach(x => rightSet.add(x));
      }
    });
  } else if (kind === "right") {
    rightSet.add(id);
    DATA.collisions.triggers.forEach(tr => {
      if ((tr.right_ids || []).includes(id)) {
        trigSet.add(tr.trigger_id);
        (tr.left_ids || []).forEach(x => leftSet.add(x));
        (tr.right_ids || []).forEach(x => rightSet.add(x));
      }
    });
  } else if (kind === "entity") {
    entSet.add(id);
    const eAtoms = new Set(DATA.left.atoms.filter(a => a.entity_id === id).map(a => a.atom_id));
    eAtoms.forEach(x => leftSet.add(x));
    DATA.collisions.triggers.forEach(tr => {
      if ((tr.left_ids || []).some(x => eAtoms.has(x))) {
        trigSet.add(tr.trigger_id);
        (tr.left_ids || []).forEach(x => leftSet.add(x));
        (tr.right_ids || []).forEach(x => rightSet.add(x));
      }
    });
  }
  DATA.left.atoms.forEach(a => { if (leftSet.has(a.atom_id) && a.entity_id) entSet.add(a.entity_id); });
  return { filtering: true, leftSet, rightSet, trigSet, entSet, visibleTriggers };
}

function toggleSelect(kind, id) {
  if (selectedNode && selectedNode.kind === kind && selectedNode.id === id) {
    selectedNode = null;
  } else {
    selectedNode = { kind, id };
  }
  render();
}

function render() {
  document.querySelectorAll("#axis-strip .chip").forEach(b => {
    const isAll = !b.dataset.axis;
    b.classList.toggle("active", isAll ? activeAxis === "ALL" : b.dataset.axis === activeAxis);
  });
  document.querySelectorAll("#mech-strip .chip").forEach(b => {
    const isAll = !b.dataset.mech;
    b.classList.toggle("active", isAll ? activeMech === "ALL" : b.dataset.mech === activeMech);
  });

  const state = getLinkedSets();

  // Left column
  const leftCol = document.getElementById("left-col");
  leftCol.innerHTML = "";
  DATA.left.atoms.forEach(a => {
    const el = document.createElement("article");
    el.className = "card";
    if (state.filtering) {
      if (selectedNode && selectedNode.kind === "left" && selectedNode.id === a.atom_id) el.classList.add("focused");
      else if (state.leftSet.has(a.atom_id)) el.classList.add("linked");
      else el.classList.add("dimmed");
    }
    const entTag = a.entity_id ? `<span class="tag">${esc(a.entity_id)}</span>` : "";
    el.innerHTML = `
      <div class="card-top">
        <span class="atom-id">${esc(a.atom_id)}</span>
        <div>${entTag} <span class="tag">${esc(a.category)}</span> <span class="tag conf-${esc(a.confidence)}">${esc(a.confidence)}</span></div>
      </div>
      <h3 class="card-title">${esc(a.title)}</h3>
      <p class="card-text">${esc(a.fact)}</p>
      <div class="card-meta">
        ${a.date_or_era ? `<span>${esc(a.date_or_era)}</span>` : ""}
        <span>src: ${esc(a.source_ref || a.source_url)}</span>
      </div>`;
    el.onclick = () => toggleSelect("left", a.atom_id);
    leftCol.appendChild(el);
  });

  // Middle column: Hinge card + Entities (if symmetric_n) + Right Reality atoms
  const midCol = document.getElementById("mid-col");
  midCol.innerHTML = `
    <div class="hinge-box">
      <div class="kicker">CENTER HINGE · OBJECTIVE</div>
      <p>${esc(DATA.hinge.objective || DATA.hinge.hinge_statement)}</p>
    </div>`;

  if (DATA.hinge.topology === "symmetric_n" && (DATA.hinge.entities || []).length) {
    const sec = document.createElement("div");
    sec.className = "section-divider";
    sec.textContent = "Entities at the Table (click to trace)";
    midCol.appendChild(sec);
    DATA.hinge.entities.forEach(e => {
      const el = document.createElement("article");
      el.className = "card";
      if (state.filtering) {
        if (selectedNode && selectedNode.kind === "entity" && selectedNode.id === e.id) el.classList.add("focused");
        else if (state.entSet.has(e.id)) el.classList.add("linked");
        else el.classList.add("dimmed");
      }
      el.innerHTML = `
        <div class="card-top"><span class="atom-id">${esc(e.id)}</span><span class="tag">${esc(e.role)}</span></div>
        <h3 class="card-title">${esc(e.name)}</h3>
        <p class="card-text">${esc(e.disambiguation_hint)}</p>`;
      el.onclick = () => toggleSelect("entity", e.id);
      midCol.appendChild(el);
    });
  }

  const rSec = document.createElement("div");
  rSec.className = "section-divider";
  rSec.textContent = DATA.hinge.topology === "bridge" ? "Right Reality Ledger (click to trace)" : "Stage & Audience Reality";
  midCol.appendChild(rSec);

  DATA.right.atoms.forEach(a => {
    const el = document.createElement("article");
    el.className = "card";
    if (state.filtering) {
      if (selectedNode && selectedNode.kind === "right" && selectedNode.id === a.atom_id) el.classList.add("focused");
      else if (state.rightSet.has(a.atom_id)) el.classList.add("linked");
      else el.classList.add("dimmed");
    }
    el.innerHTML = `
      <div class="card-top">
        <span class="atom-id" style="color:var(--pine)">${esc(a.atom_id)}</span>
        <div><span class="tag">${esc(a.category)}</span> <span class="tag conf-${esc(a.confidence)}">${esc(a.confidence)}</span></div>
      </div>
      <h3 class="card-title">${esc(a.title)}</h3>
      <p class="card-text">${esc(a.fact)}</p>
      <div class="card-meta"><span>src: ${esc(a.source_ref || a.source_url)}</span></div>`;
    el.onclick = () => toggleSelect("right", a.atom_id);
    midCol.appendChild(el);
  });

  // Right column: Trigger arsenal
  const arsenal = document.getElementById("right-arsenal");
  arsenal.innerHTML = "";
  state.visibleTriggers.forEach(tr => {
    const el = document.createElement("article");
    el.className = "card";
    if (state.filtering) {
      if (selectedNode && selectedNode.kind === "trigger" && selectedNode.id === tr.trigger_id) el.classList.add("focused");
      else if (state.trigSet.has(tr.trigger_id)) el.classList.add("linked");
      else el.classList.add("dimmed");
    }
    const lChips = (tr.left_ids || []).map(x => `<span class="ref-chip left">${esc(x)}</span>`).join("");
    const rChips = (tr.right_ids || []).map(x => `<span class="ref-chip right">${esc(x)}</span>`).join("");
    el.innerHTML = `
      <div class="card-top">
        <span class="trigger-id">${esc(tr.trigger_id)} · ${esc(tr.axis_id || "")}</span>
        <div><span class="tag mech">${esc(tr.mechanism)}</span> ${tr.slot ? `<span class="tag">${esc(tr.slot)}</span>` : ""}</div>
      </div>
      <p class="logic-line">${esc(tr.collision_logic)}</p>
      <div class="hook-box">${esc(tr.usable_hook)}</div>
      <div class="ref-badges">${lChips}${rChips}</div>`;
    el.onclick = () => toggleSelect("trigger", tr.trigger_id);
    arsenal.appendChild(el);
  });

  // Draft tab
  const draftEl = document.getElementById("right-draft");
  draftEl.innerHTML = "";
  if (DATA.draft_blocks && DATA.draft_blocks.length) {
    DATA.draft_blocks.forEach(blk => {
      const box = document.createElement("article");
      box.className = "draft-block";
      box.innerHTML = `<h3><span>${esc(blk.heading)}</span><span class="tag">${blk.body.length} chars</span></h3><p class="draft-body">${esc(blk.body)}</p>`;
      draftEl.appendChild(box);
    });
  } else if (DATA.draft_raw) {
    const box = document.createElement("article");
    box.className = "draft-block";
    box.innerHTML = `<p class="draft-body">${esc(DATA.draft_raw)}</p>`;
    draftEl.appendChild(box);
  } else {
    draftEl.innerHTML = `<p class="card-meta">No draft.md present in this run.</p>`;
  }
}

initHeader();
initFilters();
render();
</script>
</body>
</html>
"""


def parse_draft_blocks(text: str) -> list:
    import re
    blocks = []
    cur_h = None
    cur_lines = []
    pat = re.compile(r"^##\s+\[\d+/\d+\].*$")
    for line in text.splitlines():
        if pat.match(line.strip()):
            if cur_h is not None:
                blocks.append({"heading": cur_h, "body": "\n".join(cur_lines).strip()})
            cur_h = line.strip()
            cur_lines = []
        elif cur_h is not None:
            if line.strip().startswith(">") or line.strip().startswith("<!--"):
                continue
            cur_lines.append(line)
    if cur_h is not None:
        blocks.append({"heading": cur_h, "body": "\n".join(cur_lines).strip()})
    return blocks


def render_atlas(run_dir: Path) -> Path:
    hinge = json.loads((run_dir / "hinge.json").read_text(encoding="utf-8"))
    left = json.loads((run_dir / "left_ledger.json").read_text(encoding="utf-8"))
    right = json.loads((run_dir / "right_reality.json").read_text(encoding="utf-8"))
    collisions = json.loads((run_dir / "collisions.json").read_text(encoding="utf-8"))

    # Strip isolation/redaction term lists before embedding into public HTML
    safe_hinge = {k: v for k, v in hinge.items() if k not in ("forbid_terms", "redact_terms")}

    draft_path = run_dir / "draft.md"
    draft_raw = draft_path.read_text(encoding="utf-8") if draft_path.exists() else ""
    draft_blocks = parse_draft_blocks(draft_raw) if draft_raw else []

    payload = {
        "hinge": safe_hinge,
        "left": left,
        "right": right,
        "collisions": collisions,
        "draft_raw": draft_raw,
        "draft_blocks": draft_blocks,
    }
    payload_json = json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c")

    out_html = HTML_TEMPLATE.replace("__PAGE_TITLE__", html.escape(hinge.get("title", "Middle-Out")))
    out_html = out_html.replace("__PAYLOAD_JSON__", payload_json)
    out_path = run_dir / "atlas.html"
    out_path.write_text(out_html, encoding="utf-8")
    return out_path


def main() -> None:
    ap = argparse.ArgumentParser(description="Render an offline 3-column Middle-Out Collision Atlas.")
    ap.add_argument("run_dir", help="Path to middle-out run directory")
    args = ap.parse_args()
    out_path = render_atlas(Path(args.run_dir).resolve())
    print(f"ATLAS_OK: {out_path}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ATLAS_ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
