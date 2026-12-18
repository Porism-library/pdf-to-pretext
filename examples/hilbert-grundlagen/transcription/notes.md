# Notes

date: 2026-12-18
model: claude-opus-5-5
claude code: 2.1.353 (Claude Code)
pretext commit: abbc3d0 (2026-12-18)

## Effort

| pass | started | finished | notes |
|---|---|---|---|

Scan: transcription/scan.pdf (scan-with-text).  Text layer: Tesseract 5.3.4, language deu;
see transcription/original-ocr-report.md.

## Pass 1


## OCR

Tesseract, language deu.  Whole book: 102 pages in 95 s; 96.9% of words agree with the Internet Archive's own OCR.  Excerpt: about 3% of the prose words wrong, nearly all labels and short words: "II" read as "Il" or "IL", "§ 3" as "88", "Wenn" as "Wem", "Es" as "Ls", "ausserhalb" as "uusserhalb", "stets" as "steis".  On a neighbouring page Tesseract read c as e throughout ("Streeke", "wiehtigsten") at high confidence: the confidence report does not catch a consistent misreading.

## Passes 2 and 3

Prose from the text layer checked against the page images; mathematics from the images.  validate.sh clean, build.sh pdf clean (glyph check, no overfull boxes), every page of the build read beside the original.  HTML not built: runestone.academy is unreachable from this machine.  compare.py is not informative here: the excerpt's pages hold text outside the transcribed part.

PreTeXt sets `q` in German as „…” (U+201E, U+201D); German typography closes with “ (U+201C).  An upstream note.
