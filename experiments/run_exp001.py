#!/usr/bin/env python3
"""EXP-001 runner: homr OMR on OpenScore Beethoven Op.18 No.1, system 1.

Pipeline (all steps recorded, nothing fabricated):
  1. homr (via musicxml_qa.adapters.omr_homr.HomrAdapter) on
     data/exp001/system1_m1-8_300dpi.png -> experiments/exp001_out/raw/
  2. Stage 1 QA (musicxml_qa analyze) on the raw output.
  3. Event-level comparison vs data/exp001/reference_m1-8.musicxml
     (musicxml_qa compare): pitch@onset+duration exact multiset P/R/F1.
  4. Constraint-based correction (musicxml_qa.application.correction)
     applied to a COPY, then re-compared: baseline vs corrected F1.
Results are written to experiments/exp001_out/results.json.

Usage: .venv-homr/bin/python experiments/run_exp001.py
       (any python with musicxml_qa importable works for steps 2-4;
        step 1 needs the homr CLI — pass its path with --homr-bin)
"""
import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from musicxml_qa.adapters.omr_homr import HomrAdapter  # noqa: E402
from musicxml_qa.application.services import analyze_file, compare_scores  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--homr-bin", default=str(ROOT / ".venv-homr" / "bin" / "homr"))
    ap.add_argument("--homr-version", default="1.0.0")
    ap.add_argument("--skip-omr", action="store_true", help="reuse existing raw output")
    args = ap.parse_args()

    image = ROOT / "data" / "exp001" / "system1_m1-8_300dpi.png"
    reference = ROOT / "data" / "exp001" / "reference_m1-8.musicxml"
    out = ROOT / "experiments" / "exp001_out"
    raw_dir = out / "raw"
    out.mkdir(parents=True, exist_ok=True)

    results = {"experiment": "EXP-001", "image": str(image.relative_to(ROOT)),
               "reference": str(reference.relative_to(ROOT))}

    if args.skip_omr:
        produced = sorted(raw_dir.glob("*.musicxml"))
        if not produced:
            print("no existing raw output; cannot skip", file=sys.stderr)
            return 2
        raw = produced[0]
        results["omr"] = {"status": "reused-existing", "raw": str(raw.relative_to(ROOT))}
    else:
        adapter = HomrAdapter(homr_bin=args.homr_bin, version=args.homr_version)
        t0 = time.time()
        omr = adapter.recognize(image, raw_dir)
        results["omr"] = {"engine": "homr", "version": args.homr_version,
                          "status": omr.status, "elapsed_seconds": round(time.time() - t0, 2),
                          "warnings": omr.warnings, "log_tail": omr.log[-2000:]}
        if omr.status != "success":
            (out / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False))
            print(f"OMR failed: {omr.warnings}")
            return 1
        raw = omr.raw_musicxml

    results["raw_musicxml"] = str(raw.relative_to(ROOT)) if raw.is_relative_to(ROOT) else str(raw)

    qa = analyze_file(raw)
    results["qa_raw"] = {"issue_count": qa["issue_count"],
                         "issues": qa["issues"]}
    results["compare_raw_vs_reference"] = compare_scores(raw, reference)

    # Constraint-based correction on a copy (never touches raw).
    from musicxml_qa.application.correction import correct_file
    corrected = out / "corrected.musicxml"
    report = correct_file(raw, corrected)
    results["correction"] = report
    results["qa_corrected"] = {"issue_count": analyze_file(corrected)["issue_count"]}
    results["compare_corrected_vs_reference"] = compare_scores(corrected, reference)

    (out / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False))
    print(json.dumps({k: results[k] for k in
                      ("omr", "compare_raw_vs_reference", "compare_corrected_vs_reference")},
                     indent=2, ensure_ascii=False))
    print(f"wrote {out / 'results.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
