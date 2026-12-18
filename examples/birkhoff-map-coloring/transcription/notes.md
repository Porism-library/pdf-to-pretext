# Notes

date: 2026-12-18
model: claude-opus-5-5
claude code: 2.1.353 (Claude Code)
pretext commit: abbc3d0 (2026-12-18)

## Effort

| pass | started | finished | notes |
|---|---|---|---|

Scan: transcription/scan.pdf (scan-with-text).  Text layer: Tesseract 5.3.4, language eng;
see transcription/original-ocr-report.md.

## Pass 1

Scan from microfilm (ProQuest's SIM series, via the Internet Archive): black borders, the
gutter's shadow, a finger-like shadow at the left of pages 1, 3 and 5.

## OCR

Tesseract, eng.  Whole volume: see the run's notes in the thread; excerpt: 5 prose words wrong
in about 1320 ("represents" with a speck read as "représents", "Sucha", "cyclie",
"distinet"), and the byline in small capitals read as "Georce D. Birknorr" and the
closing "Princeton University" as "PrINcETON".  The edge of the microfilmed page was read
as a line of sideways text on page 4 ("[set sideways on the page: ...]"): noise.

## Passes 2 and 3

Prose from the text layer checked against the page images, mathematics from 300 to 900
dpi zooms.  validate.sh clean, build.sh pdf clean (glyph check, no overfull boxes),
every page of the build read beside the original.  As a check on the reading, not a
correction: the coefficients on page 4 agree with the printed values of (i, k) under the
final formula.
