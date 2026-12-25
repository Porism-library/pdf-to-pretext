# Notes

date: 2026-12-18
model: claude-opus-5-5
claude code: 2.1.353 (Claude Code)
pretext commit: abbc3d0 (2026-12-18)

## Effort

| pass | started | finished | notes |
|---|---|---|---|

Scan: transcription/scan.pdf (scan-with-text).  Text layer: Tesseract 5.3.4, language fra;
see transcription/original-ocr-report.md.

## Pass 1

Scan: University of Toronto, a clean colour scan of yellowed paper.

## OCR

Tesseract, fra.  Whole book: 158 pages in 172 s.  Excerpt: about 20 prose words wrong in
1546 (1.3%).  Systematic: the circumflex of î is lost ("apparait", "connait",
"reconnait"), and accents in italics ("eulerienne", "Traite").  Others: "Jonction" for
an italic fonction, "eflet", "primiuves", "Îl" for Il, "Chap. HE" for III, "ÿ" for y.
Words of the figure read as text ("Fig. :"); the edge of the page read as sideways text.

## Passes 2 and 3

Prose from the text layer checked against the page images, mathematics from 300 to 600
dpi zooms.  Figure 1 redrawn in PreFigure (prefig 0.8.0, installed into the skill's
venv by hand) and compared with the 600-dpi render.  validate.sh clean; build.sh pdf
clean (glyph check; one overfull box under 20 pt); the build read beside the original.
