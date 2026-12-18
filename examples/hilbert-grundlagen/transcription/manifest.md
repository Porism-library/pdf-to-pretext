# Manifest

The survey of the whole document (pass 1).  Everything here is fixed before any section
is written, so that identifiers, numbering, macros, and the bibliography agree across the
sections.  Count the tables against the assembled source at the end.

## 1. Front matter

Title; authors with affiliations and emails, and where they are printed; date, keywords,
subject codes (only what the document prints); abstract; acknowledgements; funding.

## 2. Divisions

| original | page | title | identifier |
|---|---|---|---|

## 3. Numbered items

| original | page | class | identifier | notes |
|---|---|---|---|---|

### Numbered equations

| original | page | inside | identifier |
|---|---|---|---|

Unnumbered displays: (a count)

Footnotes: (each with its page and the words it hangs on)

## 4. Numbering

The original's scheme, and the `numbering` element that mimics it.  Where they must
differ, say so here.

## 5. Macros and notation

| notation | written as | note |
|---|---|---|

## 6. Bibliography

| # | identifier | CSL type | DOI |
|---|---|---|---|

## 7. Figures and tables

Each figure: page (the PDF's page number), what it is (vector, raster, composite), how it
splits into panels, and each panel's name.  The same list, as `figure-spec.json` here, is
what `scripts/crop-figures.py` reads.  Each table: page, shape.

## 8. Render risks

Constructs whose appearance depends on a font feature; verify each in every built output.

## 9. Unreadable

Page and place of anything that could not be read.  A formula is never guessed.

## 10. What looks wrong in the original, kept as printed

## 11. Judgments

Decisions the page did not settle (where an upright remark ends, whether a sentence
belongs to a block), each with its reason.

- The excerpt is § 3 of Kapitel I; the article's title is the chapter's, and § 3 becomes Section 1 (numbering).
- The heading of § 3 carries a footnote; PreTeXt allows none in a title, so it hangs on the first words of the section.
- The axioms II 1 to II 5 are labels the text cites ("II 1—4", "Axiom II 5"): a narrow `dl` titled with the labels, cited by `xref` with `text="title"`.  The range renders "II 1–II 4" where Hilbert prints "II 1—4" (wording of a reference).  The definition interrupts the axioms, so there are two lists.
- "Erklärung" and "Definition" are run-in heads in spaced type; kept as `em` words opening the paragraph, since a `definition` block would add a word and a number Hilbert does not print.
- The axioms are set in italic: typography, not kept.
- Old spellings kept: definiren, giebt, heissen.
- Figs. 1 to 3 redrawn in PreFigure from 600-dpi renders: tick positions on the lines from columns of dark pixels; the triangle's corners and the line a from their pixels.

## 12. Advice for the authors

A transcription is the one time a paper is set by five renderers its authors never use,
and a few things that are the authors' to change would set better in every one of them.
Nothing below was applied to the transcription; it is offered in case it is useful.

(One line each: the construct, where it is, what would set better.  Structure, never
style.  Leave the section with its opening paragraph when there is nothing to say.)
