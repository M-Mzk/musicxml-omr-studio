"""CLI: python -m musicxml_qa analyze <musicxml_file> [-o issues.json]

Stage 1: analyze is read-only. There is deliberately no apply command
in this package yet (Stage 2/3 are gated in the dossier).

Phase 2: `arrange` is the derivative-branch generator. It writes a
NEW file (mechanical transposition mapping to a target ensemble) and
refuses to overwrite its input — the canonical/restoration file is
never an arrangement scratchpad.
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

from .analyze import analyze_file, render_json


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="musicxml_qa")
    sub = parser.add_subparsers(dest="command", required=True)
    p_an = sub.add_parser("analyze", help="read-only Stage 1 QA")
    p_an.add_argument("file")
    p_an.add_argument("-o", "--out", default="issues.json",
                      help="where to write issues.json (default: ./issues.json)")
    p_cmp = sub.add_parser("compare", help="event-level comparison vs a reference score")
    p_cmp.add_argument("candidate")
    p_cmp.add_argument("reference")
    p_ar = sub.add_parser("arrange",
                          help="Phase 2 derivative: mechanical arrangement to a target ensemble")
    p_ar.add_argument("file")
    p_ar.add_argument("--target", default="sax-quartet",
                      help="arrangement target (default: sax-quartet)")
    p_ar.add_argument("--out", required=True,
                      help="output MusicXML path (must differ from the input)")
    p_ar.add_argument("--report", default=None,
                      help="optional path for the JSON arrangement report")
    args = parser.parse_args(argv)

    if args.command == "arrange":
        from .application.arrange import arrange_file
        try:
            report = arrange_file(args.file, args.out, args.target)
        except (ValueError, FileNotFoundError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        if args.report:
            Path(args.report).write_text(render_json(report), encoding="utf-8")
        print(f"musicxml_qa arrange (Phase 2 derivative branch) — "
              f"{report['input']} -> {report['output']}")
        print(f"target: {report['target_label']}  "
              f"(mechanical transposition mapping — not artistic arranging)")
        for m in report["mapping"]:
            dct = m["dct"]
            print(f"  {m['source_name']} ({m['source_part']}) -> {m['instrument_name']}: "
                  f"DCT (diatonic {dct['diatonic']}, chromatic {dct['chromatic']}, "
                  f"octave {dct['octave_change']}); "
                  f"key fifths {m['concert_key_fifths']} -> {m['written_key_fifths']}; "
                  f"clef {m['clef']['sign']}{m['clef']['line']}; "
                  f"range {m['written_range']['low']}-{m['written_range']['high']}; "
                  f"{m['pitched_notes']} pitched notes, {m['out_of_range']} flagged")
        by_priority = Counter(i["review_priority"] for i in report["issues"])
        print(f"issues: {report['issue_count']}  "
              f"RED={by_priority.get('RED', 0)} AMBER={by_priority.get('AMBER', 0)} "
              f"GREEN={by_priority.get('GREEN', 0)}  (AUTO whitelist: empty — "
              "out-of-range notes are flagged, never auto-shifted)")
        for issue in report["issues"]:
            loc = issue["location"]
            print(f"  [{issue['review_priority']}/{issue['repair_mode']}] {issue['rule']} "
                  f"part={loc['part']} measure={loc['measure']} staff={loc['staff']} "
                  f"voice={loc['voice']} onset={loc['onset']} — {issue['message']}")
        print(f"wrote {args.out}")
        return 0

    if args.command == "compare":
        from .application.services import compare_scores
        r = compare_scores(args.candidate, args.reference)
        print(f"events: candidate={r['candidate_events']} reference={r['reference_events']} "
              f"TP={r['tp']} FP={r['fp']} FN={r['fn']}")
        print(f"precision={r['precision']:.4f} recall={r['recall']:.4f} F1={r['f1']:.4f}")
        for p, d in r["per_part"].items():
            print(f"  part[{p}]: TP={d['tp']} FP={d['fp']} FN={d['fn']}")
        return 0

    if args.command == "analyze":
        try:
            result = analyze_file(args.file)
        except (ValueError, FileNotFoundError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        Path(args.out).write_text(render_json(result), encoding="utf-8")
        by_priority = Counter(i["review_priority"] for i in result["issues"])
        by_mode = Counter(i["repair_mode"] for i in result["issues"])
        print(f"musicxml_qa Stage 1 analyze (read-only) — {result['source']}")
        print(f"issues: {result['issue_count']}  "
              f"RED={by_priority.get('RED', 0)} AMBER={by_priority.get('AMBER', 0)} "
              f"GREEN={by_priority.get('GREEN', 0)}")
        print(f"repair_mode: " + ", ".join(f"{k}={by_mode[k]}" for k in sorted(by_mode))
              + "  (AUTO whitelist: empty)")
        for issue in result["issues"]:
            loc = issue["location"]
            print(f"  [{issue['review_priority']}/{issue['repair_mode']}] {issue['rule']} "
                  f"part={loc['part']} measure={loc['measure']} staff={loc['staff']} "
                  f"voice={loc['voice']} onset={loc['onset']} — {issue['message']}")
        print(f"wrote {args.out}")
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
