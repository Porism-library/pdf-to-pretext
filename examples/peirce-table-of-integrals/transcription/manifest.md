# Manifest

B. O. Peirce, A Short Table of Integrals (Ginn, 1910), printed page 121 (page 125 of the
scan): the table of complete elliptic integrals, one page, 270 numbers.

## 1. Front matter

The article is titled with the part of the book, "Tables" (named in the running head).

## 2. Divisions

None.

## 3. Numbered items

| original | page | class | identifier | notes |
|---|---|---|---|---|
| (the table, unnumbered) | 1 | `table` | `table-complete-elliptic-integrals` | title as printed |

One unnumbered display (the definitions of K and E), printed under the table's title.

## 4. Numbering

PreTeXt numbers the table "Table 1"; the original does not number it.  PreTeXt wins.

## 7. Figures and tables

One `tabular`, 9 columns (three blocks of sin⁻¹k, K, E) and 31 rows, rules as printed
(double rule above, rule under the heading, rule below, vertical rules between columns).

## 9. Unreadable

Nothing.

## 10. What looks wrong in the original, kept as printed

Nothing: every value agrees with K and E computed to five places (scipy.special.ellipk,
ellipe), rounded to four.

## 11. Judgments

- The formulas set under the title are a paragraph before the table: a PreTeXt table
  holds a title and a tabular only.
- The heading of the degree columns, sin⁻¹k, is mathematics in a cell.
- Degrees are `<degree/>`.
- The tabular is 28 pt wider than the text block in the PDF; the original's page is
  wider than its text too.
