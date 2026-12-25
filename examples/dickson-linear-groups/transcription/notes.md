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


## OCR

Tesseract, eng, on a scan made from microfilm.  Whole book: 334 pages in 218 s; 86.3% agreement with the Internet Archive's OCR, and 23% of words below confidence 60 (mathematics is dense).  Excerpt: 2 prose words in 481 wrong ("represented", smudged, read as "pate").

## Passes 2 and 3

Prose from the text layer checked against the page images; mathematics from the images.  validate.sh clean, build.sh pdf clean (glyph check, no overfull boxes), every page of the build read beside the original.  HTML not built: runestone.academy is unreachable from this machine.  compare.py is not informative here: the excerpt's pages hold text outside the transcribed part.
