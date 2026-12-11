# exp001 — OMR ground-truth test case: SOURCES

## Piece

- **Piece title:** String Quartet No.1 in F major, Op.18 No.1 (all 4 movements in one score)
  - I. Allegro con brio · II. Adagio affettuoso ed appassionato ·
    III. Scherzo: Allegro molto · IV. Allegro
  - (movement/tempo words above were read from the downloaded MusicXML itself)
- **Composer:** Ludwig van Beethoven (1770–1827, died 1827 — long-dead, public domain)
- **Instrumentation:** String quartet — Violin 1, Violin 2, Viola, Violoncello (4 parts)
- **Why this piece:** It is the same work the project used earlier as TC02
  (Beethoven Op.18 No.1), it is a realistic multi-staff OMR target (4 staves,
  dense Classical quartet writing), and — decisively — the score PDF and the
  reference MusicXML are **both exported from the same MuseScore source file**
  in the same upstream directory, so image and ground truth match by construction
  rather than by manual edition-matching.

## Source

- **Source name:** OpenScore String Quartets (OpenScore / OSSQ)
- **Catalogue page (licence + format provenance verified here):**
  https://fourscoreandmore.org/openscore/stringquartets/
  - Catalogue entry: Beethoven, Ludwig van — "String Quartet No.1, Op.18 No.1",
    Our ID **8071278**, 4 movements, Score Files: MuseScore / MusicXML / PDF.
  - The catalogue states, verbatim in substance: score files are provided as
    (1) MuseScore, (2) MusicXML, (3) "PDF images (converted directly from the
    MuseScore, so layout should be correct)"; and "These PDFs are made
    directly from the MuseScore". It also warns MusicXML "layout may be broken"
    (i.e. note content is authoritative, MusicXML pagination/layout is not).
- **Upstream repository:** https://github.com/OpenScore/StringQuartets
  - Repository README, "License and acknowledgement" section, verbatim:
    "These scores are released under Creative Commons Zero (CC0). See LICENSE.txt."
    (with a non-binding request to credit OpenScore String Quartets)
  - Score directory:
    `scores/Beethoven,_Ludwig_van/String_Quartet_No.1,_Op.18_No.1/`
    containing `sq8071278.mscx` (the common MuseScore source, 15,084,772 bytes,
    **not** downloaded here), `sq8071278.mxl`, `sq8071278.pdf`, plus per-part PDFs.
- **Exact download URLs used:**
  - MusicXML (MXL):
    https://raw.githubusercontent.com/OpenScore/StringQuartets/main/scores/Beethoven%2C_Ludwig_van/String_Quartet_No.1%2C_Op.18_No.1/sq8071278.mxl
    (the catalogue links the same file as
    https://raw.githubusercontent.com/OpenScore/StringQuartets/refs/heads/main/scores/Beethoven,_Ludwig_van/String_Quartet_No.1,_Op.18_No.1/sq8071278.mxl)
  - Score PDF:
    https://raw.githubusercontent.com/OpenScore/StringQuartets/main/scores/Beethoven%2C_Ludwig_van/String_Quartet_No.1%2C_Op.18_No.1/sq8071278.pdf
  - Licence text (repo root LICENSE.txt):
    https://raw.githubusercontent.com/OpenScore/StringQuartets/refs/heads/main/LICENSE.txt
- **Download date:** 2026-12-11

## Licence

- **Data licence: CC0 1.0 Universal (Creative Commons Zero, public domain dedication)**
  - Verified three ways: (1) upstream repo README statement quoted above,
    (2) the repo's own `LICENSE.txt`, downloaded here as `LICENSE-CC0.txt`
    (full CC0 1.0 legal code), (3) the MusicXML's own credit lines read
    "OpenScore (CC0)".
  - CC0 permits copying, modifying, distributing and redistributing the files,
    including in a public GitHub repository, with no permission or attribution
    legally required (attribution to OpenScore String Quartets is kept here as
    a courtesy, as the upstream project requests).
  - The underlying composition is itself public domain (Beethoven, d. 1827).
  - No copyrighted modern edition is involved: this is OpenScore's own
    CC0-dedicated transcription, not a scan of a modern urtext edition.

## Files downloaded (all in this directory)

| File | Bytes | SHA-256 |
|---|---|---|
| `sq8071278.mxl` | 240,096 (upstream listing) | `4d826dc1397e8346e164be0b4492ede834b6827fb2c087e601a247bde0ea17ac` |
| `sq8071278.musicxml` | 6,631,602 | `533860a768ab6a9eb91337dd997f2eeb759cd4dcd1caef29bedde22c466fa558` |
| `sq8071278.pdf` | 1,135,935 | `6f5f3136b2086591ab780e826c44b2d58a6e1f8bc79d93242e78682bc27ce167` |
| `sq8071278_page1.png` | 272,191 | `215956b649a70e30530530214297b35e958a1128da0aab61bc0e6cf02811be75` |
| `LICENSE-CC0.txt` | 7,048 | `a2010f343487d3f7618affe54f789f5487602331c0a8d03f49e9a7c547cf0499` |
| `SOURCES.md` | this file | — |

- `sq8071278.mxl` is the original compressed MusicXML (zip) as downloaded;
  the extracted score XML was copied to `sq8071278.musicxml` for convenience
  (byte-identical, same hash above). The unzipped `mxl_unzipped/` working
  copy was removed after verification to keep the repository lean; the
  `.mxl` above is the canonical artifact and re-extracts to the same bytes.
- `sq8071278_page1.png` was rendered locally on 2026-12-11 from page 1 of the
  downloaded `sq8071278.pdf` with `pdftoppm -png -r 200 -f 1 -l 1`
  (movement I opening — the recommended first OMR excerpt). It is a derived
  rendering of the CC0 PDF, so it inherits CC0.

## Verification (2026-12-11, python3 `xml.etree.ElementTree`)

- MusicXML parses cleanly: root `score-partwise`, MXL zip integrity OK.
- **Parts: 4** — P1 Violin 1, P2 Violin 2, P3 Viola, P4 Violoncello.
- **Measures: 949 per part** (3,796 measure elements across all parts;
  all 4 movements concatenated in one score, as in the upstream MuseScore file).
- **Notes (approx.): 14,134 pitched notes** (16,340 `<note>` elements in total
  including rests: Vn1 4,187 pitched / 4,723 total, Vn2 3,790 / 4,333,
  Va 3,365 / 3,846, Vc 2,792 / 3,438).
- Work title inside the file: "String Quartet No.1, Op.18 No.1";
  credits include "Ludwig van Beethoven" and "OpenScore (CC0)".
- PDF (`pdfinfo`): Title "String Quartet No.1, Op.18 No.1", Creator "MuseScore",
  **24 pages**, A4, PDF 1.3, not encrypted. (The PDF's internal CreationDate
  reads 2026-08-09 — that is the upstream file's own timestamp, not the
  download date.)

## Edition-matching caveats (honest notes)

1. **Same-source, not same-scan:** The PDF is a clean MuseScore typesetting
   exported from the same `sq8071278.mscx` as the MusicXML, so pitch/rhythm
   ground truth matches the PDF by construction. It is **not** a historical
   scanned edition — OMR results on it will be optimistic compared with
   19th/20th-century scans (no paper noise, modern fonts/spacing).
2. **MusicXML layout is not authoritative:** Per the catalogue, the MusicXML
   export's layout "may be broken"; use it for note content, and the PDF for
   what the score actually looks like on the page.
3. **Transcription provenance:** OpenScore's transcription is based on a
   source edition linked from the catalogue to IMSLP, but the files here are
   OpenScore's transcription, not that IMSLP edition. Any transcription errors
   in OpenScore's version are, for this test case, the ground truth.
4. **Size:** This is the complete 4-movement quartet (949 measures, 24 pages),
   larger than a minimal excerpt. Start evaluation with movement I, page 1
   (`sq8071278_page1.png`) or the first pages of the PDF, and expand from there.
5. The upstream MuseScore source file (`sq8071278.mscx`, ~15 MB) was **not**
   downloaded; it is not needed to use the PDF + MusicXML pair, and can be
   fetched from the same upstream directory URL pattern if ever required.

## Derived files added 2026-12-11 (EXP-001)

| File | Derivation |
|---|---|
| `system1_m1-8_300dpi.png` | Page 1 of `sq8071278.pdf` rendered at 300 dpi (`pdftoppm -r 300`), cropped to system 1 (measures 1–8, all 4 staves). SHA-256 `7728643406c07ef7…` |
| `reference_m1-8.musicxml` | `sq8071278.musicxml` trimmed to the first 8 measures of each part by `experiments/extract_excerpt.py` (verbatim measure elements, no re-engraving). SHA-256 `e7650db83a82eb14…` |
