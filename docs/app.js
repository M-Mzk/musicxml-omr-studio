"use strict";
/* MusicXML OMR Studio — v3 "Paper" review demo on REAL experiment data.
   - The staff shows EXP-001's real files, fetched from data/:
     homr_raw.musicxml (homr 1.0.0 raw output, default), the OpenScore
     reference, and the pipeline's corrected.musicxml — switchable via tabs.
     The v2 self-composed sample survives only as an offline/file://
     fallback model (EMBEDDED_MODEL below) when every fetch fails.
   - MusicXML is parsed into an in-memory note model with exact rational
     (fraction) durations in quarter notes — no float time axis. Divisions,
     clefs (treble/alto/tenor/bass), key and time are read from each file.
   - The staff is rendered as real five-line notation with VexFlow (CDN);
     if the CDN fails, the v1 measure grid is shown as a fallback.
   - The 4 measured QA issues of EXP-001 (from data/exp001_summary.json)
     are listed as verdict cards; clicking one highlights its measure on
     the staff with a chrome overlay (the notation itself is never tinted).
   - Notes on the staff are clickable and directly editable; every edit
     re-renders the staff, re-runs the QA checks (a JavaScript port of
     musicxml_qa/analyze.py) and refreshes the issue list live.
   - Edits happen on the in-browser copy only. Export serializes the model
     back to MusicXML and downloads it as a new file.
   Pure logic (model, QA, edits, serialization) is DOM-free so it can be
   exercised headlessly; all DOM work happens in init() in the browser. */

/* ---------- exact rational arithmetic ---------- */
function gcd(a, b){ a = Math.abs(a); b = Math.abs(b); while (b){ const t = a % b; a = b; b = t; } return a || 1; }
function F(n, d){
  d = d === undefined ? 1 : d;
  if (d < 0){ n = -n; d = -d; }
  const g = gcd(n, d);
  return { n: n / g, d: d / g };
}
function fAdd(a, b){ return F(a.n * b.d + b.n * a.d, a.d * b.d); }
function fEq(a, b){ return a.n === b.n && a.d === b.d; }
function fCmp(a, b){ return a.n * b.d - b.n * a.d; }
function fStr(a){ return a.d === 1 ? String(a.n) : a.n + "/" + a.d; }
function fNum(a){ return a.n / a.d; }

const TYPE_QUARTERS = {
  "long": F(16), "breve": F(8), "whole": F(4), "half": F(2), "quarter": F(1),
  "eighth": F(1, 2), "16th": F(1, 4), "32nd": F(1, 8), "64th": F(1, 16)
};
const TYPE_CYCLE = ["whole", "half", "quarter", "eighth", "16th", "32nd"];
function typeQuarters(type, dots){
  const base = TYPE_QUARTERS[type];
  if (!base) return null;
  let total = base, add = base;
  for (let i = 0; i < (dots || 0); i++){ add = F(add.n, add.d * 2); total = fAdd(total, add); }
  return total;
}

/* ---------- pitch helpers ---------- */
const STEPS = ["C", "D", "E", "F", "G", "A", "B"];
const NATURAL = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
function midiOf(step, alter, octave){ return (octave + 1) * 12 + NATURAL[step] + alter; }
function pitchLabel(n){
  if (!n || n.rest) return "rest";
  return n.step + (n.alter > 0 ? "#".repeat(n.alter) : n.alter < 0 ? "b".repeat(-n.alter) : "") + n.octave;
}
function spellMidi(midi, dir){
  const pc = ((midi % 12) + 12) % 12;
  const natPc = { 0: "C", 2: "D", 4: "E", 5: "F", 7: "G", 9: "A", 11: "B" };
  let step, alter;
  if (pc in natPc){ step = natPc[pc]; alter = 0; }
  else if (dir > 0){ step = natPc[pc - 1]; alter = 1; }   /* sharpen the natural below */
  else { step = natPc[pc + 1]; alter = -1; }              /* flatten the natural above */
  const octave = (midi - NATURAL[step] - alter) / 12 - 1;
  return { step, alter, octave };
}
function typeLabel(n){ return n.type + ".".repeat(n.dots || 0); }

/* ---------- note / score model ----------
   Note: { rest, chord, hidden, step, alter, octave, type, dots, dur:{n,d},
           tieStart, tieStop, slurStart:[num], slurStop:[num], staff, voice,
           lastPitch:{step,alter,octave}|null }                                */
function mkNote(o){
  const n = Object.assign({
    rest: false, chord: false, hidden: false,
    step: "C", alter: 0, octave: 4, type: "quarter", dots: 0, dur: F(1),
    tieStart: false, tieStop: false, slurStart: [], slurStop: [], slurs: null,
    staff: "1", voice: "1", lastPitch: null
  }, o);
  /* Ordered slur events (document order, as the Python analyzer reads
     them — a note can carry stop+start for a phrase boundary). Derived
     from slurStart/slurStop when not supplied explicitly. */
  if (!n.slurs)
    n.slurs = [...n.slurStart.map(num => ({ type: "start", number: num })),
               ...n.slurStop.map(num => ({ type: "stop", number: num }))];
  return n;
}
function pitched(step, alter, octave, type, extra){
  return mkNote(Object.assign({ step, alter, octave, type, dur: typeQuarters(type, 0) }, extra || {}));
}
function restNote(type, extra){
  return mkNote(Object.assign({ rest: true, type, dur: typeQuarters(type, 0) }, extra || {}));
}

/* Embedded copy of docs/sample.musicxml (fallback for file:// / offline,
   and the starting model when the fetch of sample.musicxml fails).
   Seeded defects, mirroring the file:
   1. P1 m.2 underfilled (3 of 4 quarters) — measure_fill_gap (RED/MANUAL).
   2. P1 m.3 A4 half note: tie start never stopped — dangling_tie.
   3. P1 m.1: slur number 1 started, never stopped — unclosed_slur.        */
const EMBEDDED_MODEL = {
  title: "MusicXML QA Studio — Seeded Sample (original, self-composed)",
  parts: [
    { id: "P1", name: "Upper",
      attributes: { divisions: 4, fifths: 0, beats: 4, beatType: 4, clefSign: "G", clefLine: 2, hasKey: true, hasClef: true },
      measures: [
        { number: "1", notes: [
          pitched("C", 0, 5, "quarter", { slurStart: ["1"] }),
          pitched("D", 0, 5, "quarter"),
          pitched("E", 0, 5, "quarter"),
          pitched("G", 0, 5, "quarter") ] },
        { number: "2", notes: [
          pitched("E", 0, 5, "quarter"),
          pitched("D", 0, 5, "quarter"),
          restNote("quarter") ] },
        { number: "3", notes: [
          pitched("C", 0, 5, "quarter"),
          pitched("E", 0, 5, "quarter", { chord: true }),
          pitched("G", 0, 5, "quarter", { chord: true }),
          pitched("A", 0, 4, "half", { tieStart: true }),
          pitched("B", 0, 4, "quarter") ] }
      ] },
    { id: "P2", name: "Lower",
      attributes: { divisions: 4, fifths: 0, beats: 4, beatType: 4, clefSign: "F", clefLine: 4, hasKey: true, hasClef: true },
      measures: [
        { number: "1", notes: [ pitched("C", 0, 3, "half"), pitched("G", 0, 2, "half") ] },
        { number: "2", notes: [ pitched("E", 0, 3, "half"), pitched("G", 0, 2, "half") ] },
        { number: "3", notes: [ pitched("C", 0, 3, "whole") ] }
      ] }
  ]
};
function buildEmbeddedModel(){ return JSON.parse(JSON.stringify(EMBEDDED_MODEL)); }

/* ---------- v3: real EXP-001 data sources & part labels ----------
   homr names every part "Voice"; the reference file carries the real
   instrument names. When a file's part names are missing or all
   identical, fall back to the canonical quartet labels by position
   (which is exactly what the reference file says for P1..P4). */
const CANONICAL_PART_NAMES = ["Violin 1", "Violin 2", "Viola", "Violoncello"];
function normalizePartNames(model){
  const names = model.parts.map(p => p.name);
  const generic = names.every(n => !n || n === "Voice") || new Set(names).size < names.length;
  model.parts.forEach((part, i) => {
    part.displayName = (!generic && part.name) ? part.name
      : (CANONICAL_PART_NAMES[i] || part.name || part.id);
  });
  return model;
}
function partLabel(part){ return part ? (part.displayName || part.name || part.id) : ""; }

const SOURCES = {
  omr:       { url: "data/homr_raw.musicxml",        file: "homr_raw.musicxml",
               note: "表示中：homr_raw.musicxml（homr の生出力）。音符をクリックすると直接編集できます。" },
  reference: { url: "data/reference_m1-8.musicxml",  file: "reference_m1-8.musicxml",
               note: "表示中：reference_m1-8.musicxml（正解譜・OpenScore, CC0）。OMR 出力と見比べてください。" },
  corrected: { url: "data/corrected.musicxml",       file: "corrected.musicxml",
               note: "表示中：corrected.musicxml（制約ベース修正の出力。EXP-001 では変更 0 件・QA は 4 件のまま — 正直な実測です）。" }
};

/* Embedded fallback for data/exp001_summary.json (used on file:// or if
   the fetch fails). Values copied exactly from
   experiments/exp001_out/results.json — floats unrounded. */
const EXP001_FALLBACK = {
  experiment: "EXP-001",
  omr: { engine: "homr", version: "1.0.0", status: "reused-existing", elapsed_seconds: null },
  compare_raw: { candidate_events: 93, reference_events: 93, tp: 81, fp: 12, fn: 12,
    precision: 0.8709677419354839, recall: 0.8709677419354839, f1: 0.8709677419354839 },
  qa_raw: { issue_count: 4, issues: [
    { id: "iss-e52048df7970", rule: "measure_fill_overlap", review_priority: "RED", repair_mode: "MANUAL",
      location: { part: "P4", measure: "3", staff: "1", voice: "1", onset: "7/2" },
      evidence: { expected_fill: "3", actual_fill: "7/2", difference: "1/2", printed_rests: 0, hidden_rests: 0 },
      message: "Measure fill is 7/2 quarters, expected 3 (overlap of 1/2). Printed rests: 0; hidden rests: 0. Not auto-filled (DR-007)." },
    { id: "iss-f00d01f5b25f", rule: "measure_fill_gap", review_priority: "RED", repair_mode: "MANUAL",
      location: { part: "P4", measure: "4", staff: "1", voice: "1", onset: "2" },
      evidence: { expected_fill: "3", actual_fill: "2", difference: "-1", printed_rests: 3, hidden_rests: 0 },
      message: "Measure fill is 2 quarters, expected 3 (gap of 1). Printed rests: 3; hidden rests: 0. Not auto-filled (DR-007)." },
    { id: "iss-46b266a4188d", rule: "measure_fill_overlap", review_priority: "RED", repair_mode: "MANUAL",
      location: { part: "P4", measure: "5", staff: "1", voice: "1", onset: "7/2" },
      evidence: { expected_fill: "3", actual_fill: "7/2", difference: "1/2", printed_rests: 3, hidden_rests: 0 },
      message: "Measure fill is 7/2 quarters, expected 3 (overlap of 1/2). Printed rests: 3; hidden rests: 0. Not auto-filled (DR-007)." },
    { id: "iss-a3302e557ae3", rule: "measure_fill_gap", review_priority: "RED", repair_mode: "MANUAL",
      location: { part: "P4", measure: "6", staff: "1", voice: "1", onset: "2" },
      evidence: { expected_fill: "3", actual_fill: "2", difference: "-1", printed_rests: 0, hidden_rests: 0 },
      message: "Measure fill is 2 quarters, expected 3 (gap of 1). Printed rests: 0; hidden rests: 0. Not auto-filled (DR-007)." }
  ] }
};

/* ---------- MusicXML parsing (browser DOMParser) ---------- */
function parseScoreXml(xmlText){
  const xml = new DOMParser().parseFromString(xmlText, "application/xml");
  if (xml.querySelector("parsererror")) return null;
  const names = {};
  xml.querySelectorAll("part-list > score-part").forEach(sp => {
    names[sp.getAttribute("id")] = sp.querySelector("part-name")?.textContent || sp.getAttribute("id");
  });
  const title = xml.querySelector("work-title")?.textContent || "Untitled";
  const parts = [];
  xml.querySelectorAll("score-partwise > part").forEach(partEl => {
    const part = { id: partEl.getAttribute("id"), name: names[partEl.getAttribute("id")] || partEl.getAttribute("id"),
                   attributes: null, measures: [] };
    let divisions = null;
    partEl.querySelectorAll("measure").forEach(measEl => {
      const attrs = measEl.querySelector("attributes");
      if (attrs){
        const dv = attrs.querySelector("divisions");
        if (dv) divisions = parseInt(dv.textContent, 10);
        if (!part.attributes){
          const time = attrs.querySelector("time");
          const clef = attrs.querySelector("clef");
          part.attributes = {
            divisions: divisions || 4,
            fifths: attrs.querySelector("key fifths") ? parseInt(attrs.querySelector("key fifths").textContent, 10) : 0,
            beats: time ? parseInt(time.querySelector("beats").textContent, 10) : 4,
            beatType: time ? parseInt(time.querySelector("beat-type").textContent, 10) : 4,
            clefSign: clef ? clef.querySelector("sign").textContent : "G",
            clefLine: clef && clef.querySelector("line") ? parseInt(clef.querySelector("line").textContent, 10) : 2,
            hasKey: !!attrs.querySelector("key"),
            hasClef: !!clef
          };
        }
      }
      const div = (part.attributes && part.attributes.divisions) || divisions || 4;
      const notes = [];
      measEl.querySelectorAll("note").forEach(nEl => {
        if (nEl.querySelector("grace")) return; /* grace notes are out of demo scope */
        const durRaw = nEl.querySelector("duration");
        const dur = durRaw ? F(parseInt(durRaw.textContent, 10), div) : F(0);
        const tieTypes = new Set();
        nEl.querySelectorAll("tie").forEach(t => tieTypes.add(t.getAttribute("type")));
        const slurStart = [], slurStop = [];
        const notations = nEl.querySelector("notations");
        if (notations){
          notations.querySelectorAll("tied").forEach(t => tieTypes.add(t.getAttribute("type")));
          notations.querySelectorAll("slur").forEach(s => {
            (s.getAttribute("type") === "start" ? slurStart : slurStop).push(s.getAttribute("number") || "1");
          });
        }
        /* slur events in document order (a note may stop one slur and
           start the next — order decides, as in the Python analyzer) */
        const slurs = [];
        if (notations)
          notations.querySelectorAll("slur").forEach(s =>
            slurs.push({ type: s.getAttribute("type"), number: s.getAttribute("number") || "1" }));
        const p = nEl.querySelector("pitch");
        notes.push(mkNote({
          rest: !!nEl.querySelector("rest"),
          chord: !!nEl.querySelector("chord"),
          hidden: nEl.getAttribute("print-object") === "no",
          step: p ? p.querySelector("step").textContent : "C",
          alter: p && p.querySelector("alter") ? parseInt(p.querySelector("alter").textContent, 10) : 0,
          octave: p ? parseInt(p.querySelector("octave").textContent, 10) : 4,
          type: nEl.querySelector("type")?.textContent || "quarter",
          dots: nEl.querySelectorAll("dot").length,
          dur,
          tieStart: tieTypes.has("start"), tieStop: tieTypes.has("stop"),
          slurStart, slurStop, slurs,
          staff: nEl.querySelector("staff")?.textContent || "1",
          voice: nEl.querySelector("voice")?.textContent || "1"
        }));
      });
      part.measures.push({ number: measEl.getAttribute("number"), notes });
    });
    parts.push(part);
  });
  return parts.length ? { title, parts } : null;
}

/* Onsets (quarter-note fractions) of the notes of one measure, per staff/voice. */
function measureOnsets(measure){
  const cursors = {}, lastOnset = {}, onsets = [];
  measure.notes.forEach(note => {
    const key = note.staff + "|" + note.voice;
    let onset;
    if (note.chord && lastOnset[key] !== undefined){ onset = lastOnset[key]; }
    else {
      onset = cursors[key] || F(0);
      cursors[key] = fAdd(onset, note.dur);
      lastOnset[key] = onset;
    }
    onsets.push(onset);
  });
  return onsets;
}

/* ---------- QA: JavaScript port of musicxml_qa/analyze.py (Stage 1) ----------
   Same rules, same two axes, same messages. AUTO never appears: the
   whitelist is empty by contract. Issue ids are a deterministic hash of
   rule + location + evidence (session-stable; the hash function differs
   from the Python sha256, so ids are not byte-identical to the CLI's). */
const RULE_CLASS = {
  "measure_fill_gap": ["RED", "MANUAL"],
  "measure_fill_overlap": ["RED", "MANUAL"],
  "dangling_tie": ["AMBER", "APPROVAL"],
  "tie_stop_without_start": ["AMBER", "APPROVAL"],
  "unclosed_slur": ["AMBER", "APPROVAL"],
  "slur_stop_without_start": ["AMBER", "APPROVAL"],
  "duration_type_mismatch": ["AMBER", "UNCLASSIFIED"],
  "missing_time_signature": ["RED", "UNCLASSIFIED"],
  "missing_key_signature": ["AMBER", "UNCLASSIFIED"],
  "missing_clef": ["AMBER", "UNCLASSIFIED"],
  "missing_divisions": ["RED", "UNCLASSIFIED"]
};
function stableStringify(o){
  if (Array.isArray(o)) return "[" + o.map(stableStringify).join(",") + "]";
  if (o && typeof o === "object")
    return "{" + Object.keys(o).sort().map(k => JSON.stringify(k) + ":" + stableStringify(o[k])).join(",") + "}";
  return JSON.stringify(o);
}
function hashHex(str){
  let a = 0x811c9dc5, b = 0x811c9dc5 ^ 0x9e3779b9;
  for (let i = 0; i < str.length; i++){
    const c = str.charCodeAt(i);
    a = Math.imul(a ^ c, 0x01000193) >>> 0;
    b = Math.imul(b ^ c, 0x85ebca6b) >>> 0;
  }
  return a.toString(16).padStart(8, "0") + b.toString(16).padStart(8, "0");
}
function makeIssue(rule, partId, measure, staff, voice, onset, evidence, message){
  const [priority, mode] = RULE_CLASS[rule] || ["AMBER", "UNCLASSIFIED"];
  const location = { part: partId, measure, staff, voice, onset };
  const id = "iss-" + hashHex(stableStringify({ rule, location, evidence })).slice(0, 12);
  return { id, rule, review_priority: priority, repair_mode: mode, location, evidence, message };
}

function runQA(model){
  const issues = [];
  for (const part of model.parts){
    const attrs = part.attributes;
    const pendingTies = new Map();  /* pitchKey|staff|voice -> location */
    const openSlurs = new Map();    /* number -> location */
    part.measures.forEach((measure, mIdx) => {
      const mnum = measure.number || String(mIdx + 1);
      if (mIdx === 0){
        const base = [part.id, mnum, null, null, "0"];
        if (!attrs || !attrs.beats)
          issues.push(makeIssue("missing_time_signature", ...base,
            { expected: "time signature in first measure", actual: null }, "No time signature found for this part."));
        if (!attrs || !attrs.hasKey)
          issues.push(makeIssue("missing_key_signature", ...base,
            { expected: "key signature in first measure", actual: null }, "No key signature found for this part."));
        if (!attrs || !attrs.hasClef)
          issues.push(makeIssue("missing_clef", ...base,
            { expected: "clef in first measure", actual: null }, "No clef found for this part."));
      }
      const onsets = measureOnsets(measure);
      const ends = {};  /* staff|voice -> end fraction */
      measure.notes.forEach((note, ni) => {
        const key = note.staff + "|" + note.voice;
        const onset = onsets[ni];
        if (!note.chord) ends[key] = fAdd(onset, note.dur);
        /* duration vs notated type/dot consistency */
        const expectedDur = typeQuarters(note.type, note.dots);
        if (expectedDur && !fEq(note.dur, expectedDur)){
          issues.push(makeIssue("duration_type_mismatch", part.id, mnum, note.staff, note.voice, fStr(onset),
            { duration_quarters: fStr(note.dur), type: note.type, dots: note.dots, expected_quarters: fStr(expectedDur) },
            `Duration ${fStr(note.dur)} quarters does not match type '${note.type}' with ${note.dots} dot(s) (expected ${fStr(expectedDur)}).`));
        }
        /* slurs in document order (stop+start on one note is a phrase
           boundary: the stop closes the old slur before the start opens
           the new one — exactly as the Python analyzer processes them) */
        for (const slur of note.slurs || []){
          if (slur.type === "start") openSlurs.set(slur.number, [part.id, mnum, note.staff, note.voice, onset]);
          else if (openSlurs.has(slur.number)) openSlurs.delete(slur.number);
          else issues.push(makeIssue("slur_stop_without_start", part.id, mnum, note.staff, note.voice, fStr(onset),
            { slur_number: slur.number }, `Slur stop (number ${slur.number}) has no matching start.`));
        }
        /* ties: stop is processed before start on the same note (as in the Python analyzer) */
        const pkey = note.rest ? null : [note.step, String(note.octave), String(note.alter)];
        const tkey = pkey ? pkey.join("") + "|" + note.staff + "|" + note.voice : null;
        if (note.tieStop){
          if (tkey && pendingTies.has(tkey)) pendingTies.delete(tkey);
          else if (!note.rest)
            issues.push(makeIssue("tie_stop_without_start", part.id, mnum, note.staff, note.voice, fStr(onset),
              { pitch: pkey }, "Tie stop has no matching tie start on the same pitch."));
        }
        if (note.tieStart && !note.rest && tkey)
          pendingTies.set(tkey, { loc: [part.id, mnum, note.staff, note.voice, onset], pitch: pkey });
      });
      /* measure fill per staff/voice — rests are counted, never invented */
      if (attrs && attrs.beats && attrs.beatType){
        const expected = F(attrs.beats * 4, attrs.beatType);
        for (const key of Object.keys(ends).sort()){
          const fill = ends[key];
          if (fEq(fill, expected)) continue;
          const [staff, voice] = key.split("|");
          const inVoice = n => n.staff === staff && n.voice === voice;
          const printed = measure.notes.filter(n => n.rest && inVoice(n) && !n.hidden).length;
          const hidden = measure.notes.filter(n => n.rest && inVoice(n) && n.hidden).length;
          const gap = fCmp(fill, expected) < 0;
          const diff = F(Math.abs(fill.n * expected.d - expected.n * fill.d), fill.d * expected.d);
          issues.push(makeIssue(gap ? "measure_fill_gap" : "measure_fill_overlap",
            part.id, mnum, staff, voice, fStr(fill),
            { expected_fill: fStr(expected), actual_fill: fStr(fill),
              difference: (gap ? "-" : "") + (fStr(diff) === "0" ? "0" : fStr(diff)),
              printed_rests: printed, hidden_rests: hidden },
            `Measure fill is ${fStr(fill)} quarters, expected ${fStr(expected)} (${gap ? "gap" : "overlap"} of ${fStr(diff)}). Printed rests: ${printed}; hidden rests: ${hidden}. Not auto-filled (DR-007).`));
        }
      }
    });
    for (const pending of [...pendingTies.values()].sort((a, b) => String(a.loc).localeCompare(String(b.loc)))){
      const loc = pending.loc;
      issues.push(makeIssue("dangling_tie", loc[0], loc[1], loc[2], loc[3], fStr(loc[4]),
        { pitch: pending.pitch },
        "Tie start is never closed by a tie stop on the same pitch (dangling tie; possibly a boundary tie into an unprocessed range)."));
    }
    for (const [num, loc] of [...openSlurs.entries()].sort((a, b) => String(a[0]).localeCompare(String(b[0])))){
      issues.push(makeIssue("unclosed_slur", loc[0], loc[1], loc[2], loc[3], fStr(loc[4]),
        { slur_number: num },
        `Slur start (number ${num}) is never closed (dangling/boundary slur — endpoint is reported, never invented).`));
    }
  }
  const order = { RED: 0, AMBER: 1, GREEN: 2 };
  issues.sort((a, b) =>
    (order[a.review_priority] - order[b.review_priority]) ||
    String(a.location.part).localeCompare(String(b.location.part)) ||
    ((parseInt(a.location.measure, 10) || 0) - (parseInt(b.location.measure, 10) || 0)) ||
    String(a.location.staff).localeCompare(String(b.location.staff)) ||
    String(a.location.voice).localeCompare(String(b.location.voice)) ||
    String(a.location.onset).localeCompare(String(b.location.onset)) ||
    a.rule.localeCompare(b.rule) || a.id.localeCompare(b.id));
  return issues;
}

/* ---------- direct edits (pure operations on a note; return a description) ---------- */
function opPitch(note, dir){
  if (note.rest) return null;
  const before = pitchLabel(note);
  const s = spellMidi(midiOf(note.step, note.alter, note.octave) + dir, dir);
  note.step = s.step; note.alter = s.alter; note.octave = s.octave;
  return `音高 ${before} → ${pitchLabel(note)}`;
}
function opCycleDuration(note){
  const before = typeLabel(note) + ` (${fStr(note.dur)})`;
  const i = TYPE_CYCLE.indexOf(note.type);
  note.type = TYPE_CYCLE[(i + 1) % TYPE_CYCLE.length];
  note.dots = 0;
  note.dur = typeQuarters(note.type, 0);
  return `音価 ${before} → ${typeLabel(note)} (${fStr(note.dur)})`;
}
function opToggleRest(note){
  if (note.rest){
    note.rest = false;
    if (note.lastPitch){ note.step = note.lastPitch.step; note.alter = note.lastPitch.alter; note.octave = note.lastPitch.octave; }
    return `休符 → 音符 ${pitchLabel(note)}`;
  }
  const before = pitchLabel(note);
  note.lastPitch = { step: note.step, alter: note.alter, octave: note.octave };
  note.rest = true; note.tieStart = false; note.tieStop = false;
  return `音符 ${before} → 休符`;
}
function opToggleTie(note, which){
  if (note.rest) return null;
  note[which] = !note[which];
  return `${which === "tieStart" ? "タイ（開始）" : "タイ（終了）"}を${note[which] ? "付けた" : "外した"}`;
}

/* ---------- serialization back to MusicXML (sample constructs only) ---------- */
function esc(s){ return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
function lcm(a, b){ return a / gcd(a, b) * b; }
function serializeModel(model){
  const out = [];
  out.push('<?xml version="1.0" encoding="UTF-8"?>');
  out.push('<score-partwise version="4.0">');
  out.push(`  <work><work-title>${esc(model.title)}</work-title></work>`);
  out.push('  <part-list>');
  for (const part of model.parts)
    out.push(`    <score-part id="${esc(part.id)}"><part-name>${esc(part.name)}</part-name></score-part>`);
  out.push('  </part-list>');
  for (const part of model.parts){
    const attrs = part.attributes || { divisions: 4, fifths: 0, beats: 4, beatType: 4, clefSign: "G", clefLine: 2 };
    /* divisions must make every duration an integer tick count */
    let divisions = 1;
    for (const meas of part.measures) for (const n of meas.notes) divisions = lcm(divisions, n.dur.d);
    out.push(`  <part id="${esc(part.id)}">`);
    part.measures.forEach((meas, mi) => {
      out.push(`    <measure number="${esc(meas.number)}">`);
      if (mi === 0){
        out.push('      <attributes>');
        out.push(`        <divisions>${divisions}</divisions>`);
        out.push(`        <key><fifths>${attrs.fifths}</fifths></key>`);
        out.push(`        <time><beats>${attrs.beats}</beats><beat-type>${attrs.beatType}</beat-type></time>`);
        out.push(`        <clef><sign>${attrs.clefSign}</sign><line>${attrs.clefLine}</line></clef>`);
        out.push('      </attributes>');
      }
      for (const n of meas.notes){
        const ticks = n.dur.n * divisions / n.dur.d;
        let s = '      <note>';
        if (n.chord) s += '<chord/>';
        if (n.rest) s += '<rest/>';
        else {
          s += `<pitch><step>${n.step}</step>`;
          if (n.alter) s += `<alter>${n.alter}</alter>`;
          s += `<octave>${n.octave}</octave></pitch>`;
        }
        s += `<duration>${ticks}</duration>`;
        if (n.tieStop) s += '<tie type="stop"/>';
        if (n.tieStart) s += '<tie type="start"/>';
        s += `<voice>${n.voice}</voice><type>${n.type}</type>`;
        for (let d = 0; d < (n.dots || 0); d++) s += '<dot/>';
        if (!n.rest && n.alter) s += `<accidental>${n.alter > 0 ? "sharp" : "flat"}</accidental>`;
        s += `<staff>${n.staff}</staff>`;
        const notations = [];
        if (n.tieStop) notations.push('<tied type="stop"/>');
        if (n.tieStart) notations.push('<tied type="start"/>');
        for (const num of n.slurStart) notations.push(`<slur type="start" number="${num}"/>`);
        for (const num of n.slurStop) notations.push(`<slur type="stop" number="${num}"/>`);
        if (notations.length) s += `<notations>${notations.join("")}</notations>`;
        s += '</note>';
        out.push(s);
      }
      out.push('    </measure>');
    });
    out.push('  </part>');
  }
  out.push('</score-partwise>');
  return out.join("\n") + "\n";
}

/* ================= browser layer (DOM) ================= */
const state = {
  model: normalizePartNames(buildEmbeddedModel()),
  issues: [], decisions: {}, selected: 0,
  selectedNote: null,   /* {partIdx, measureIdx, noteIdx} */
  editLog: [],
  vfMap: [],            /* rendered note groups -> model notes */
  measureBoxes: [],     /* {partIdx, partId, measure, div, x, width} per rendered measure */
  source: "omr",        /* which of SOURCES is on the staff */
  summary: EXP001_FALLBACK,
  highlight: null,      /* {partId, measure} from a clicked EXP-001 issue */
  activeIssueId: null
};

function priorityRank(p){ return { RED: 0, AMBER: 1, GREEN: 2 }[p] ?? 3; }
function sortedIssues(){ return [...state.issues].sort((a, b) => priorityRank(a.review_priority) - priorityRank(b.review_priority)); }

function pushLog(text, cls){
  state.editLog.push(text);
  const ol = document.getElementById("edit-log");
  if (ol){ const li = document.createElement("li"); li.textContent = text; if (cls) li.className = cls; ol.appendChild(li); }
}

/* Re-run QA; when triggered by an edit, issues that vanished are logged as resolved. */
function recomputeIssues(fromEdit){
  const before = new Map(state.issues.map(i => [i.id, i]));
  state.issues = runQA(state.model);
  if (fromEdit){
    const now = new Set(state.issues.map(i => i.id));
    for (const [id, iss] of before)
      if (!now.has(id))
        pushLog(`解決: ${iss.rule} — ${iss.location.part} m.${iss.location.measure}（直接編集により解消）`, "resolved");
  }
  if (state.selected >= state.issues.length) state.selected = Math.max(0, state.issues.length - 1);
  renderBoxes(); renderIssues();
}

function afterEdit(){
  renderStaff();
  renderEditPanel();
  recomputeIssues(true);
}

/* ---------- v1 measure-grid fallback (kept: shown if VexFlow CDN fails) ---------- */
function renderGrid(){
  const host = document.getElementById("score"); if (!host) return;
  host.innerHTML = "";
  for (const part of state.model.parts){
    const div = document.createElement("div"); div.className = "part";
    div.innerHTML = `<h3>${partLabel(part)} (${part.id})</h3>`;
    for (const m of part.measures){
      const row = document.createElement("div"); row.className = "measure";
      row.innerHTML = `<span class="mnum">m.${m.number}</span>`;
      for (const note of m.notes){
        const n = document.createElement("span");
        n.className = "note" + (note.rest ? " rest" : "") + (note.chord ? " chord" : "");
        n.style.flexGrow = String(fNum(note.dur));
        n.textContent = note.rest ? "𝄽 rest" : pitchLabel(note);
        n.title = `${note.rest ? "rest" : pitchLabel(note)} — duration ${fStr(note.dur)} quarter(s)`;
        row.appendChild(n);
      }
      div.appendChild(row);
    }
    host.appendChild(div);
  }
}
function showFallback(reason){
  const staff = document.getElementById("staff");
  const fb = document.getElementById("staff-fallback");
  if (staff) staff.hidden = true;
  if (fb) fb.hidden = false;
  const msg = document.getElementById("staff-fallback-msg");
  if (msg) msg.textContent = reason + " 代替として v1 の小節グリッドを表示しています（直接編集はできませんが、QA の issue は下で確認できます）。";
  renderGrid();
}

/* ---------- VexFlow staff rendering with clickable notes ---------- */
function clefName(part){
  const a = part.attributes;
  if (!a) return "treble";
  if (a.clefSign === "F") return "bass";
  if (a.clefSign === "C") return a.clefLine === 4 ? "tenor" : "alto";
  return "treble";
}
const REST_KEY = { treble: "b/4", bass: "d/3", alto: "b/3", tenor: "d/4" };
const KEY_SIG = { "-7": "Cb", "-6": "Gb", "-5": "Db", "-4": "Ab", "-3": "Eb", "-2": "Bb", "-1": "F",
                  "0": "C", "1": "G", "2": "D", "3": "A", "4": "E", "5": "B", "6": "F#", "7": "C#" };
const DUR_LETTER = { whole: "w", half: "h", quarter: "q", eighth: "8", "16th": "16", "32nd": "32", "64th": "64" };

function groupNotes(notes){
  const groups = [];
  notes.forEach((note, idx) => {
    if (note.chord && groups.length) groups[groups.length - 1].idxs.push(idx);
    else groups.push({ idxs: [idx] });
  });
  return groups;
}

function makeStaveNote(VF, part, measure, group){
  const clef = clefName(part);
  const first = measure.notes[group.idxs[0]];
  const durLetter = DUR_LETTER[first.type] || "q";
  let sn;
  if (first.rest){
    sn = new VF.StaveNote({ clef, keys: [REST_KEY[clef] || "b/4"], duration: durLetter, type: "r" });
  } else {
    const keys = group.idxs.map(i => {
      const n = measure.notes[i];
      return n.step.toLowerCase() + (n.alter > 0 ? "#".repeat(n.alter) : n.alter < 0 ? "b".repeat(-n.alter) : "") + "/" + n.octave;
    });
    sn = new VF.StaveNote({ clef, keys, duration: durLetter, auto_stem: true });
    group.idxs.forEach((noteIdx, ki) => {
      const n = measure.notes[noteIdx];
      if (n.alter !== 0) sn.addModifier(new VF.Accidental(n.alter > 0 ? "#" : "b"), ki);
    });
  }
  if (first.dots > 0 && VF.Dot) VF.Dot.buildAndAttach([sn], { all: true });
  const labels = [];
  if (group.idxs.some(i => measure.notes[i].tieStart)) labels.push("tie");
  if (group.idxs.some(i => measure.notes[i].slurStart.length)) labels.push("slur");
  if (labels.length && VF.Annotation)
    sn.addModifier(new VF.Annotation(labels.join(" + "))
      .setVerticalJustification(VF.Annotation.VerticalJustify.TOP), 0);
  return sn;
}

function drawTies(VF, ctx, measure, groups, vfNotes){
  groups.forEach((g, gi) => {
    if (gi + 1 >= groups.length) return;
    g.idxs.forEach((noteIdx, ki) => {
      const n = measure.notes[noteIdx];
      if (!n.tieStart || n.rest) return;
      const next = groups[gi + 1];
      const kj = next.idxs.findIndex(j => {
        const m = measure.notes[j];
        return m.tieStop && !m.rest && m.step === n.step && m.alter === n.alter && m.octave === n.octave;
      });
      if (kj >= 0){
        try {
          new VF.StaveTie({ first_note: vfNotes[gi], last_note: vfNotes[gi + 1],
                            first_indexes: [ki], last_indexes: [kj] }).setContext(ctx).draw();
        } catch (e) { /* tie curve is decorative; the text label already marks it */ }
      }
    });
  });
}

function entryIsSelected(entry){
  const s = state.selectedNote;
  return !!s && s.partIdx === entry.partIdx && s.measureIdx === entry.measureIdx && entry.noteIdxs.includes(s.noteIdx);
}

function attachClickHandlers(){
  for (const entry of state.vfMap){
    let el = null;
    try { el = entry.staveNote.getSvgElement ? entry.staveNote.getSvgElement() : null; } catch (e) { el = null; }
    if (!el && entry.staveNote.getAttrs){
      const id = entry.staveNote.getAttrs().id;
      if (id) el = document.getElementById(id);
    }
    if (el){
      el.classList.add("vf-note");
      el.addEventListener("click", () => selectNote(entry.partIdx, entry.measureIdx, entry.noteIdxs[0]));
    } else {
      /* Fallback: transparent hit box over the note's staff position. */
      const box = document.createElement("div");
      box.className = "note-hitbox";
      const x = entry.staveNote.getAbsoluteX ? entry.staveNote.getAbsoluteX() : entry.x0;
      box.style.left = (x - 6) + "px";
      box.style.top = ((entry.stave.getYForLine ? entry.stave.getYForLine(0) : 30) - 28) + "px";
      box.style.width = "34px"; box.style.height = "118px";
      box.title = "音符を選択";
      box.addEventListener("click", () => selectNote(entry.partIdx, entry.measureIdx, entry.noteIdxs[0]));
      entry.div.appendChild(box);
    }
  }
}

/* Chrome overlays on the sheet: measure highlight (from a clicked
   EXP-001 issue) and the selection ring. The notation glyphs themselves
   are never recolored — colour lives in the UI chrome only. */
function drawOverlays(){
  for (const box of state.measureBoxes){
    if (state.highlight && box.partIdx === state.highlight.partIdx && String(box.measure) === String(state.highlight.measure)){
      const hl = document.createElement("div");
      hl.className = "measure-highlight";
      hl.style.left = box.x + "px"; hl.style.width = box.width + "px";
      hl.style.top = "16px"; hl.style.height = "118px";
      box.div.appendChild(hl);
      const tag = document.createElement("div");
      tag.className = "measure-highlight-label";
      tag.textContent = "RED · 要確認 m." + box.measure;
      tag.style.left = (box.x + 6) + "px"; tag.style.top = "0px";
      box.div.appendChild(tag);
    }
  }
  const sel = state.selectedNote;
  if (sel){
    const entry = state.vfMap.find(e => e.partIdx === sel.partIdx && e.measureIdx === sel.measureIdx && e.noteIdxs.includes(sel.noteIdx));
    if (entry){
      const ring = document.createElement("div");
      ring.className = "note-ring";
      const x = entry.staveNote.getAbsoluteX ? entry.staveNote.getAbsoluteX() : entry.x0;
      const top = entry.stave.getYForLine ? entry.stave.getYForLine(2) : 46;
      ring.style.left = (x - 11) + "px"; ring.style.top = (top - 13) + "px";
      ring.style.width = "26px"; ring.style.height = "26px";
      entry.div.appendChild(ring);
    }
  }
}

function vexFlowGlobal(){
  // VexFlow 4.2.2's UMD build exposes the library as window.Vex (with all
  // classes at the root, plus a .Flow namespace) — NOT as window.VexFlow.
  // Checking only window.VexFlow was the bug behind the false "CDN failed"
  // fallback. Accept every known shape.
  if (window.VexFlow && window.VexFlow.Renderer) return window.VexFlow;
  if (window.Vex && window.Vex.Renderer) return window.Vex;
  if (window.Vex && window.Vex.Flow && window.Vex.Flow.Renderer) return window.Vex.Flow;
  return null;
}

const MEASURES_PER_ROW = 4;
function renderStaff(){
  const host = document.getElementById("staff");
  if (!host) return;
  const VF = vexFlowGlobal();
  if (!VF){
    // One retry from the alternate CDN, then the honest fallback.
    if (!renderStaff._retried){
      renderStaff._retried = true;
      const s = document.createElement("script");
      s.src = "https://unpkg.com/vexflow@4.2.2/build/cjs/vexflow.js";
      s.onload = () => renderStaff();
      s.onerror = () => showFallback("VexFlow（五線譜描画ライブラリ）の CDN 読み込みに失敗しました。");
      document.head.appendChild(s);
      return;
    }
    showFallback("VexFlow（五線譜描画ライブラリ）の CDN 読み込みに失敗しました。"); return;
  }
  try {
    host.innerHTML = "";
    host.hidden = false;
    document.getElementById("staff-fallback").hidden = true;
    state.vfMap = [];
    state.measureBoxes = [];
    state.model.parts.forEach((part, pi) => {
      const wrap = document.createElement("div"); wrap.className = "staff-part";
      const head = document.createElement("div"); head.className = "staff-head";
      const first = part.measures.length ? part.measures[0].number : "1";
      const last = part.measures.length ? part.measures[part.measures.length - 1].number : first;
      head.innerHTML = `<span class="part"></span><span class="pg">m. ${first}–${last}</span>`;
      head.querySelector(".part").textContent = `${partLabel(part)} (${part.id})`;
      wrap.appendChild(head);
      host.appendChild(wrap);
      /* rows of MEASURES_PER_ROW measures, one SVG per row */
      for (let rowStart = 0; rowStart < part.measures.length; rowStart += MEASURES_PER_ROW){
        const rowMeasures = part.measures.slice(rowStart, rowStart + MEASURES_PER_ROW);
        const widths = rowMeasures.map((_, ri) => (rowStart + ri === 0 ? 330 : 250));
        const totalW = widths.reduce((a, b) => a + b, 0) + 10;
        const div = document.createElement("div"); div.className = "staff-svg";
        wrap.appendChild(div);
        const renderer = new VF.Renderer(div, VF.Renderer.Backends.SVG);
        renderer.resize(totalW, 150);
        const ctx = renderer.getContext();
        let x = 5;
        rowMeasures.forEach((meas, ri) => {
          const mi = rowStart + ri;
          const stave = new VF.Stave(x, 28, widths[ri]);
          if (mi === 0){
            stave.addClef(clefName(part));
            const sig = part.attributes ? KEY_SIG[String(part.attributes.fifths)] : null;
            if (sig && part.attributes.hasKey){ try { stave.addKeySignature(sig); } catch (e) { /* decorative */ } }
            if (part.attributes) stave.addTimeSignature(`${part.attributes.beats}/${part.attributes.beatType}`);
          }
          stave.setContext(ctx).draw();
          state.measureBoxes.push({ partIdx: pi, measure: meas.number, div, x, width: widths[ri] });
          const groups = groupNotes(meas.notes);
          const vfNotes = groups.map(g => makeStaveNote(VF, part, meas, g));
          if (vfNotes.length){
            const voice = new VF.Voice({
              num_beats: part.attributes ? part.attributes.beats : 4,
              beat_value: part.attributes ? part.attributes.beatType : 4
            }).setStrict(false); /* defective measures must still render — QA flags them, the renderer must not */
            voice.addTickables(vfNotes);
            new VF.Formatter().joinVoices([voice]).format([voice], widths[ri] - 70);
            voice.draw(ctx, stave);
            drawTies(VF, ctx, meas, groups, vfNotes);
          }
          groups.forEach((g, gi) => state.vfMap.push({
            partIdx: pi, measureIdx: mi, noteIdxs: g.idxs,
            staveNote: vfNotes[gi], stave, div, x0: x + 50
          }));
          x += widths[ri];
        });
      }
    });
    attachClickHandlers();
    drawOverlays();
  } catch (err){
    console.error(err);
    showFallback("五線譜の描画に失敗しました（" + err.message + "）。");
  }
}

function selectNote(partIdx, measureIdx, noteIdx){
  state.selectedNote = { partIdx, measureIdx, noteIdx };
  renderStaff();       /* re-render to move the highlight */
  renderEditPanel();
}

/* ---------- v3: staff source tabs, measured summary, EXP-001 issues ---------- */
async function loadSource(key){
  const src = SOURCES[key];
  if (!src) return;
  state.source = key;
  document.querySelectorAll("#src-tabs .chip").forEach(b =>
    b.setAttribute("aria-pressed", String(b.dataset.src === key)));
  const note = document.getElementById("staff-source-note");
  try {
    const res = await fetch(src.url);
    if (!res.ok) throw new Error("HTTP " + res.status);
    const parsed = parseScoreXml(await res.text());
    if (!parsed || !parsed.parts.length) throw new Error("parse failed");
    state.model = normalizePartNames(parsed);
    if (note) note.textContent = src.note;
  } catch (e) {
    /* file:// or offline: keep whatever model is already loaded and say so. */
    if (note) note.textContent = src.note + `（${src.file} の読み込みに失敗したため、現在読み込み済みの譜面を表示しています）`;
  }
  state.selectedNote = null;
  renderStaff(); renderEditPanel(); recomputeIssues(false);
}

function initTabs(){
  document.querySelectorAll("#src-tabs .chip").forEach(b =>
    b.addEventListener("click", () => { state.highlight = null; state.activeIssueId = null; renderExpIssues(); loadSource(b.dataset.src); }));
}

const fmt3 = v => (typeof v === "number" ? v.toFixed(3) : "—");
function applySummary(summary){
  state.summary = summary || EXP001_FALLBACK;
  const s = state.summary, cmp = s.compare_raw || {};
  const set = (id, text) => { const el = document.getElementById(id); if (el) el.textContent = text; };
  set("stat-engine", `${s.omr.engine} ${s.omr.version}`);
  set("job-engine", `${s.omr.engine} ${s.omr.version}`);
  set("stat-f1", fmt3(cmp.f1));
  set("stat-precision", fmt3(cmp.precision));
  set("stat-recall", fmt3(cmp.recall));
  set("stat-qa", "");
  const qaEl = document.getElementById("stat-qa");
  if (qaEl){
    qaEl.textContent = String(s.qa_raw.issue_count);
    const sub = document.createElement("span"); sub.className = "stat-sub";
    sub.textContent = "（すべて Violoncello）"; qaEl.appendChild(sub);
  }
  set("status-qa-count", String(s.qa_raw.issue_count));
  renderExpIssues();
}

async function loadSummary(){
  try {
    const res = await fetch("data/exp001_summary.json");
    if (!res.ok) throw new Error("HTTP " + res.status);
    applySummary(await res.json());
  } catch (e) { applySummary(EXP001_FALLBACK); }
}

const PRIORITY_JA = { RED: "要確認", AMBER: "注意", GREEN: "速見" };
const PRIORITY_SHAPE = { RED: "▲", AMBER: "●", GREEN: "●" };
function renderExpIssues(){
  const host = document.getElementById("exp-issues");
  if (!host) return;
  host.innerHTML = "";
  const issues = (state.summary.qa_raw && state.summary.qa_raw.issues) || [];
  for (const issue of issues){
    const loc = issue.location, ev = issue.evidence || {};
    const partIdx = state.model.parts.findIndex(p => p.id === loc.part);
    const partName = partIdx >= 0 ? partLabel(state.model.parts[partIdx]) : loc.part;
    const card = document.createElement("button");
    card.type = "button";
    card.className = "issue " + issue.review_priority.toLowerCase() + (state.activeIssueId === issue.id ? " active" : "");
    card.setAttribute("aria-pressed", String(state.activeIssueId === issue.id));
    const diff = String(ev.difference || "");
    card.innerHTML = `
      <span class="issue-top">
        <span class="badge ${issue.review_priority.toLowerCase()}"><span class="shape">${PRIORITY_SHAPE[issue.review_priority] || "●"}</span>${issue.review_priority} · ${PRIORITY_JA[issue.review_priority] || ""}</span>
        <span class="mode">${issue.repair_mode}</span>
        <span class="rule">${issue.rule}</span>
        <span class="loc">${partName}（${loc.part}） · m.${loc.measure} · staff ${loc.staff} · voice ${loc.voice}</span>
      </span>
      <p></p>
      <span class="evidence-line">
        <span class="ev"><span class="k">EXPECTED FILL · 期待</span><b>${ev.expected_fill} 拍</b></span>
        <span class="ev"><span class="k">ACTUAL FILL · 実際</span><b>${ev.actual_fill} 拍</b></span>
        <span class="ev"><span class="k">DIFFERENCE · 差</span><b>${diff.startsWith("-") ? diff : "+" + diff} 拍</b></span>
        <span class="ev"><span class="k">PRINTED RESTS · 休符</span><b>${ev.printed_rests}</b></span>
      </span>
      <span class="hint">クリックで該当小節を譜面にハイライト（OMR出力タブで表示）</span>`;
    card.querySelector("p").textContent = issue.message;
    card.addEventListener("click", () => highlightExpIssue(issue));
    host.appendChild(card);
  }
}

async function highlightExpIssue(issue){
  if (state.source !== "omr") await loadSource("omr");
  const partIdx = state.model.parts.findIndex(p => p.id === issue.location.part);
  state.highlight = { partIdx: partIdx >= 0 ? partIdx : 3, measure: issue.location.measure };
  state.activeIssueId = issue.id;
  renderStaff();
  renderExpIssues();
  const card = document.getElementById("staff-h");
  if (card) card.scrollIntoView({ behavior: "smooth", block: "start" });
}

/* ---------- direct edit panel ---------- */
function getSelected(){
  const s = state.selectedNote;
  if (!s) return null;
  const part = state.model.parts[s.partIdx];
  const measure = part.measures[s.measureIdx];
  const note = measure.notes[s.noteIdx];
  if (!note) return null;
  return { ...s, part, measure, note, onset: measureOnsets(measure)[s.noteIdx] };
}
function noteLocationText(sel){
  return `${partLabel(sel.part)} (${sel.part.id}) m.${sel.measure.number} onset ${fStr(sel.onset)}`;
}
function renderEditPanel(){
  const host = document.getElementById("edit-panel");
  const sel = getSelected();
  if (!sel){
    host.innerHTML = "<p>五線譜の音符をクリックすると、ここで直接編集できます。</p>";
    return;
  }
  const { note } = sel;
  host.innerHTML = "";
  const label = document.createElement("div");
  label.className = "label"; label.textContent = "Direct editing · 直接編集";
  host.appendChild(label);
  const title = document.createElement("h3");
  title.textContent = note.rest ? `休符 · 第${sel.measure.number}小節` : `${pitchLabel(note)} · 第${sel.measure.number}小節`;
  host.appendChild(title);
  const info = document.createElement("p");
  info.className = "edit-info";
  info.textContent = `選択中: ${noteLocationText(sel)} — ` +
    (note.rest ? "休符" : `音高 ${pitchLabel(note)}`) +
    ` / 音価 ${typeLabel(note)}（${fStr(note.dur)} 拍）` +
    (note.tieStart ? " / タイ（開始）あり" : "") + (note.tieStop ? " / タイ（終了）あり" : "") +
    (note.slurStart.length ? ` / スラー開始 (number ${note.slurStart.join(",")})` : "");
  host.appendChild(info);

  /* chord tone switcher: a rendered chord is one glyph but several model notes */
  const group = groupNotes(sel.measure.notes).find(g => g.idxs.includes(sel.noteIdx));
  if (group && group.idxs.length > 1){
    const tones = document.createElement("div");
    tones.className = "tone-switcher";
    tones.append("和音の構成音: ");
    group.idxs.forEach(idx => {
      const b = document.createElement("button"); b.type = "button";
      b.className = "btn btn-ghost";
      b.textContent = pitchLabel(sel.measure.notes[idx]);
      if (idx === sel.noteIdx) b.classList.add("active");
      b.addEventListener("click", () => { state.selectedNote.noteIdx = idx; renderStaff(); renderEditPanel(); });
      tones.appendChild(b);
    });
    host.appendChild(tones);
  }

  const actions = document.createElement("div");
  actions.className = "edit-actions";
  const mkBtn = (label, disabled, fn) => {
    const b = document.createElement("button"); b.type = "button"; b.textContent = label;
    b.className = "btn btn-ghost";
    b.disabled = !!disabled;
    b.addEventListener("click", () => {
      const desc = fn();
      if (desc) pushLog(`${noteLocationText(getSelected() || sel)}: ${desc}`);
      afterEdit();
    });
    actions.appendChild(b);
  };
  mkBtn("音高を上げる", note.rest, () => opPitch(note, +1));
  mkBtn("音高を下げる", note.rest, () => opPitch(note, -1));
  const nextType = TYPE_CYCLE[(TYPE_CYCLE.indexOf(note.type) + 1) % TYPE_CYCLE.length];
  mkBtn(`音価を変更（次: ${nextType}）`, false, () => opCycleDuration(note));
  mkBtn(note.rest ? "音符に戻す" : "休符に変換", false, () => opToggleRest(note));
  mkBtn(note.tieStart ? "タイを外す（開始）" : "タイを付ける（開始）", note.rest, () => opToggleTie(note, "tieStart"));
  mkBtn(note.tieStop ? "タイを外す（終了）" : "タイを付ける（終了）", note.rest, () => opToggleTie(note, "tieStop"));
  host.appendChild(actions);
  const noteEl = document.createElement("p");
  noteEl.className = "edit-note";
  noteEl.textContent = "編集はブラウザ内のコピーに対して行われます。QA が即座に再実行され、直った issue は一覧から消えて修正ログに「解決」と記録されます。";
  host.appendChild(noteEl);
}

/* ---------- export ---------- */
function initExport(){
  document.getElementById("export-btn").addEventListener("click", () => {
    const xml = serializeModel(state.model);
    const blob = new Blob([xml], { type: "application/vnd.recordare.musicxml+xml" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "edited.musicxml";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    pushLog("編集後のMusicXMLをダウンロードしました（edited.musicxml）");
  });
}

/* ---------- adjudication layer (v1, unchanged semantics; issues now live) ---------- */
function renderBoxes(){
  const groups = { AUTO: [], APPROVAL: [], MANUAL: [], UNCLASSIFIED: [] };
  state.issues.forEach(i => groups[i.repair_mode].push(i));
  for (const mode of ["AUTO", "APPROVAL", "MANUAL"]){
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
  const approved = decided.filter(([, v]) => v === "approved").length;
  const rejected = decided.filter(([, v]) => v === "rejected").length;
  document.getElementById("decision-summary").textContent =
    `Decisions recorded locally (this browser session only — Stage 1 records decisions, it never applies them): approved ${approved}, rejected ${rejected}, undecided ${state.issues.filter(i => i.repair_mode === "APPROVAL" && !state.decisions[i.id]).length} of ${groups.APPROVAL.length} APPROVAL item(s). UNCLASSIFIED: ${groups.UNCLASSIFIED.length} (shown, never hidden).`;
}

function renderIssues(){
  const ol = document.getElementById("issues"); ol.innerHTML = "";
  const sorted = sortedIssues();
  if (!sorted.length){
    const li = document.createElement("li");
    li.className = "issue GREEN";
    li.textContent = "現在 QA issue はありません。全ての小節が拍子どおりに埋まり、タイ／スラーも閉じています。";
    ol.appendChild(li);
    return;
  }
  sorted.forEach((issue, idx) => {
    const li = document.createElement("li");
    li.className = `issue ${issue.review_priority}` + (idx === state.selected ? " selected" : "");
    li.id = "issue-" + issue.id; li.tabIndex = -1;
    const loc = issue.location;
    const ev = Object.entries(issue.evidence).map(([k, v]) => `${k}: ${Array.isArray(v) ? v.join("") : v}`).join("\n");
    const fillLine = issue.evidence.expected_fill
      ? `Expected fill ${issue.evidence.expected_fill} quarters vs actual ${issue.evidence.actual_fill} quarters (difference ${issue.evidence.difference}).` : "";
    li.innerHTML = `
      <span class="badge ${issue.review_priority}"><span class="shape">${PRIORITY_SHAPE[issue.review_priority] || "●"}</span>${issue.review_priority} · ${PRIORITY_JA[issue.review_priority] || ""}</span>
      <span class="mode">${issue.repair_mode}</span>
      <span class="rule">${issue.rule}</span>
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
      const a = document.createElement("button"); a.className = "btn btn-primary"; a.textContent = "承認 Approve candidate (a)";
      const r = document.createElement("button"); r.className = "btn btn-ghost"; r.textContent = "却下 Reject candidate (r)";
      a.addEventListener("click", () => decide(issue.id, "approved"));
      r.addEventListener("click", () => decide(issue.id, "rejected"));
      actions.append(a, r);
    } else {
      actions.innerHTML = `<em>No approve/reject: ${issue.repair_mode === "MANUAL"
        ? "a human must supply the missing music — in v2, edit the staff above and re-check (the QA re-runs automatically)."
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

function initKeyboard(){
  document.addEventListener("keydown", (e) => {
    if (e.target.matches("input, textarea, summary, button, select")) return;
    const sorted = sortedIssues();
    if (!sorted.length) return;
    if (e.key === "j") state.selected = Math.min(state.selected + 1, sorted.length - 1);
    else if (e.key === "k") state.selected = Math.max(state.selected - 1, 0);
    else if (e.key === "a" || e.key === "r"){
      const issue = sorted[state.selected];
      if (issue && issue.repair_mode === "APPROVAL") decide(issue.id, e.key === "a" ? "approved" : "rejected");
      return;
    } else return;
    renderIssues();
    const el = document.getElementById("issue-" + sorted[state.selected].id);
    if (el) el.scrollIntoView({ block: "nearest" });
  });
}

/* ---- ARR-001 arrangement view (Phase 2 derivative branch) ----
   Shows the REAL output of `python -m musicxml_qa arrange`
   (data/arranged_sax_quartet.musicxml, generated from the EXP-001
   reference by experiments/run_arr001.py) next to the original string
   quartet, with the mapping table and range flags from
   data/arrangement_summary.json. Mechanical transposition mapping —
   not artistic arranging; the canonical file is never modified. The
   v2 panel's chord-divisi toy was retired; its DCT triples survive as
   the <transpose> data of the real arranger. */
const ARRANGEMENT_FALLBACK = {
  experiment: "ARR-001", target_label: "Saxophone Quartet (SATB)",
  pitched_notes_total: 93, issue_count: 0, issues: [],
  analyze_arranged_issue_count: 0,
  mapping: [
    { source_part: "P1", source_name: "Violin 1", instrument_name: "Soprano Saxophone",
      dct: { diatonic: -1, chromatic: -2, octave_change: 0 },
      concert_key_fifths: -1, written_key_fifths: 1,
      written_range: { low: "Bb3", high: "F6" }, pitched_notes: 27, out_of_range: 0 },
    { source_part: "P2", source_name: "Violin 2", instrument_name: "Alto Saxophone",
      dct: { diatonic: -5, chromatic: -9, octave_change: 0 },
      concert_key_fifths: -1, written_key_fifths: 2,
      written_range: { low: "Bb3", high: "F6" }, pitched_notes: 22, out_of_range: 0 },
    { source_part: "P3", source_name: "Viola", instrument_name: "Tenor Saxophone",
      dct: { diatonic: -1, chromatic: -2, octave_change: -1 },
      concert_key_fifths: -1, written_key_fifths: 1,
      written_range: { low: "Bb3", high: "F6" }, pitched_notes: 24, out_of_range: 0 },
    { source_part: "P4", source_name: "Violoncello", instrument_name: "Baritone Saxophone",
      dct: { diatonic: -5, chromatic: -9, octave_change: -1 },
      concert_key_fifths: -1, written_key_fifths: 2,
      written_range: { low: "A3", high: "F6" }, pitched_notes: 20, out_of_range: 0 }
  ]
};
const KEY_MAJOR_NAME = { "-7": "Cb", "-6": "Gb", "-5": "Db", "-4": "Ab", "-3": "Eb",
                         "-2": "Bb", "-1": "F", "0": "C", "1": "G", "2": "D",
                         "3": "A", "4": "E", "5": "B", "6": "F#", "7": "C#" };
function keyLabel(fifths){
  if (fifths === null || fifths === undefined) return "—";
  return `${KEY_MAJOR_NAME[String(fifths)] || "?"} (${fifths > 0 ? "+" : ""}${fifths})`;
}

function renderArrangementSummary(summary){
  const host = document.getElementById("arrangement-mapping");
  if (host && summary && summary.mapping){
    host.innerHTML = "";
    const table = document.createElement("table");
    table.className = "arr-table";
    const head = document.createElement("thead");
    head.innerHTML = "<tr><th>原パート</th><th>編曲先</th><th>DCT (diatonic, chromatic, octave)</th>" +
                     "<th>調号（実音 → 記譜）</th><th>記譜音域</th><th>音符数</th><th>音域外</th></tr>";
    table.appendChild(head);
    const body = document.createElement("tbody");
    for (const m of summary.mapping){
      const tr = document.createElement("tr");
      const cells = [
        `${m.source_name} (${m.source_part})`, m.instrument_name,
        `(${m.dct.diatonic}, ${m.dct.chromatic}, ${m.dct.octave_change})`,
        `${keyLabel(m.concert_key_fifths)} → ${keyLabel(m.written_key_fifths)}`,
        `${m.written_range.low}–${m.written_range.high}`,
        String(m.pitched_notes),
        m.out_of_range ? `${m.out_of_range} 件` : "なし"
      ];
      cells.forEach((text, ci) => {
        const td = document.createElement("td");
        td.textContent = text;
        if (ci === 6 && m.out_of_range) td.className = "arr-flag-cell";
        tr.appendChild(td);
      });
      body.appendChild(tr);
    }
    table.appendChild(body);
    host.appendChild(table);
  }
  const flags = document.getElementById("arrangement-flags");
  if (flags && summary){
    flags.innerHTML = "";
    const issues = summary.issues || [];
    if (!issues.length){
      const ok = document.createElement("p");
      ok.className = "arr-flags-ok";
      ok.textContent = `音域外フラグ：0 件（${summary.experiment} 実測）。全 ${summary.pitched_notes_total} 音が` +
        `各楽器の記譜音域に収まりました。編曲後のファイルへの Stage 1 QA も ${summary.analyze_arranged_issue_count} 件です。`;
      flags.appendChild(ok);
    } else {
      const title = document.createElement("div");
      title.className = "label";
      title.textContent = `Range flags · 音域外（${issues.length} 件 — 自動では直しません）`;
      flags.appendChild(title);
      const ul = document.createElement("ul");
      ul.className = "arr-flags-list";
      for (const issue of issues){
        const li = document.createElement("li");
        li.textContent = `[${issue.review_priority} / ${issue.repair_mode}] ${issue.rule} — ` +
          `${issue.location.part} m.${issue.location.measure}: ${issue.message}`;
        ul.appendChild(li);
      }
      flags.appendChild(ul);
    }
  }
}

/* Read-only staff rendering for the arrangement view: same VexFlow
   machinery as the main staff (groupNotes / makeStaveNote / drawTies),
   but no click handlers, no edit state, no overlays. */
function renderReadOnlyStaff(host, model){
  if (!host) return;
  const VF = vexFlowGlobal();
  if (!VF || !model){
    host.innerHTML = "";
    const p = document.createElement("p");
    p.className = "fallback-msg";
    p.textContent = VF ? "譜面データを読み込めませんでした。"
                       : "VexFlow の読み込みに失敗したため、この譜面は表示できません。";
    host.appendChild(p);
    return;
  }
  try {
    host.innerHTML = "";
    model.parts.forEach(part => {
      const wrap = document.createElement("div"); wrap.className = "staff-part";
      const head = document.createElement("div"); head.className = "staff-head";
      const first = part.measures.length ? part.measures[0].number : "1";
      const last = part.measures.length ? part.measures[part.measures.length - 1].number : first;
      head.innerHTML = `<span class="part"></span><span class="pg">m. ${first}–${last}</span>`;
      head.querySelector(".part").textContent = `${partLabel(part)} (${part.id})`;
      wrap.appendChild(head);
      host.appendChild(wrap);
      for (let rowStart = 0; rowStart < part.measures.length; rowStart += MEASURES_PER_ROW){
        const rowMeasures = part.measures.slice(rowStart, rowStart + MEASURES_PER_ROW);
        const widths = rowMeasures.map((_, ri) => (rowStart + ri === 0 ? 330 : 250));
        const totalW = widths.reduce((a, b) => a + b, 0) + 10;
        const div = document.createElement("div"); div.className = "staff-svg";
        wrap.appendChild(div);
        const renderer = new VF.Renderer(div, VF.Renderer.Backends.SVG);
        renderer.resize(totalW, 150);
        const ctx = renderer.getContext();
        let x = 5;
        rowMeasures.forEach((meas, ri) => {
          const mi = rowStart + ri;
          const stave = new VF.Stave(x, 28, widths[ri]);
          if (mi === 0){
            stave.addClef(clefName(part));
            const sig = part.attributes ? KEY_SIG[String(part.attributes.fifths)] : null;
            if (sig && part.attributes.hasKey){ try { stave.addKeySignature(sig); } catch (e) { /* decorative */ } }
            if (part.attributes) stave.addTimeSignature(`${part.attributes.beats}/${part.attributes.beatType}`);
          }
          stave.setContext(ctx).draw();
          const groups = groupNotes(meas.notes);
          const vfNotes = groups.map(g => makeStaveNote(VF, part, meas, g));
          if (vfNotes.length){
            const voice = new VF.Voice({
              num_beats: part.attributes ? part.attributes.beats : 4,
              beat_value: part.attributes ? part.attributes.beatType : 4
            }).setStrict(false);
            voice.addTickables(vfNotes);
            new VF.Formatter().joinVoices([voice]).format([voice], widths[ri] - 70);
            voice.draw(ctx, stave);
            drawTies(VF, ctx, meas, groups, vfNotes);
          }
          x += widths[ri];
        });
      }
    });
  } catch (err){
    console.error(err);
    host.innerHTML = "";
    const p = document.createElement("p");
    p.className = "fallback-msg";
    p.textContent = "五線譜の描画に失敗しました（" + err.message + "）。";
    host.appendChild(p);
  }
}

async function loadArrangement(){
  try {
    const res = await fetch("data/arrangement_summary.json");
    if (res.ok) renderArrangementSummary(await res.json());
  } catch (e) { /* fallback summary already painted */ }
  const load = async url => {
    const res = await fetch(url);
    if (!res.ok) return null;
    const parsed = parseScoreXml(await res.text());
    return parsed ? normalizePartNames(parsed) : null;
  };
  try {
    renderReadOnlyStaff(document.getElementById("arr-orig-staff"),
                         await load("data/reference_m1-8.musicxml"));
    renderReadOnlyStaff(document.getElementById("arr-staff"),
                         await load("data/arranged_sax_quartet.musicxml"));
  } catch (e) {
    renderReadOnlyStaff(document.getElementById("arr-orig-staff"), null);
    renderReadOnlyStaff(document.getElementById("arr-staff"), null);
  }
}

function init(){
  renderStaff();
  renderEditPanel();
  recomputeIssues(false);
  renderArrangementSummary(ARRANGEMENT_FALLBACK);  /* instant paint, replaced by loadArrangement */
  loadArrangement();
  initTabs();
  initExport();
  initKeyboard();
  applySummary(EXP001_FALLBACK);  /* instant, honest numbers even before fetch */
  loadSummary();                  /* replaces them with data/exp001_summary.json when reachable */
  loadSource("omr");              /* the real homr output is the default staff */
}

if (typeof window !== "undefined" && typeof document !== "undefined") init();
