# Manifest

Henri Lebesgue, Leçons sur l'intégration et la recherche des fonctions primitives
(Gauthier-Villars, 1904), Chapitre I, article I, printed pages 1 to 7 (pages 1 to 7 here,
pages 15 to 21 of the scan).  In French.

## 1. Front matter

The book's half-title on page 1 ("Leçons sur l'intégration et la recherche des fonctions
primitives") is not part of the chapter and is left out.  The article is the chapter:
title "L'intégrale avant Riemann" (small capitals under "Chapitre I.").

## 2. Divisions

| original | page | title | identifier |
|---|---|---|---|
| I. | 1 | L'intégration des fonctions continues | `section-integration-fonctions-continues` |

## 3. Numbered items

| original | page | class | identifier | notes |
|---|---|---|---|---|
| Fig. 1 | 2 | `figure` | `figure-aire-sous-courbe` | cited "(fig. 1)" on page 2 |

### Numbered equations

| original | page | inside | identifier |
|---|---|---|---|
| (1) | 7 | last paragraph but one | `equation-integrale-indefinie` |

Unnumbered displays: 11.

Footnotes (8, numbered (1), (2) on each page): page 2 "S(x)"; page 3 "fonctions
continues"; page 4 "très particulières" (two paragraphs), "Riemann"; page 5 "précédente";
page 6 "quelconque", "a et b"; page 7 "fonctions primitives".

## 4. Numbering

Divisions, blocks, equations, figures through the article (level 0), so that the figure
is "Figure 1" and the equation "(1)".  The section's Roman "I." becomes "1".

## 5. Macros and notation

| notation | written as | note |
|---|---|---|
| ε | `\varepsilon` | the open form |
| η(ε) | `\eta(\varepsilon)` | |
| ≦, ≧ | `\leqq`, `\geqq` | as printed |
| capitals F, S, K, L, X, A, B in formulas | plain math letters | French typography sets them upright: typography |

No macros.

## 6. Bibliography

None: the works cited in footnotes (Goursat, Humbert, Picard) are cited in the text of the
footnotes, with titles as `pubtitle`.

## 7. Figures and tables

Fig. 1, page 2: a line drawing (raster, part of the page picture).  Redrawn in PreFigure
from a 600-dpi render, sampled every 20 pixels; the dotted lines of the bounds placed at
the curve's measured maximum and minimum, where the drawing makes them tangent.

## 8. Render risks

`\leqq`, `\geqq` (amssymb): verified in the PDF.

## 9. Unreadable

Nothing.

## 10. What looks wrong in the original, kept as printed

- Page 6, "le maximum de a_{i-1} − a_i": the differences are negative as printed.
- Page 1, "A l'époque" without an accent on the capital, as French printers did.

## 11. Judgments

- Footnote 1 of page 4 has two paragraphs; `fn` holds no `p`, so they are one paragraph.
- "2<sup>e</sup> Partie" (page 2): PreTeXt has no superscript in text; written "2e".
- Page 6, "les deux Ouvrages cités page 2": kept as words, since the reference is to a
  page of the book, not to an element.
- The spaces French typography puts before ":" are kept, as no-break spaces.
- Apostrophes are written ' (PreTeXt asks for the keyboard character).
- "(fig. 1)" is an `xref`, which PreTeXt sets "Figure 1": the wording of a reference.
