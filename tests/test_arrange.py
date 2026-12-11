import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from musicxml_qa.adapters.musicxml_source import parse_score  # noqa: E402
from musicxml_qa.application.arrange import arrange_file, arrange_tree  # noqa: E402
from musicxml_qa.application.services import analyze_file  # noqa: E402
from musicxml_qa.domain.events import _events_from_root  # noqa: E402
from musicxml_qa.domain.instruments import INSTRUMENTS  # noqa: E402
from musicxml_qa.domain.transpose import (  # noqa: E402
    interval_from_dct, transpose_fifths, transpose_pitch)

ROOT = Path(__file__).resolve().parent.parent
REFERENCE = ROOT / "data" / "exp001" / "reference_m1-8.musicxml"


def dct_of(inst_id):
    d = INSTRUMENTS[inst_id]["dct"]
    return interval_from_dct(d["diatonic"], d["chromatic"], d["octave_change"])


class TestDCTMapping(unittest.TestCase):
    def test_intervals_from_dct(self):
        # The v2 demo's DCT triples, normalised to concert->written
        # intervals (diatonic steps, semitones).
        self.assertEqual(dct_of("soprano-saxophone"), (1, 2))     # major 2nd
        self.assertEqual(dct_of("alto-saxophone"), (5, 9))        # major 6th
        self.assertEqual(dct_of("tenor-saxophone"), (8, 14))      # major 9th
        self.assertEqual(dct_of("baritone-saxophone"), (12, 21))  # major 13th

    def test_verified_examples_from_v2_demo(self):
        # The four worked examples of docs/app.js writtenFromConcert
        # (C-major triad divisi), verified when the demo shipped:
        # Soprano G4->A4, Alto E4->C#5, Tenor C4->D5, Baritone G3->E5.
        cases = [
            ("soprano-saxophone", ("G", 0, 4), ("A", 0, 4)),
            ("alto-saxophone", ("E", 0, 4), ("C", 1, 5)),
            ("tenor-saxophone", ("C", 0, 4), ("D", 0, 5)),
            ("baritone-saxophone", ("G", 0, 3), ("E", 0, 5)),
        ]
        for inst_id, concert, written in cases:
            with self.subTest(inst=inst_id):
                self.assertEqual(transpose_pitch(*concert, *dct_of(inst_id)), written)

    def test_key_signature_transposition(self):
        # Concert F major (-1): written G (soprano/tenor), D (alto/bari).
        self.assertEqual(transpose_fifths(-1, *dct_of("soprano-saxophone")), 1)
        self.assertEqual(transpose_fifths(-1, *dct_of("alto-saxophone")), 2)
        self.assertEqual(transpose_fifths(-1, *dct_of("tenor-saxophone")), 1)
        self.assertEqual(transpose_fifths(-1, *dct_of("baritone-saxophone")), 2)
        # Concert C major (0): written D / A / D / A.
        self.assertEqual(transpose_fifths(0, *dct_of("soprano-saxophone")), 2)
        self.assertEqual(transpose_fifths(0, *dct_of("alto-saxophone")), 3)
        self.assertEqual(transpose_fifths(0, *dct_of("tenor-saxophone")), 2)
        self.assertEqual(transpose_fifths(0, *dct_of("baritone-saxophone")), 3)
        # Concert Eb major (-3): written F / C / F / C.
        self.assertEqual(transpose_fifths(-3, *dct_of("soprano-saxophone")), -1)
        self.assertEqual(transpose_fifths(-3, *dct_of("alto-saxophone")), 0)


def _note(step, alter, octave, duration=4, ntype="quarter", accidental=None):
    alt = f"<alter>{alter}</alter>" if alter else ""
    acc = f"<accidental>{accidental}</accidental>" if accidental else ""
    return (f"<note><pitch><step>{step}</step>{alt}<octave>{octave}</octave></pitch>"
            f"<duration>{duration}</duration><voice>1</voice><type>{ntype}</type>{acc}</note>")


def _part(pid, name, clef_sign, clef_line, notes, fifths=-1):
    return (f'<part id="{pid}"><measure number="1">'
            f"<attributes><divisions>4</divisions>"
            f"<key><fifths>{fifths}</fifths></key>"
            f"<time><beats>4</beats><beat-type>4</beat-type></time>"
            f"<clef><sign>{clef_sign}</sign><line>{clef_line}</line></clef></attributes>"
            f"{notes}</measure></part>")


def _score(part_bodies, part_names):
    plist = "".join(
        f'<score-part id="{pid}"><part-name>{name}</part-name></score-part>'
        for pid, name in part_names)
    return ('<?xml version="1.0" encoding="UTF-8"?>'
            f'<score-partwise version="4.0"><part-list>{plist}</part-list>'
            f'{"".join(part_bodies)}</score-partwise>').encode()


# F major quartet: P1 exercises accidental respelling for the soprano
# (written key G major): Bb4 -> C5 (the flat vanishes into the letter),
# F#4 -> G#4 (the sharp survives the major-2nd shift and must now be
# displayed, G being natural in G major), B-natural -> C#5 (a natural
# becomes a sharp), A4 -> B4.
RESPELL = _score(
    [
        _part("P1", "Violin 1", "G", 2,
              _note("B", -1, 4) + _note("F", 1, 4, accidental="sharp")
              + _note("B", 0, 4, accidental="natural") + _note("A", 0, 4)),
        _part("P2", "Violin 2", "G", 2, _note("F", 0, 4, duration=16, ntype="whole")),
        _part("P3", "Viola", "C", 3, _note("C", 0, 4, duration=16, ntype="whole")),
        _part("P4", "Violoncello", "F", 4, _note("F", 0, 3, duration=16, ntype="whole")),
    ],
    [("P1", "Violin 1"), ("P2", "Violin 2"), ("P3", "Viola"), ("P4", "Violoncello")],
)


def _pitches(part_el):
    out = []
    for p in part_el.findall(".//pitch"):
        out.append((p.findtext("step"),
                    int(p.findtext("alter") or 0),
                    int(p.findtext("octave"))))
    return out


class TestArrangeTree(unittest.TestCase):
    def setUp(self):
        self.root = parse_score(RESPELL)
        self.report = arrange_tree(self.root)

    def test_mapping_and_report(self):
        m = self.report["mapping"]
        self.assertEqual([x["source_name"] for x in m],
                         ["Violin 1", "Violin 2", "Viola", "Violoncello"])
        self.assertEqual([x["instrument"] for x in m],
                         ["soprano-saxophone", "alto-saxophone",
                          "tenor-saxophone", "baritone-saxophone"])
        self.assertEqual([x["written_key_fifths"] for x in m], [1, 2, 1, 2])
        self.assertEqual(self.report["issue_count"], 0)

    def test_pitches_transposed_and_respelled(self):
        parts = self.root.findall("part")
        self.assertEqual(_pitches(parts[0]),
                         [("C", 0, 5), ("G", 1, 4), ("C", 1, 5), ("B", 0, 4)])
        self.assertEqual(_pitches(parts[1]), [("D", 0, 5)])   # alto: F4 -> D5
        self.assertEqual(_pitches(parts[2]), [("D", 0, 5)])   # tenor: C4 -> D5
        self.assertEqual(_pitches(parts[3]), [("D", 0, 5)])   # bari:  F3 -> D5 (major 13th)

    def test_accidentals_recomputed(self):
        notes = self.root.findall("part")[0].findall(".//note")
        accs = [n.findtext("accidental") for n in notes]
        # Bb->C5: none. F#->G#: sharp shown. Bnat->C#: sharp shown. A->B: none.
        self.assertEqual(accs, [None, "sharp", "sharp", None])

    def test_clefs_keys_transpose_elements(self):
        for part in self.root.findall("part"):
            clef = part.find(".//clef")
            self.assertEqual((clef.findtext("sign"), clef.findtext("line")), ("G", "2"))
        trs = [p.find(".//transpose") for p in self.root.findall("part")]
        self.assertEqual([(t.findtext("diatonic"), t.findtext("chromatic"),
                           t.findtext("octave-change")) for t in trs],
                         [("-1", "-2", None), ("-5", "-9", None),
                          ("-1", "-2", "-1"), ("-5", "-9", "-1")])
        names = [sp.findtext("part-name") for sp in self.root.findall("./part-list/score-part")]
        self.assertEqual(names, ["Soprano Saxophone", "Alto Saxophone",
                                 "Tenor Saxophone", "Baritone Saxophone"])


class TestRangeFlags(unittest.TestCase):
    def test_out_of_range_flagged_never_shifted(self):
        xml = _score(
            [
                _part("P1", "Violin 1", "G", 2, _note("E", 0, 7, duration=16, ntype="whole"), fifths=0),
                _part("P2", "Violin 2", "G", 2, _note("C", 0, 4, duration=16, ntype="whole"), fifths=0),
                _part("P3", "Viola", "C", 3, _note("C", 0, 4, duration=16, ntype="whole"), fifths=0),
                _part("P4", "Violoncello", "F", 4, _note("B", 0, 1, duration=16, ntype="whole"), fifths=0),
            ],
            [("P1", "Violin 1"), ("P2", "Violin 2"), ("P3", "Viola"), ("P4", "Violoncello")],
        )
        root = parse_score(xml)
        report = arrange_tree(root)
        self.assertEqual(report["issue_count"], 2)
        by_part = {i["location"]["part"]: i for i in report["issues"]}
        hi = by_part["P1"]
        self.assertEqual(hi["rule"], "arrange_out_of_range")
        self.assertEqual((hi["review_priority"], hi["repair_mode"]), ("RED", "MANUAL"))
        self.assertEqual(hi["evidence"]["direction"], "above")
        self.assertEqual(hi["evidence"]["written_pitch"], "F#7")  # E7 + major 2nd
        lo = by_part["P4"]
        self.assertEqual(lo["evidence"]["direction"], "below")
        self.assertEqual(lo["evidence"]["written_pitch"], "G#3")  # B1 + major 13th < A3
        self.assertEqual(lo["evidence"]["semitones_outside"], 1)
        # The pitches in the file are the transposed ones — flagged, not shifted.
        parts = root.findall("part")
        self.assertEqual(_pitches(parts[0]), [("F", 1, 7)])
        self.assertEqual(_pitches(parts[3]), [("G", 1, 3)])


class TestArrangeFile(unittest.TestCase):
    def test_refuses_to_overwrite_input(self):
        with self.assertRaises(ValueError):
            arrange_file(REFERENCE, REFERENCE)

    @unittest.skipUnless(REFERENCE.exists(), "EXP-001 reference not present")
    def test_beethoven_excerpt_end_to_end(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "arranged.musicxml"
            report = arrange_file(REFERENCE, out, "sax-quartet")
            self.assertEqual(report["target"], "sax-quartet")
            self.assertEqual([m["instrument"] for m in report["mapping"]],
                             ["soprano-saxophone", "alto-saxophone",
                              "tenor-saxophone", "baritone-saxophone"])
            self.assertEqual([m["written_key_fifths"] for m in report["mapping"]],
                             [1, 2, 1, 2])
            self.assertEqual(report["pitched_notes_total"], 93)
            self.assertEqual(report["issue_count"], 0)
            # The arranged file passes the Stage 1 analyzer cleanly.
            self.assertEqual(analyze_file(out)["issue_count"], 0)
            # Every event survives: same part/measure/onset/duration,
            # pitch exactly the DCT transposition of the source event.
            src_events = _events_from_root(parse_score(REFERENCE.read_bytes()))
            out_events = _events_from_root(parse_score(out.read_bytes()))
            intervals = [dct_of(i) for i in
                         ["soprano-saxophone", "alto-saxophone",
                          "tenor-saxophone", "baritone-saxophone"]]
            expected = sorted(
                (pi, m, onset, transpose_pitch(*pitch, *intervals[pi]), dur)
                for (pi, m, onset, pitch, dur) in src_events)
            self.assertEqual(sorted(out_events), expected)


if __name__ == "__main__":
    unittest.main()
