# Scans

A scan is a document whose pages are pictures: an old book or paper photographed by a
library, with or without a text layer that somebody's OCR laid over it.
`scripts/new-transcription.sh` recognizes one (`scripts/ocr.py check`) and reads it with
Tesseract (`scripts/ocr.py run`) before anything else, so that every later step finds a
text layer where it expects one.  What changes for a scan is where the words come from
and how far to trust them; the passes are the same.

## What OCR gives, and what it does not

- **The words, nearly right.**  On a clean scan of a well-printed book, Tesseract reads
  ordinary roman prose almost without error.  Its errors gather in small capitals ("THE"
  as "Tue"), italics ("unity" as "wnzty", "et seq." as "et seg."), accented and foreign
  words, and letters damaged in the print.  So read every italic word, every small
  capital, and every foreign word against the page image, and the rest of the prose
  sentence by sentence as you transcribe it.
- **Never the mathematics.**  A formula comes out as letters, digits, and currency signs
  (φ as "¢", a relation sign as "X" or "»").  The mathematics is read from the page image,
  as it is for every document this skill transcribes; on a scan there is no font to ask
  (`pdftool.py fonts` shows only the OCR's own invisible font), so symbols that look alike
  are settled by zooming, at 600 dpi when 300 is not enough, and by comparing the glyph
  with a known one on the same page.
- **How good, in numbers.**  On five books of 1899 to 1915 (English, one German, one
  scanned from microfilm), Tesseract got wrong between none and 1 in 100 words of
  English prose, and 3 in 100 of German, where most errors were labels ("II" as "Il",
  "§ 3" as "88").  Words that the OCR splits at a line break or a page turn are joined by
  hand.
- **Other languages.**  `new-transcription.sh ... --lang deu` (Tesseract's names: deu,
  fra, ita, lat, and `eng+deu` for a mixture).  The language data is a package of its own
  (`tesseract-ocr-deu` and so on); `check-setup.sh` lists what is installed.
- **A confidence for every word.**  `transcription/original-ocr-report.md` gives each
  page's mean confidence and lists every word below 60 with its box, in the pixels of the
  150-dpi page images, ready for `pdftool.py zoom`.  Most entries are mathematics and need
  nothing.  A page whose mean confidence is far below its neighbours' is a bad scan of
  that page, or a page in another language, and is read with special care.  But the
  report cannot catch a misreading made consistently: on one page of Hilbert's
  Grundlagen, Tesseract read every c as e ("Streeke") at high confidence.  Reading the
  prose against the image is the check; the report only says where to look first.

The scan itself is kept as `transcription/scan.pdf`; `original.pdf` is the same pages with
the new text layer.  A text layer that came with the scan (a library's, a digitizer's) is
taken off first, so the words have one known source, which the notes name.

## Do not correct the printer

The fidelity principle holds for a printer's error as for an author's: a broken letter
that reads "tbat" is transcribed "tbat", and listed in the manifest under what looks
wrong.  Tell a damaged letter from an OCR error by the image, never by the sense.

## Old typography

- Small capitals at the start of a section or chapter are typography: transcribe the
  words in ordinary case.
- Single quotation marks become `q`, which PreTeXt sets in its own style: typography.
- The long s (ſ), ligatures (æ, œ, ﬀ), and spellings of the time ("shew", "connexion",
  "formulae") are kept as printed; only ligatures that are purely typographic (ﬁ, ﬂ)
  become their letters.
- Running heads, page numbers, and the printer's signature marks at the foot of a page
  ("H.", "1—2") are not part of the text.
- An old book numbers its articles (1, 2, 3, ...) with no titles and cites them as "§ 2".
  An article is a division with an empty title (`<title/>`), which validates and prints
  the number alone; the citation is an `xref`.
- Old signs with a modern equivalent of the same meaning are set in the modern form and
  the difference recorded: =|= (not equal, with a vertical stroke) is `\neq`.
- Run-in heads ("Example. —", "Corollary. —", "Fermat's Theorem. —") become the matching
  block, titled with the name when there is one.  When no "Proof" is printed, the argument
  is plain paragraphs after the block, not a `proof`, which would add the word.  Spaced
  run-in heads that are not a block's name ("Erklärung") stay words of the paragraph.
- A footnote on a heading: PreTeXt allows none in a `title`.  Hang it on the first words
  of the division and record the move.
- Text between a division's heading and its first subdivision (2·1 before 2·11) goes in
  an `introduction`.
- Labels the text cites, such as axioms "II 1" to "II 5", are a narrow `dl` titled with
  the labels and cited with `xref text="title"`; a range is `xref first= last=`.
- Notation of the time may have no Unicode character and no LaTeX command (a relation
  sign with a bar added, a symbol of the author's own).  Build it in a macro from what
  MathJax and LaTeX share, verify it in the build, and record the difference.

## Figures

A figure of a scan is part of a page picture.  `pdftool.py crop` cuts it out, as PDF and
SVG, as it cuts a raster figure from any PDF; check the crop's edges, since a scan's
margins are not where the page's coordinates say.

A redrawing in PreFigure is worth more for a scan than for a born-digital paper, since the
crop is a blurred picture that a screen reader cannot describe.  A scan's line drawing is
all one color, so `trace-curve.py` cannot tell its curves apart where they cross.  Instead,
render the crop at 600 dpi and sample it column by column: in each column of pixels, the
runs of dark pixels are the lines it crosses, and their order from the top names them.
Sample every 20 pixels; take the axes and the vertical and horizontal lines from rows and
columns that are dark along most of their length.  Measure the diagram in those pixels
(one unit, a hundred), so the numbers can be checked against the render.  Where the text
says a point lies on a curve, put it there.  Then lay a render of the built diagram
beside the crop, and correct until nothing differs by more than a line's width.  The
PreFigure diagrams are generated before the builds with
`pretext -c prefigure -f svg` and `-f pdf` (`-p` the publication file, `-d
generated-assets/prefigure`); the PDF format needs `rsvg-convert`.

When the text says how a figure is constructed (points on a circle, tangents at them, a
point dividing a segment), recover the construction's few parameters from the
measurements, check the residuals, and draw the construction exactly: a circle fitted to
four vertices of Lamb's inscribed polygon missed them by a pixel, and the tangents
computed from it fell on the drawn ones.  Where the drawing departs from the
construction (further points that are not the arcs' midpoints), keep the drawing.
Labels are math (`<m>A</m>`); `\mathsf{}` when the original's capitals are sans serif.
Keep a diagram's `dimensions` near its printed size in points, or its labels come out
too small for the lines.

## Comparing with the original

`compare.py` reads the original's text layer, which on a scan is the OCR's.  Its
similarity is therefore a floor: every formula is counted as absent, and its list of
lost symbols is the OCR's guesses at mathematics.  Account for them as such in the
notes, and rely on reading the pages side by side.

## Excerpts

A scan's page numbers are not the book's.  Find the excerpt's pages on a contact sheet of
page images, and check its first and last page before laying out the project: a division
that runs onto the next page is easy to cut short.

## Books

The skill's project is an article.  A book is transcribed a chapter at a time, each
chapter a project of its own whose article is the chapter, until the skill has a book
mode; the chapter's printed heading is the article's title.
