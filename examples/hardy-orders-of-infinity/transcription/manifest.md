# Manifest

The survey of the whole document (pass 1).  Everything here is fixed before any section
is written, so that identifiers, numbering, macros, and the bibliography agree across the
sections.  Count the tables against the assembled source at the end.

## 1. Front matter

Excerpt of a book: G. H. Hardy, *Orders of Infinity* (Cambridge Tracts 12, 1910), printed
pages 1 to 4 (PDF pages 1 to 4 of the excerpt, 15 to 18 of the scan).  No front matter in
the excerpt; the article's title is the chapter heading.  Public domain in the US.

| original | page | title | identifier |
|---|---|---|---|
| I. Introduction (chapter) | 1 | Introduction | article-orders-of-infinity-introduction (the article itself) |
| 1 | 1 | (none) | section-orders-of-greatness |
| 2 | 2 | (none) | section-rate-of-increase |
| 3 | 3 | (none) | section-bounded-ratios |
| 4 | 4 | (none) | not transcribed: the excerpt ends before it |

## 3. Numbered items

| original | page | class | identifier | notes |
|---|---|---|---|---|

### Numbered equations

| original | page | inside | identifier |
|---|---|---|---|

Unnumbered displays: (a count)

Footnotes: page 1, on "analysis" (Hardy's Course of pure mathematics); page 3, on the
negation of a relation.  Original marks: asterisks.

## 4. Numbering

The original's scheme, and the `numbering` element that mimics it.  Where they must
differ, say so here.

## 5. Macros and notation

| notation | written as | note |
|---|---|---|
| greater increase, less increase | `\succ`, `\prec` | |
| equal increase | `\asymp` | |
| ratio tends to a limit: asymp with a bar between its arcs | `\asympeq`, macro, `\genfrac` of smile over frown | no such character in Unicode or amsmath; nearest robust form |
| bounded ratio | `\succcurlyeq`, `\preccurlyeq` | read at 600 dpi: curly, not slanted |

## 6. Bibliography

| # | identifier | CSL type | DOI |
|---|---|---|---|

## 7. Figures and tables

Each figure: page (the PDF's page number), what it is (vector, raster, composite), how it
splits into panels, and each panel's name.  The same list, as `figure-spec.json` here, is
what `scripts/crop-figures.py` reads.  Each table: page, shape.

Fig. 1, page 3: a line drawing in the scan, beside a paragraph in small type, no caption
words.  Cropped from the scan with `pdftool.py crop` (raster, so one panel).  The crop
keeps a faint vertical rule at its right edge from the page.

Recreated in PreFigure (Zach asked for it, 2026-12-18).  Read off a 600-dpi render of the
crop: the axes, the four ordinates (columns of dark pixels at the foot), and each curve
sampled every 20 pixels across, the curves told apart by their order in each column.
phi1 and phi2 are splines through 9 and 8 of those points; f is a polyline P1 P2 P3 P4 and
its last point, since its pieces are straight in the drawing.  Hardy's text fixes which
curve each P lies on (f = phi1 at x1, x3; f = phi2 at x2, x4), and the points were placed
on those curves.  Labels are set by PreFigure in math italic; the original's P, O, X, Y
are sans serif: typography.

## 8. Render risks

Constructs whose appearance depends on a font feature; verify each in every built output.

- `\asympeq` (above): checked in the PDF build; HTML not built here (see notes).

## 9. Unreadable

Page and place of anything that could not be read.  A formula is never guessed.

## 10. What looks wrong in the original, kept as printed

- Page 1: "tbat" for "that" (a broken h, read at 300 dpi).  Transcribed as printed.

## 11. Judgments

Decisions the page did not settle (where an upright remark ends, whether a sentence
belongs to a block), each with its reason.

- Hardy's articles 1, 2, 3 have numbers and no titles.  Each is a `section` with an empty
  `title`, so PreTeXt prints the original's numbers.  "§ 2" becomes an xref ("Section 2").
- The four cases of article 2 are an `ol` marked (i).  The paragraphs between case (iii)
  and case (iv) are set at paragraph indent in the original; they are kept inside item
  (iii), since case (iv) opens with its own label after them.  The small-type example and
  its figure go in item (iv).
- Page 1, "(x^a), where a is": the letter is alpha, not the italic a of "nearly equal to
  a" a few lines up: compared side by side at 600 dpi, it has no hook at the top.
- "(v. § 3)" refers to Chapter V, outside the excerpt: kept as text.
- Hardy's single quotation marks become `q`, which PreTeXt sets as double: typography.
- The list of theorems on page 4 is one `md`, each line left aligned, with `\text`.

## 12. Advice for the authors

A transcription is the one time a paper is set by five renderers its authors never use,
and a few things that are the authors' to change would set better in every one of them.
Nothing below was applied to the transcription; it is offered in case it is useful.

(One line each: the construct, where it is, what would set better.  Structure, never
style.  Leave the section with its opening paragraph when there is nothing to say.)
