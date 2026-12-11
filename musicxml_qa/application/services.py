"""Application services: analyze and compare use cases.

Services orchestrate adapters (score source) and domain rules/events.
They own no parsing details and no rule logic; they are the only layer
the CLI and other interfaces should call.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

from ..adapters.musicxml_source import load_score_root, parse_score
from ..domain.events import _events_from_root
from ..domain.rules import _analyze_root


def analyze_string(xml_text: str) -> dict:
    return _analyze_root(parse_score(xml_text.encode("utf-8")))


def analyze_file(path) -> dict:
    result = _analyze_root(load_score_root(path))
    result["source"] = Path(path).name
    return result


def render_json(result: dict) -> str:
    return json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def extract_events(path) -> Counter:
    return Counter(_events_from_root(load_score_root(path)))


def compare_scores(candidate_path, reference_path) -> dict:
    """Exact-multiset event comparison: TP/FP/FN and P/R/F1 (Fractions
    internally, floats only at the reporting boundary). Alignment is by
    part index and measure ordinal — see domain.events and the report
    docs for the stated limitation."""
    cand = extract_events(candidate_path)
    ref = extract_events(reference_path)
    tp = sum((cand & ref).values())
    fp = sum((cand - ref).values())
    fn = sum((ref - cand).values())
    precision = Fraction(tp, tp + fp) if tp + fp else Fraction(0)
    recall = Fraction(tp, tp + fn) if tp + fn else Fraction(0)
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else Fraction(0)
    parts = sorted({e[0] for e in list(cand) + list(ref)})
    per_part = {}
    for p in parts:
        c = Counter({e: n for e, n in cand.items() if e[0] == p})
        r = Counter({e: n for e, n in ref.items() if e[0] == p})
        per_part[str(p)] = {
            "tp": sum((c & r).values()), "fp": sum((c - r).values()),
            "fn": sum((r - c).values()),
            "candidate_events": sum(c.values()), "reference_events": sum(r.values()),
        }
    return {
        "candidate_events": sum(cand.values()), "reference_events": sum(ref.values()),
        "tp": tp, "fp": fp, "fn": fn,
        "precision": float(precision), "recall": float(recall), "f1": float(f1),
        "per_part": per_part,
        "match_key": "part_index, measure_ordinal, onset(Fraction), pitch(step,alter,octave), duration(Fraction)",
    }
