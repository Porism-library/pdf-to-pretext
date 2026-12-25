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

Tesseract, eng.  Whole book: 648 pages in 236 s; 90.0% agreement with the Internet Archive's OCR.  Excerpt: 1 prose word in 452 wrong ("arc" read as "are").

## Passes 2 and 3

Prose from the text layer checked against the page images; mathematics from the images.  validate.sh clean, build.sh pdf clean (glyph check, no overfull boxes), every page of the build read beside the original.  HTML not built: runestone.academy is unreachable from this machine.  compare.py is not informative here: the excerpt's pages hold text outside the transcribed part.
