import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from musicxml_qa.adapters.musicxml_source import parse_score  # noqa: E402
from musicxml_qa.application.correction import correct_tree  # noqa: E402

# One 4/4 measure: C5 quarter, D5 quarter, E5 half (type-correct).
CLEAN = """<?xml version="1.0" encoding="UTF-8"?>
<score-partwise version="4.0">
  <part-list><score-part id="P1"><part-name>Solo</part-name></score-part></part-list>
  <part id="P1">
    <measure number="1">
      <attributes><divisions>4</divisions>
        <key><fifths>0</fifths></key>
        <time><beats>4</beats><beat-type>4</beat-type></time>
        <clef><sign>G</sign><line>2</line></clef></attributes>
      <note><pitch><step>C</step><octave>5</octave></pitch><duration>4</duration>
        <voice>1</voice><type>quarter</type><staff>1</staff></note>
      <note><pitch><step>D</step><octave>5</octave></pitch><duration>4</duration>
        <voice>1</voice><type>quarter</type><staff>1</staff></note>
      <note><pitch><step>E</step><octave>5</octave></pitch><duration>8</duration>
        <voice>1</voice><type>half</type><staff>1</staff></note>
    </measure>
  </part>
</score-partwise>
"""


def corrupt(xml: str, old: str, new: str) -> str:
    return xml.replace(old, new, 1)


class TestTADR(unittest.TestCase):
    def test_clean_score_untouched(self):
        root = parse_score(CLEAN.encode())
        report = correct_tree(root)
        self.assertEqual(report["change_count"], 0)
        self.assertEqual(report["unresolved"], [])

    def test_numeric_channel_corruption_repaired(self):
        # D5 quarter: duration 4 -> 6 (type still 'quarter'); fill 4 -> 9/2.
        bad = corrupt(CLEAN, "<step>D</step><octave>5</octave></pitch><duration>4</duration>",
                      "<step>D</step><octave>5</octave></pitch><duration>6</duration>")
        root = parse_score(bad.encode())
        report = correct_tree(root)
        self.assertEqual(report["change_count"], 1)
        ch = report["changes"][0]
        self.assertEqual(ch["rule"], "type_anchored_duration_repair")
        self.assertEqual(ch["duration_before"], "6")
        self.assertEqual(ch["duration_after"], "4")

    def test_unrepairable_gap_left_alone(self):
        # Remove the half note's duration integrity differently: change its
        # TYPE to quarter while duration stays 8 — both channels now agree
        # with each other after a type-consistent edit? Instead: shorten a
        # note AND its type consistently (quarter->eighth, 4->2): channels
        # agree, fill is short, TADR must NOT invent a fix.
        bad = corrupt(CLEAN, "<step>D</step><octave>5</octave></pitch><duration>4</duration>",
                      "<step>D</step><octave>5</octave></pitch><duration>2</duration>")
        bad = bad.replace("<type>quarter</type>", "<type>eighth</type>", 1) \
                 if False else bad
        # Change the D note's type to eighth as well (second quarter in doc order is D's)
        parts = bad.split("<type>quarter</type>")
        bad = parts[0] + "<type>quarter</type>" + "<type>eighth</type>".join(parts[1:])
        root = parse_score(bad.encode())
        report = correct_tree(root)
        self.assertEqual(report["change_count"], 0)
        self.assertEqual(len(report["unresolved"]), 1)


if __name__ == "__main__":
    unittest.main()
