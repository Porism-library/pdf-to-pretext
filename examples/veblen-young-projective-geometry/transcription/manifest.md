# Manifest

Oswald Veblen and John Wesley Young, Projective Geometry, Volume I (Ginn, 1910),
Chapter I, articles 6 and 7, printed pages 15 to 18 (pages 1 to 4 here, pages 29 to 32 of
the scan).  The copy was read by someone with a pencil and a highlighter: labels circled,
headings underlined, dots in some point circles of the figures, a yellow band over
Theorem 4.  None of it is transcribed.

## 1. Front matter

The article is the chapter: "Chapter I", title "Theorems of Alignment and the Principle
of Duality" (page 1).  Running heads ("Theorems of Alignment and Duality [Chap. I",
"§ 7] The Plane") left out.

## 2. Divisions

| original | page | title | identifier |
|---|---|---|---|
| 6 | 1 | The assumptions of alignment | `section-assumptions-of-alignment` |
| 7 | 3 | The plane | `section-plane` |

## 3. Numbered items

| original | page | class | identifier | notes |
|---|---|---|---|---|
| A 1, A 2, A 3 | 2 | `dl` items | `assumption-two-points-line-exists`, `assumption-two-points-line-unique`, `assumption-triangle-transversal` | under "The Assumptions of Alignment, A:"; cited "(A 1, A 2)", "(A 3)" |
| Fig. 3 | 2 | `figure` | `figure-assumption-a3` | |
| Theorem 1 | 3 | `theorem` | `theorem-two-points-one-line` | |
| Theorem 2 | 3 | `theorem` | `theorem-line-determined-by-any-two-points` | |
| Theorem 3 | 3 | `theorem` | `theorem-two-lines-one-common-point` | |
| Definition (unnumbered) | 3 | `definition` | `definition-plane` | run in after "7. The plane." |
| Theorem 4 | 3 | `theorem` | `theorem-line-in-plane` | proof in three numbered cases |
| Fig. 4 | 4 | `figure` | `figure-theorem-four-second-case` | |
| Fig. 5 | 4 | `figure` | `figure-theorem-four-third-case` | |

No equations.  Footnotes: page 2 "concurrent." (*), "(fig. 3)." (†); page 3
"consistent." (*), "(A 1, A 2)" of Theorem 1 (†).

## 4. Numbering

`<blocks level="0"/>`, `<figures level="0" distinct="yes"/>`.  PreTeXt numbers the
unnumbered definition, so Theorem 4 prints as Theorem 5; figures print 1 to 3 for 3 to 5
(the excerpt starts mid-chapter); articles 6 and 7 print 1 and 2.  PreTeXt wins.

## 5. Macros and notation

| notation | written as | note |
|---|---|---|
| S₂ (page 3, sans-serif S) | `\mathsf{S}_2` | |
| ≠ | `\neq` | printed with a slanted stroke |

## 6. Bibliography

None.

## 7. Figures and tables

Figs. 3, 4, 5: line drawings of points (small open circles) and lines, redrawn in
PreFigure.  Each drawn as its construction: Fig. 3 from A, B, C, D on BC, E on CA, with F
computed as AB ∩ DE (2.4 px from the drawn F at 600 dpi); Fig. 4 from P, A, B, l, C,
with B' = PB ∩ l and T = PC ∩ l (2.5 px); Fig. 5 from P, A, B, A' on PA, B' on PB, with
Q = AB ∩ A'B' (4.3 px).  Line ends as drawn.

## 8. Render risks

`\mathsf{S}_2`: verified in the PDF.

## 9. Unreadable

Nothing.

## 10. What looks wrong in the original, kept as printed

Nothing.

## 11. Judgments

- References outside the excerpt ("§ 2, p. 2", "Theorem 11", "(1), p. 3", "§ 4") stay
  as words: no target exists.
- "(A)" after Theorem 4 names the whole set of assumptions; kept as a word.
- The theorems' statements are italic in print and PreTeXt sets statements italic; the
  roman "(A 1, A 2)" after each comes out italic: typography.
- The three numbered cases of the proof are an `ol` with marker "1.".
