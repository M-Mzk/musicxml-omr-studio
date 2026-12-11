#!/usr/bin/env python3
"""Extract the first N measures of every part from a reference MusicXML.

Used by EXP-001 to build the ground-truth excerpt that matches the
score image given to the OMR engine (OpenScore sq8071278, movement I,
system 1 = measures 1-8). Keeps the original part-list and each part's
first N <measure> elements verbatim; nothing is re-engraved or edited.

Usage: python3 experiments/extract_excerpt.py <in.musicxml> <out.musicxml> [n_measures]
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def main() -> int:
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    tree = ET.parse(src)
    root = tree.getroot()
    for part in root.findall("part"):
        measures = part.findall("measure")
        for m in measures[n:]:
            part.remove(m)
        print(f"{part.get('id')}: kept {min(n, len(measures))} of {len(measures)} measures")
    tree.write(dst, encoding="UTF-8", xml_declaration=True)
    print(f"wrote {dst}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
