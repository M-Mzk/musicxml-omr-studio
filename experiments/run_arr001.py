#!/usr/bin/env python3
"""ARR-001: arrange the EXP-001 Beethoven reference (string quartet,
mm.1-8, OpenScore CC0) for saxophone quartet via the mechanical
transposition mapping, and verify the result.

Outputs:
  experiments/arr001_out/beethoven_op18no1_sax_quartet.musicxml
  experiments/arr001_out/arrangement_report.json   (full report)
  experiments/arr001_out/analyze_arranged.json     (Stage 1 QA of output)
  docs/data/arranged_sax_quartet.musicxml          (demo copy)
  docs/data/arrangement_summary.json               (demo summary)

Run:  python3 experiments/run_arr001.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from musicxml_qa.application.arrange import arrange_file          # noqa: E402
from musicxml_qa.application.services import analyze_file, render_json  # noqa: E402

SOURCE = ROOT / "data" / "exp001" / "reference_m1-8.musicxml"
OUT_DIR = ROOT / "experiments" / "arr001_out"
ARRANGED = OUT_DIR / "beethoven_op18no1_sax_quartet.musicxml"


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    report = arrange_file(SOURCE, ARRANGED, "sax-quartet")
    (OUT_DIR / "arrangement_report.json").write_text(
        render_json(report), encoding="utf-8")

    analysis = analyze_file(ARRANGED)
    (OUT_DIR / "analyze_arranged.json").write_text(
        render_json(analysis), encoding="utf-8")

    demo_data = ROOT / "docs" / "data"
    (demo_data / "arranged_sax_quartet.musicxml").write_bytes(ARRANGED.read_bytes())
    summary = {
        "experiment": "ARR-001",
        "target": report["target"],
        "target_label": report["target_label"],
        "source": "data/exp001/reference_m1-8.musicxml "
                  "(Beethoven Op.18 No.1, mm.1-8, OpenScore CC0)",
        "arranged_file": "data/arranged_sax_quartet.musicxml",
        "method": report["method"],
        "honesty": report["honesty"],
        "mapping": report["mapping"],
        "pitched_notes_total": report["pitched_notes_total"],
        "issues": report["issues"],
        "issue_count": report["issue_count"],
        "analyze_arranged_issue_count": analysis["issue_count"],
    }
    (demo_data / "arrangement_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"arranged {report['pitched_notes_total']} pitched notes, "
          f"{report['issue_count']} arrangement issues, "
          f"analyze(output) issues = {analysis['issue_count']}")
    for m in report["mapping"]:
        print(f"  {m['source_name']} -> {m['instrument_name']}: "
              f"key {m['concert_key_fifths']} -> {m['written_key_fifths']}, "
              f"{m['pitched_notes']} notes, {m['out_of_range']} out of range")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
