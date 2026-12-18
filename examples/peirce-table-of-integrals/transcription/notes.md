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

Scan: University of California Libraries, clean.  An old-style figure face: 8 looks like S,
4 like +.

## OCR

Tesseract, eng.  Whole book: 162 pages in 90 s (most of the book is formulas; agreement
with the Internet Archive's OCR is not a useful measure here).  Excerpt, 270 numbers:
5 decimal points lost (1.5632 as "15632"), 1 "8" read as "S", 2 "4" read as "+", 1 "8"
of a degree as "§".  Every other number right.

## Check of the numbers

The OCR's numbers, with the lost decimal points restored and S, + read as 8, 4, were
compared with K and E computed for each angle: all 180 agree to within rounding.  The
places the OCR had to be helped were zoomed at 600 dpi and read.  For a numerical table
whose values can be computed, this is the check; it is evidence for the reading, never a
correction of the print.

## Passes 2 and 3

validate.sh clean; build.sh pdf clean but for the tabular, 28 pt wider than the text
block.
