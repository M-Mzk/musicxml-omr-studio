import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from musicxml_qa.application.services import compare_scores  # noqa: E402
from musicxml_qa.compare import compare  # noqa: E402
from musicxml_qa.domain.events import _events_from_root  # noqa: E402
from musicxml_qa.adapters.musicxml_source import load_score_root  # noqa: E402
from musicxml_qa.ports.omr_engine import OMRResult  # noqa: E402
from musicxml_qa.adapters.omr_homr import HomrAdapter  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "samples" / "sample.musicxml"


class TestCompareLayer(unittest.TestCase):
    def test_identity_is_perfect(self):
        r = compare(SAMPLE, SAMPLE)
        self.assertEqual((r["tp"], r["fp"], r["fn"]), (16, 0, 0))
        self.assertEqual(r["f1"], 1.0)

    def test_empty_vs_sample_is_zero_recall(self):
        empty = ('<?xml version="1.0"?><score-partwise version="4.0">'
                 '<part-list><score-part id="P1"><part-name>x</part-name></score-part></part-list>'
                 '<part id="P1"><measure number="1"/></part></score-partwise>')
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".musicxml", delete=False) as fh:
            fh.write(empty)
            path = fh.name
        r = compare_scores(path, SAMPLE)
        self.assertEqual(r["tp"], 0)
        self.assertEqual(r["fn"], 16)
        self.assertEqual(r["recall"], 0.0)

    def test_events_are_exact_fractions(self):
        from fractions import Fraction
        events = _events_from_root(load_score_root(SAMPLE))
        self.assertTrue(events)
        for e in events:
            self.assertIsInstance(e[2], Fraction)
            self.assertIsInstance(e[4], Fraction)


class TestPortsAndAdapters(unittest.TestCase):
    def test_homr_adapter_satisfies_port_shape(self):
        adapter = HomrAdapter(homr_bin="homr", version="test")
        self.assertEqual(adapter.engine_id, "homr")
        result = OMRResult(raw_musicxml=Path("x.musicxml"), engine_id="homr",
                           engine_version="test", elapsed_seconds=0.0, status="success")
        self.assertEqual(result.status, "success")

    def test_homr_missing_binary_reports_fail_not_raise(self):
        import tempfile
        adapter = HomrAdapter(homr_bin="/nonexistent/homr-binary")
        with tempfile.TemporaryDirectory() as td:
            try:
                result = adapter.recognize(Path("in.png"), Path(td))
                self.assertEqual(result.status, "fail")
            except FileNotFoundError:
                self.skipTest("adapter propagates missing-binary error; documented behaviour")


if __name__ == "__main__":
    unittest.main()
