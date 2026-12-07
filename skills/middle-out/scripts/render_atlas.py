#!/usr/bin/env python3
"""Render a 100% offline (file://) 3-column interactive Middle-Out Collision Atlas (v2.0)."""
import argparse
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_middle_out import LENS_EVENT_META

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
    flex-wrap: wrap;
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
    padding: 9px 28px;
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
    min-height: calc(100vh - 160px);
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
  .event-id {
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
  .tag.etype { background: var(--vermilion); color: var(--bg); }
  .tag.op { background: var(--ink); color: var(--bg); }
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
  .beat-box {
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
  .ref-chip.role { border-color: var(--plum); color: var(--plum); }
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
    gap: 8px;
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
      <span class="pill accent">MIDDLE-OUT ATLAS v2</span>
      <span class="pill" id="lens-pill"></span>
      <span class="pill" id="domain-pill"></span>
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
<div class="filter-strip" id="etype-strip">
  <span class="strip-label">Category Event Types</span>
</div>
<div class="filter-strip" id="op-strip">
  <span class="strip-label">Join Operators</span>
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
        <div class="col-step">Step 2 + 3 · Category-Typed Output</div>
        <div class="col-title" id="right-col-title">Emitted Events &amp; Surface Draft</div>
      </div>
      <div class="tab-bar">
        <button class="tab-btn active" id="tab-events" type="button">Events</button>
        <button class="tab-btn" id="tab-draft" type="button">Draft</button>
      </div>
    </div>
    <div class="col-body" id="right-events"></div>
    <div class="col-body hidden" id="right-draft"></div>
  </section>
</main>

<script>
const DATA = __PAYLOAD_JSON__;

let activeAxis = "ALL";
let activeEventType = "ALL";
let activeOp = "ALL";
let selectedNode = null; // { kind: "left"|"right"|"entity"|"event", id: string }

function esc(s) {
  return String(s || "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}

function initHeader() {
  const h = DATA.hinge;
  const gp = h.gate_plan || {};
  const gates = gp.active_gates || [];
  const streamLabel = h.event_stream_label || DATA.collisions.event_stream_label || "Emitted Events";
  const evDomain = h.event_domain || gp.event_domain || DATA.collisions.event_domain || "general";

  document.getElementById("lens-pill").textContent = h.lens + " · " + (h.lens_name || "");
  document.getElementById("domain-pill").textContent = "events: " + evDomain;
  document.getElementById("scope-pill").textContent = "scope: " + (h.scope || "standard");
  document.getElementById("topo-pill").textContent = h.topology;
  document.getElementById("gate-pill").textContent = gates.length + " sealed gates";
  document.getElementById("page-title").textContent = h.title;
  document.getElementById("hinge-sub").textContent = h.hinge_statement;
  document.getElementById("left-col-title").textContent = h.left_label || "Left Ledger";
  document.getElementById("mid-col-title").textContent = h.right_label || "Right Reality & Hinge";
  document.getElementById("right-col-title").textContent = streamLabel + " & Draft";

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
    [DATA.collisions.events.length, "Events"],
    [gates.length, "Gates"],
  ];
  document.getElementById("stats-bar").innerHTML = stats
    .map(([v, l]) => `<div class="stat-item"><strong>${v}</strong>${esc(l)}</div>`)
    .join("");
}

function initFilters() {
  const axisStrip = document.getElementById("axis-strip");
  if (!DATA.collisions.collision_axes.length) {
    axisStrip.classList.add("hidden");
  } else {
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
  }

  const etypeStrip = document.getElementById("etype-strip");
  const allE = document.createElement("button");
  allE.className = "chip active";
  allE.textContent = "All Event Types";
  allE.onclick = () => { activeEventType = "ALL"; selectedNode = null; render(); };
  etypeStrip.appendChild(allE);

  const etypes = [...new Set(DATA.collisions.events.map(e => e.event_type))].sort();
  etypes.forEach(et => {
    const b = document.createElement("button");
    b.className = "chip";
    b.dataset.etype = et;
    b.textContent = et;
    b.onclick = () => {
      activeEventType = activeEventType === et ? "ALL" : et;
      selectedNode = null;
      render();
    };
    etypeStrip.appendChild(b);
  });

  const opStrip = document.getElementById("op-strip");
  const allO = document.createElement("button");
  allO.className = "chip active";
  allO.textContent = "All Join Operators";
  allO.onclick = () => { activeOp = "ALL"; selectedNode = null; render(); };
  opStrip.appendChild(allO);

  const ops = [...new Set(DATA.collisions.events.map(e => e.join_operator))].sort();
  ops.forEach(op => {
    const b = document.createElement("button");
    b.className = "chip";
    b.dataset.op = op;
    b.textContent = op;
    b.onclick = () => {
      activeOp = activeOp === op ? "ALL" : op;
      selectedNode = null;
      render();
    };
    opStrip.appendChild(b);
  });

  const tabE = document.getElementById("tab-events");
  const tabD = document.getElementById("tab-draft");
  tabE.onclick = () => {
    tabE.classList.add("active"); tabD.classList.remove("active");
    document.getElementById("right-events").classList.remove("hidden");
    document.getElementById("right-draft").classList.add("hidden");
  };
  tabD.onclick = () => {
    tabD.classList.add("active"); tabE.classList.remove("active");
    document.getElementById("right-draft").classList.remove("hidden");
    document.getElementById("right-events").classList.add("hidden");
  };
}

function getLinkedSets() {
  const leftSet = new Set();
  const rightSet = new Set();
  const evSet = new Set();
  const entSet = new Set();

  const visibleEvents = DATA.collisions.events.filter(ev => {
    if (activeAxis !== "ALL" && ev.axis_id !== activeAxis) return false;
    if (activeEventType !== "ALL" && ev.event_type !== activeEventType) return false;
    if (activeOp !== "ALL" && ev.join_operator !== activeOp) return false;
    return true;
  });

  if (!selectedNode) {
    if (activeAxis === "ALL" && activeEventType === "ALL" && activeOp === "ALL") {
      return { filtering: false, leftSet, rightSet, evSet, entSet, visibleEvents };
    }
    visibleEvents.forEach(ev => {
      evSet.add(ev.event_id);
      (ev.left_ids || []).forEach(id => leftSet.add(id));
      (ev.right_ids || []).forEach(id => rightSet.add(id));
      if (ev.speaker_id) entSet.add(ev.speaker_id);
      if (ev.responder_id) entSet.add(ev.responder_id);
      (ev.target_ids || []).forEach(id => entSet.add(id));
    });
    DATA.left.atoms.forEach(a => { if (leftSet.has(a.atom_id) && a.entity_id) entSet.add(a.entity_id); });
    return { filtering: true, leftSet, rightSet, evSet, entSet, visibleEvents };
  }

  const { kind, id } = selectedNode;
  if (kind === "event") {
    const ev = DATA.collisions.events.find(x => x.event_id === id);
    if (ev) {
      evSet.add(ev.event_id);
      (ev.left_ids || []).forEach(x => leftSet.add(x));
      (ev.right_ids || []).forEach(x => rightSet.add(x));
      if (ev.speaker_id) entSet.add(ev.speaker_id);
      if (ev.responder_id) entSet.add(ev.responder_id);
      (ev.target_ids || []).forEach(x => entSet.add(x));
    }
  } else if (kind === "left") {
    leftSet.add(id);
    DATA.collisions.events.forEach(ev => {
      if ((ev.left_ids || []).includes(id)) {
        evSet.add(ev.event_id);
        (ev.left_ids || []).forEach(x => leftSet.add(x));
        (ev.right_ids || []).forEach(x => rightSet.add(x));
      }
    });
  } else if (kind === "right") {
    rightSet.add(id);
    DATA.collisions.events.forEach(ev => {
      if ((ev.right_ids || []).includes(id)) {
        evSet.add(ev.event_id);
        (ev.left_ids || []).forEach(x => leftSet.add(x));
        (ev.right_ids || []).forEach(x => rightSet.add(x));
      }
    });
  } else if (kind === "entity") {
    entSet.add(id);
    const eAtoms = new Set(DATA.left.atoms.filter(a => a.entity_id === id).map(a => a.atom_id));
    eAtoms.forEach(x => leftSet.add(x));
    DATA.collisions.events.forEach(ev => {
      const hitAtom = (ev.left_ids || []).some(x => eAtoms.has(x));
      const hitRole = ev.speaker_id === id || ev.responder_id === id || (ev.target_ids || []).includes(id);
      if (hitAtom || hitRole) {
        evSet.add(ev.event_id);
        (ev.left_ids || []).forEach(x => leftSet.add(x));
        (ev.right_ids || []).forEach(x => rightSet.add(x));
      }
    });
  }
  DATA.left.atoms.forEach(a => { if (leftSet.has(a.atom_id) && a.entity_id) entSet.add(a.entity_id); });
  return { filtering: true, leftSet, rightSet, evSet, entSet, visibleEvents };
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
  document.querySelectorAll("#etype-strip .chip").forEach(b => {
    const isAll = !b.dataset.etype;
    b.classList.toggle("active", isAll ? activeEventType === "ALL" : b.dataset.etype === activeEventType);
  });
  document.querySelectorAll("#op-strip .chip").forEach(b => {
    const isAll = !b.dataset.op;
    b.classList.toggle("active", isAll ? activeOp === "ALL" : b.dataset.op === activeOp);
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

  // Middle column: Hinge + Entities/Speakers + Right Reality
  const midCol = document.getElementById("mid-col");
  midCol.innerHTML = `
    <div class="hinge-box">
      <div class="kicker">CENTER HINGE · OBJECTIVE</div>
      <p>${esc(DATA.hinge.objective || DATA.hinge.hinge_statement)}</p>
    </div>`;

  if ((DATA.hinge.entities || []).length) {
    const sec = document.createElement("div");
    sec.className = "section-divider";
    if (DATA.hinge.lens === "L2") sec.textContent = "Speakers & Perspective Roles (click to trace)";
    else if (DATA.hinge.lens === "L6") sec.textContent = "Cast Roster (click to trace)";
    else sec.textContent = "Entities (click to trace)";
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
  if (DATA.hinge.lens === "L2") rSec.textContent = "Listener & Perspective Reality (click to trace)";
  else if (DATA.hinge.lens === "L6") rSec.textContent = "Stage & Audience Reality";
  else rSec.textContent = "Right Reality Ledger (click to trace)";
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

  // Right column: Category-Typed Emitted Events
  const eventsCol = document.getElementById("right-events");
  eventsCol.innerHTML = "";
  state.visibleEvents.forEach(ev => {
    const el = document.createElement("article");
    el.className = "card";
    if (state.filtering) {
      if (selectedNode && selectedNode.kind === "event" && selectedNode.id === ev.event_id) el.classList.add("focused");
      else if (state.evSet.has(ev.event_id)) el.classList.add("linked");
      else el.classList.add("dimmed");
    }
    const lChips = (ev.left_ids || []).map(x => `<span class="ref-chip left">${esc(x)}</span>`).join("");
    const rChips = (ev.right_ids || []).map(x => `<span class="ref-chip right">${esc(x)}</span>`).join("");
    const roleChips = [];
    if (ev.speaker_id) roleChips.push(`<span class="ref-chip role">speaker:${esc(ev.speaker_id)}</span>`);
    if (ev.responder_id) roleChips.push(`<span class="ref-chip role">responder:${esc(ev.responder_id)}</span>`);
    if (ev.target_ids && ev.target_ids.length) roleChips.push(`<span class="ref-chip role">targets:${esc(ev.target_ids.join(","))}</span>`);

    el.innerHTML = `
      <div class="card-top">
        <span class="event-id">${esc(ev.event_id)}${ev.axis_id ? " · " + esc(ev.axis_id) : ""}</span>
        <div>
          <span class="tag etype">${esc(ev.event_type)}</span>
          <span class="tag op">${esc(ev.join_operator)}</span>
          ${ev.slot ? `<span class="tag">${esc(ev.slot)}</span>` : ""}
        </div>
      </div>
      <p class="logic-line">${esc(ev.collision_logic)}</p>
      <div class="beat-box">${esc(ev.emitted_beat)}</div>
      <div class="ref-badges">${lChips}${rChips}${roleChips.join("")}</div>`;
    el.onclick = () => toggleSelect("event", ev.event_id);
    eventsCol.appendChild(el);
  });

  // Draft tab
  const draftEl = document.getElementById("right-draft");
  draftEl.innerHTML = "";
  if (DATA.draft_blocks && DATA.draft_blocks.length) {
    DATA.draft_blocks.forEach(blk => {
      const box = document.createElement("article");
      box.className = "draft-block";
      const evTag = blk.events && blk.events.length ? `<span class="tag">${esc(blk.events.join(", "))}</span>` : "";
      box.innerHTML = `<h3><span>${esc(blk.heading)}</span><span>${evTag} <span class="tag">${blk.body.length} chars</span></span></h3><p class="draft-body">${esc(blk.body)}</p>`;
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
    cur_events = []
    pat = re.compile(r"^##\s+\[\d+/\d+\].*$")
    meta_pat = re.compile(r"^>\s*(events|triggers|atoms|meta)\s*:\s*(.*)$", re.IGNORECASE)
    for line in text.splitlines():
        stripped = line.strip()
        if pat.match(stripped):
            if cur_h is not None:
                blocks.append({"heading": cur_h, "body": "\n".join(cur_lines).strip(), "events": cur_events})
            cur_h = stripped
            cur_lines = []
            cur_events = []
        elif cur_h is not None:
            m = meta_pat.match(stripped)
            if m:
                if m.group(1).lower() == "events":
                    cur_events.extend([tok.strip() for tok in re.split(r"[,\s]+", m.group(2).strip()) if tok.strip()])
                continue
            if stripped.startswith("<!--"):
                continue
            cur_lines.append(line)
    if cur_h is not None:
        blocks.append({"heading": cur_h, "body": "\n".join(cur_lines).strip(), "events": cur_events})
    return blocks


def render_atlas(run_dir: Path) -> Path:
    hinge = json.loads((run_dir / "hinge.json").read_text(encoding="utf-8"))
    left = json.loads((run_dir / "left_ledger.json").read_text(encoding="utf-8"))
    right = json.loads((run_dir / "right_reality.json").read_text(encoding="utf-8"))
    collisions = json.loads((run_dir / "collisions.json").read_text(encoding="utf-8"))

    lens = str(hinge.get("lens", "")).strip()
    meta = LENS_EVENT_META.get(lens, {"event_domain": "general", "event_stream_label": "Emitted Events"})
    safe_hinge = {k: v for k, v in hinge.items() if k not in ("forbid_terms", "redact_terms")}
    safe_hinge.setdefault("event_domain", meta["event_domain"])
    safe_hinge.setdefault("event_stream_label", meta["event_stream_label"])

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
    ap = argparse.ArgumentParser(description="Render an offline 3-column Middle-Out Collision Atlas (v2.0).")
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
