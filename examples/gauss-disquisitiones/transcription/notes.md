# Notes

date: 2026-12-18
model: claude-opus-5-5
claude code: 2.1.353 (Claude Code)
pretext commit: abbc3d0 (2026-12-18)

## Effort

| pass | started | finished | notes |
|---|---|---|---|

Scan: transcription/scan.pdf (scan-with-text).  Text layer: Tesseract 5.3.4, language lat;
see transcription/original-ocr-report.md.

## Pass 1

Scan: Smithsonian Libraries, a colour scan of foxed paper with show-through.

## OCR

Tesseract, lat.  Whole book: see the run's report.  Excerpt: about 1 prose word in 5
wrong (19% of 379, counted as words missing from the OCR); the library's own OCR, kept
as library.txt by the skill since, has 13%.  The title page block came out as nonsense
("BE TTTTS PaiMa"), the drop capital S of art. 1 was lost, and the footnotes, in a
smaller font with long s, were read worst ("miühifeflo" for manifeſto).

## Passes 2 and 3

Every line read on 170 to 260 dpi zooms, the doubtful words at 500 to 1200 dpi.
validate.sh clean; build.sh pdf clean (glyph check, no overfull boxes); the build read
beside the original.
