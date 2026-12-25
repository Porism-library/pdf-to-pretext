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

Scan: University of Toronto; a reader's pencil and highlighter marks on these pages.

## OCR

Tesseract, eng.  Whole book: 366 pages in 289 s.  Excerpt: 12 prose words wrong in about
1300 ("dines" for italic lines, "wnited", "contams", "aceustomed", "Sinee", "concwrrent",
"Tf").  The reader's pencil circles destroyed the labels they enclose: "The Assumptions
of Alignment, A:" came out "Afi Assumvrioss or Ausoxwent, A>", "A2." as "A2/If", "A3" as
"(A3".  Small capitals: "TurorEM", "Derixition".  Figure labels read as text ("Fie, 3").

## Passes 2 and 3

Prose checked against the page images; the three figures redrawn in PreFigure as their
constructions and laid beside 600-dpi renders.  validate.sh clean; build.sh pdf clean
(glyph check, no overfull boxes); the build read beside the original.
