"use strict";
/* MusicXML OMR Studio — Stage 1 review demo.
   No external dependencies; works offline / from file:// via embedded fallback data.
   The embedded issues below are the verbatim output of:
     python -m musicxml_qa analyze samples/sample.musicxml
   (regenerate and re-paste if the analyzer output changes). */

const EMBEDDED_ISSUES = [
  {"id":"iss-0ae9dcf8c4fd","rule":"measure_fill_gap","review_priority":"RED","repair_mode":"MANUAL",
   "location":{"part":"P1","measure":"2","staff":"1","voice":"1","onset":"3"},
   "evidence":{"expected_fill":"4","actual_fill":"3","difference":"-1","printed_rests":1,"hidden_rests":0},
   "message":"Measure fill is 3 quarters, expected 4 (gap of 1). Printed rests: 1; hidden rests: 0. Not auto-filled (DR-007)."},
  {"id":"iss-13b26feab1ed","rule":"unclosed_slur","review_priority":"AMBER","repair_mode":"APPROVAL",
   "location":{"part":"P1","measure":"1","staff":"1","voice":"1","onset":"0"},
   "evidence":{"slur_number":"1"},
   "message":"Slur start (number 1) is never closed (dangling/boundary slur — endpoint is reported, never invented)."},
  {"id":"iss-3d87310aec76","rule":"dangling_tie","review_priority":"AMBER","repair_mode":"APPROVAL",
   "location":{"part":"P1","measure":"3","staff":"1","voice":"1","onset":"1"},
   "evidence":{"pitch":["A","4","0"]},
   "message":"Tie start is never closed by a tie stop on the same pitch (dangling tie; possibly a boundary tie into an unprocessed range)."}
];

/* Embedded score model: durations in quarter-note fractions (strings), matching samples/sample.musicxml. */
const EMBEDDED_SCORE = [
  {part:"P1", name:"Upper", measures:[
    {number:"1", notes:[["C5","1"],["D5","1"],["E5","1"],["G5","1"]]},
    {number:"2", notes:[["E5","1"],["D5","1"],["rest","1"]]},
    {number:"3", notes:[["C5","1","chord-root"],["E5","1","chord"],["G5","1","chord"],["A4","2"],["B4","1"]]}]},
  {part:"P2", name:"Lower", measures:[
    {number:"1", notes:[["C3","2"],["G2","2"]]},
    {number:"2", notes:[["E3","2"],["G2","2"]]},
    {number:"3", notes:[["C3","4"]]}]}
];

const state = { issues: EMBEDDED_ISSUES, decisions: {}, selected: 0, score: EMBEDDED_SCORE };

function fracNum(s){ const p=String(s).split("/"); return p.length===2 ? (+p[0])/(+p[1]) : +p[0]; }

function renderScore(){
  const host = document.getElementById("score"); host.innerHTML = "";
  for (const part of state.score){
    const div = document.createElement("div"); div.className = "part";
    div.innerHTML = `<h3>${part.name} (${part.part})</h3>`;
    for (const m of part.measures){
      const row = document.createElement("div"); row.className = "measure";
      row.innerHTML = `<span class="mnum">m.${m.number}</span>`;
      for (const [label, dur, kind] of m.notes){
        const n = document.createElement("span");
        n.className = "note" + (label === "rest" ? " rest" : "") + (kind ? " chord" : "");
        n.style.flexGrow = String(fracNum(dur));
        n.textContent = label === "rest" ? "𝄽 rest" : label;
        n.title = `${label} — duration ${dur} quarter(s)`;
        row.appendChild(n);
      }
      div.appendChild(row);
    }
    host.appendChild(div);
  }
}

/* Try to re-read the real sample next to this page; embedded data stays as fallback (file://, offline). */
async function tryLoadScore(){
  try {
    const res = await fetch("sample.musicxml");
    if (!res.ok) return;
    const xml = new DOMParser().parseFromString(await res.text(), "application/xml");
    if (xml.querySelector("parsererror")) return;
    const parts = [];
    xml.querySelectorAll("part").forEach(part => {
      const measures = [];
      part.querySelectorAll("measure").forEach(meas => {
        const notes = []; let divisions = 4;
        const d = meas.querySelector("attributes divisions"); if (d) divisions = +d.textContent;
        meas.querySelectorAll("note").forEach(n => {
          const dur = (parseInt(n.querySelector("duration")?.textContent || "0", 10) / divisions).toString();
          if (n.querySelector("rest")) notes.push(["rest", dur, ""]);
          else {
            const p = n.querySelector("pitch");
            const label = p ? p.querySelector("step").textContent + p.querySelector("octave").textContent : "?";
            notes.push([label, dur, n.querySelector("chord") ? "chord" : ""]);
          }
        });
        measures.push({number: meas.getAttribute("number"), notes});
      });
      parts.push({part: part.getAttribute("id"), name: part.getAttribute("id") === "P1" ? "Upper" : "Lower", measures});
    });
    if (parts.length) { state.score = parts; renderScore(); }
  } catch (e) { /* offline / file:// — embedded fallback already rendered */ }
}

function priorityRank(p){ return {RED:0, AMBER:1, GREEN:2}[p] ?? 3; }

function renderBoxes(){
  const groups = {AUTO:[], APPROVAL:[], MANUAL:[], UNCLASSIFIED:[]};
  state.issues.forEach(i => groups[i.repair_mode].push(i));
  for (const mode of ["AUTO","APPROVAL","MANUAL"]){
    const box = document.getElementById("box-" + mode.toLowerCase());
    box.querySelector("[data-count]").textContent = groups[mode].length + " item(s)";
    const ul = box.querySelector("ul"); ul.innerHTML = "";
    groups[mode].forEach(i => {
      const li = document.createElement("li");
      li.textContent = `${i.rule} — ${i.location.part} m.${i.location.measure} [${i.review_priority}]`;
      ul.appendChild(li);
    });
  }
  const decided = Object.entries(state.decisions);
  const approved = decided.filter(([,v]) => v === "approved").length;
  const rejected = decided.filter(([,v]) => v === "rejected").length;
  document.getElementById("decision-summary").textContent =
    `Decisions recorded locally (this browser session only — Stage 1 records decisions, it never applies them): approved ${approved}, rejected ${rejected}, undecided ${state.issues.filter(i=>i.repair_mode==="APPROVAL" && !state.decisions[i.id]).length} of ${groups.APPROVAL.length} APPROVAL item(s). UNCLASSIFIED: ${groups.UNCLASSIFIED.length} (shown, never hidden).`;
}

function renderIssues(){
  const ol = document.getElementById("issues"); ol.innerHTML = "";
  const sorted = [...state.issues].sort((a,b) => priorityRank(a.review_priority) - priorityRank(b.review_priority));
  sorted.forEach((issue, idx) => {
    const li = document.createElement("li");
    li.className = `issue ${issue.review_priority}` + (idx === state.selected ? " selected" : "");
    li.id = "issue-" + issue.id; li.tabIndex = -1;
    const loc = issue.location;
    const ev = Object.entries(issue.evidence).map(([k,v]) => `${k}: ${Array.isArray(v) ? v.join("") : v}`).join("\n");
    const fillLine = issue.evidence.expected_fill
      ? `Expected fill ${issue.evidence.expected_fill} quarters vs actual ${issue.evidence.actual_fill} quarters (difference ${issue.evidence.difference}).` : "";
    li.innerHTML = `
      <span class="badge ${issue.review_priority}">● ${issue.review_priority} priority</span>
      <span class="badge mode">${issue.repair_mode}</span>
      <strong>${issue.rule}</strong>
      <div>Location: part ${loc.part}, measure ${loc.measure}, staff ${loc.staff}, voice ${loc.voice}, onset ${loc.onset} quarter(s)</div>
      <details><summary>Evidence &amp; detail (progressive disclosure)</summary>
        <p>${issue.message}</p><p>${fillLine}</p><div class="evidence">${ev}</div>
        <div>Issue id: ${issue.id}</div></details>
      <div class="actions"></div>
      <div class="decision" aria-live="polite"></div>`;
    const actions = li.querySelector(".actions");
    const decisionEl = li.querySelector(".decision");
    const showDecision = () => {
      const d = state.decisions[issue.id];
      decisionEl.textContent = d ? `Your decision: ${d.toUpperCase()} (recorded locally, not applied)` : "";
    };
    if (issue.repair_mode === "APPROVAL"){
      const a = document.createElement("button"); a.textContent = "Approve candidate (a)";
      const r = document.createElement("button"); r.textContent = "Reject candidate (r)";
      a.addEventListener("click", () => decide(issue.id, "approved"));
      r.addEventListener("click", () => decide(issue.id, "rejected"));
      actions.append(a, r);
    } else {
      actions.innerHTML = `<em>No approve/reject: ${issue.repair_mode === "MANUAL"
        ? "a human must supply the missing music in an editor, then re-run analyze."
        : "no candidate fix is offered at Stage 1."}</em>`;
    }
    showDecision();
    li.addEventListener("click", () => { state.selected = idx; renderIssues(); });
    ol.appendChild(li);
  });
}

function decide(id, decision){
  state.decisions[id] = decision;
  renderBoxes(); renderIssues();
}

document.addEventListener("keydown", (e) => {
  if (e.target.matches("input, textarea, summary, button")) return;
  const sorted = [...state.issues].sort((a,b) => priorityRank(a.review_priority) - priorityRank(b.review_priority));
  if (e.key === "j") state.selected = Math.min(state.selected + 1, sorted.length - 1);
  else if (e.key === "k") state.selected = Math.max(state.selected - 1, 0);
  else if (e.key === "a" || e.key === "r"){
    const issue = sorted[state.selected];
    if (issue && issue.repair_mode === "APPROVAL") decide(issue.id, e.key === "a" ? "approved" : "rejected");
    return;
  } else return;
  renderIssues();
  document.getElementById("issue-" + sorted[state.selected].id)?.scrollIntoView({block:"nearest"});
});

/* ---- Phase 2.1 arrangement: divisi + DCT saxophone transpositions (derivative branch only) ---- */
const STEPS = ["C","D","E","F","G","A","B"];
const NATURAL = {C:0, D:2, E:4, F:5, G:7, A:9, B:11};
function parseNote(name){ const m = name.match(/^([A-G])([#b]?)(-?\d)$/); return {step:m[1], alter:m[2]==="#"?1:m[2]==="b"?-1:0, octave:+m[3]}; }
function noteName(step, alter, octave){ return step + (alter>0 ? "#".repeat(alter) : alter<0 ? "b".repeat(-alter) : "") + octave; }
function writtenFromConcert(concert, tuple){
  const [dia, chrom, oct] = tuple;
  const n = parseNote(concert);
  const midi = (n.octave + 1) * 12 + NATURAL[n.step] + n.alter;
  const writtenMidi = midi - (chrom + 12 * oct);
  const pos = n.octave * 7 + STEPS.indexOf(n.step) - dia;
  const step = STEPS[((pos % 7) + 7) % 7];
  for (const octave of [Math.floor(pos / 7), Math.floor(pos / 7) + 1, Math.floor(pos / 7) - 1]){
    const alter = writtenMidi - ((octave + 1) * 12 + NATURAL[step]);
    if (alter >= -2 && alter <= 2) return noteName(step, alter, octave);
  }
  return step + "?";
}
function renderArrangement(){
  /* Concert chord tones from the sample chord (C-E-G), split as divisi. */
  const plan = [
    ["Soprano sax (B♭)", "G4", [-1, -2, 0]],
    ["Alto sax (E♭)", "E4", [-5, -9, 0]],
    ["Tenor sax (B♭)", "C4", [-1, -2, -1]],
    ["Baritone sax (E♭)", "G3", [-5, -9, -1]]
  ];
  const rows = plan.map(([inst, concert, tuple]) =>
    `<tr><td>${inst}</td><td>${concert}</td><td>(${tuple.join(", ")})</td><td><strong>${writtenFromConcert(concert, tuple)}</strong></td></tr>`).join("");
  document.getElementById("arrangement").innerHTML =
    `<table><thead><tr><th>Part</th><th>Concert pitch (from sample chord)</th><th>Transpose (diatonic, chromatic, octave)</th><th>Written pitch</th></tr></thead><tbody>${rows}</tbody></table>
     <p>Derivative Phase 2.1 experiment only — the canonical sample above is unchanged.</p>`;
}

renderScore(); renderBoxes(); renderIssues(); renderArrangement(); tryLoadScore();
