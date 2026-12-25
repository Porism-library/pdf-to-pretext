# Worked example: a scanned book, Chapter I articles 1 to 3

G. H. Hardy, *Orders of Infinity: the 'Infinitärcalcül' of Paul du Bois-Reymond*,
Cambridge Tracts in Mathematics and Mathematical Physics 12, Cambridge University Press,
1910.  Printed pages 1 to 4, from the Cornell University Library scan at the Internet
Archive, item `cu31924001523426`.  Published in 1910, the book is in the public domain in
the United States.

This is the first test of the skill on a scan.  The scan's own text layer was replaced by
Tesseract's (`scripts/ocr.py`, run by `new-transcription.sh`); the prose was taken from
it and checked against the page images, and the mathematics was read from the images.

## What to read

- `transcription/original-ocr-report.md`: what the OCR made of the four pages, and the
  words it doubted.
- `transcription/notes.md`: the OCR's errors in the prose, counted on two pages, and how
  the comparison with a scan is read.
- `transcription/manifest.md`: the judgments a scan of an old book asks for (articles
  with no titles, a relation sign with no Unicode character, alpha against italic a, a
  printer's broken letter kept as printed).
- The figure was cropped from the scan (`assets/`) and then redrawn as a PreFigure
  diagram, which is what the source holds; the generated diagram is in
  `generated-assets/`, so the example builds without PreFigure installed.
- `transcription/upstream-notes.md`: what this taught the skill, now in
  `references/scans.md`.

To build it again from the scan, fetch the PDF from the Internet Archive, keep PDF pages
15 to 18, and give them to `scripts/new-transcription.sh`.
