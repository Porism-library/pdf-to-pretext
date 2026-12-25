# Notes

date: 2026-12-18
model: claude-opus-5-5
claude code: 2.1.353 (Claude Code)
pretext commit: abbc3d0 (2026-12-18)

## Effort

| pass | started | finished | notes |
|---|---|---|---|
| OCR | 21:03 | 21:03 | Tesseract, 4 pages, under 5 s (the whole 84-page book: 29 s on 4 cores) |
| 1 | 21:04 | 21:10 | manifest; zooms to settle symbols |
| 2 | 21:10 | 21:13 | three sections |
| 3 | 21:13 | 21:20 | validate, build PDF, compare, page-by-page reading |
| figure | 21:20 | 21:40 | Fig. 1 recreated in PreFigure, compared with the crop side by side |

Scan: transcription/scan.pdf (scan-with-text).  Text layer: Tesseract 5.3.4, language eng;
see transcription/original-ocr-report.md.

## Pass 1


Survey of a 4-page excerpt (Chapter I, articles 1 to 3).  OCR report: 1481 words, 186 below
confidence 60, nearly all of them mathematics read as letters.  Prose errors found by
reading the page images against the text layer, pages 1 and 2: "THE" in small capitals
read as "Tue", "et seq." as "et seg.", "Infinitärcalcül" as "Infinitércaleil", "increase"
(italic) as "inerease", "unity" (italic) as "wnzty", "limit" as "limif".  About 6 in 650
words of prose, every one in small capitals or italics.

## Pass 2

Prose from the text layer, corrected against the page images; all mathematics from the
images.  Symbols settled at 300 to 600 dpi (manifest, sections 5 and 11).

## Pass 3

- validate.sh: clean; every reference has its target.
- build.sh pdf: succeeds; no overfull boxes; glyph check clean.
- build.sh html: not run.  This machine's network refuses runestone.academy, from which
  PreTeXt's HTML build fetches its static files.
- compare.py: similarity 0.770.  Accounted for: article 4 on page 4 is outside the excerpt
  (216 words); the rest are the OCR's readings of mathematics (the lost "symbols" ¢ » « °
  £ ¥ are OCR's guesses at φ and the relation signs), running heads, and the signature
  marks "H." and "1—2".  On a scan, compare.py's score is a floor set by the OCR.
- Every page of the build read beside the original.

Fig. 1 is now a PreFigure diagram (manifest, section 7), with annotations for a screen
reader; its PDF needed rsvg-convert, installed for it.  Read beside the crop: every line,
point, and label is where the original has it, to within a line's width.

Differences that remain: numbering of the figure (Figure 2.1 for Fig. 1); the figure's
labels are in math italic where the original's capitals are sans serif; the relation with
a bar is drawn with `\genfrac`, a little smaller than Hardy's; the figure is placed after
its paragraph rather than beside it.
