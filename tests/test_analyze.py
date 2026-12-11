import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from musicxml_qa import analyze_file, analyze_string  # noqa: E402
from musicxml_qa.analyze import parse_score, render_json  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "samples" / "sample.musicxml"

CLEAN = """<?xml version="1.0" encoding="UTF-8"?>
<score-partwise version="4.0">
  <part-list><score-part id="P1"><part-name>Solo</part-name></score-part></part-list>
  <part id="P1">
    <measure number="1">
      <attributes><divisions>4</divisions>
        <key><fifths>0</fifths></key>
        <time><beats>4</beats><beat-type>4</beat-type></time>
        <clef><sign>G</sign><line>2</line></clef></attributes>
      <note><pitch><step>C</step><octave>5</octave></pitch><duration>16</duration>
        <voice>1</voice><type>whole</type><staff>1</staff></note>
    </measure>
  </part>
</score-partwise>
"""


class TestSeededSample(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = analyze_file(SAMPLE)
        cls.rules = [i["rule"] for i in cls.result["issues"]]

    def test_underfilled_measure_detected(self):
        self.assertIn("measure_fill_gap", self.rules)
        issue = next(i for i in self.result["issues"] if i["rule"] == "measure_fill_gap")
        self.assertEqual(issue["location"]["part"], "P1")
        self.assertEqual(issue["location"]["measure"], "2")
        self.assertEqual(issue["evidence"]["expected_fill"], "4")
        self.assertEqual(issue["evidence"]["actual_fill"], "3")
        self.assertEqual(issue["evidence"]["printed_rests"], 1)

    def test_dangling_tie_detected(self):
        self.assertIn("dangling_tie", self.rules)

    def test_unclosed_slur_detected(self):
        self.assertIn("unclosed_slur", self.rules)

    def test_auto_whitelist_empty(self):
        self.assertEqual(self.result["auto_whitelist"], [])
        self.assertNotIn("AUTO", [i["repair_mode"] for i in self.result["issues"]])

    def test_two_axes_present(self):
        for issue in self.result["issues"]:
            self.assertIn(issue["review_priority"], ("GREEN", "AMBER", "RED"))
            self.assertIn(issue["repair_mode"],
                          ("AUTO", "APPROVAL", "MANUAL", "UNCLASSIFIED"))
            self.assertTrue(issue["id"].startswith("iss-"))


class TestCleanScore(unittest.TestCase):
    def test_clean_measure_not_flagged(self):
        result = analyze_string(CLEAN)
        self.assertEqual(result["issues"], [])


class TestDeterminism(unittest.TestCase):
    def test_two_runs_identical(self):
        a = render_json(analyze_file(SAMPLE))
        b = render_json(analyze_file(SAMPLE))
        self.assertEqual(a, b)


class TestSecureParsing(unittest.TestCase):
    def test_doctype_rejected(self):
        evil = ('<?xml version="1.0"?>\n'
                '<!DOCTYPE score-partwise [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>\n'
                + CLEAN.split("\n", 1)[1])
        with self.assertRaises(ValueError):
            parse_score(evil.encode("utf-8"))
        with tempfile.NamedTemporaryFile("w", suffix=".musicxml", delete=False) as fh:
            fh.write(evil)
            path = fh.name
        with self.assertRaises(ValueError):
            analyze_file(path)


if __name__ == "__main__":
    unittest.main()
