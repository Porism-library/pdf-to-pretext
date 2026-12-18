# OCR report

Tesseract 5.3.4, language deu.  Boxes are in the pixels of the 150-dpi page images
(`transcription/pages`), the units `pdftool.py zoom` takes.

A low-confidence word is very often mathematics that OCR has read as letters; that is
expected and harmless, since mathematics is read from the page image.  The rest are
words to read again on the image before the prose is trusted.

| page | words | mean confidence | below 60 |
|---|---|---|---|
| 1 | 332 | 91 | 13 |
| 2 | 287 | 89 | 19 |

## Words below confidence 60

| page | confidence | word | left | top | width | height |
|---|---|---|---|---|---|---|
| 1 | 10 | `!).` | 650 | 376 | 16 | 21 |
| 1 | 0 | `Il.` | 585 | 574 | 41 | 16 |
| 1 | 0 | `Wem` | 649 | 575 | 52 | 16 |
| 1 | 45 | `A,B,C` | 708 | 576 | 74 | 20 |
| 1 | 30 | `©` | 768 | 628 | 14 | 16 |
| 1 | 0 | `cc` | 383 | 756 | 14 | 17 |
| 1 | 49 | `und` | 576 | 784 | 34 | 15 |
| 1 | 30 | `Ü` | 177 | 833 | 13 | 16 |
| 1 | 18 | `I13.` | 170 | 858 | 40 | 16 |
| 1 | 8 | `IL4.` | 170 | 910 | 40 | 17 |
| 1 | 0 | `A` | 128 | 963 | 16 | 15 |
| 1 | 0 | `und` | 151 | 963 | 34 | 16 |
| 1 | 54 | `D` | 192 | 963 | 17 | 16 |
| 2 | 54 | `8` | 507 | 53 | 6 | 17 |
| 2 | 53 | `«4` | 482 | 98 | 9 | 10 |
| 2 | 58 | `II5.` | 106 | 174 | 40 | 16 |
| 2 | 45 | `D,C` | 296 | 173 | 44 | 20 |
| 2 | 50 | `€` | 124 | 252 | 13 | 16 |
| 2 | 46 | `/` | 586 | 344 | 36 | 70 |
| 2 | 42 | `Strecke` | 61 | 356 | 62 | 17 |
| 2 | 28 | `II` | 232 | 408 | 18 | 16 |
| 2 | 28 | `1—4` | 260 | 408 | 42 | 16 |
| 2 | 35 | `IL` | 140 | 487 | 18 | 16 |
| 2 | 25 | `15` | 388 | 488 | 36 | 16 |
| 2 | 3 | `SA` | 372 | 613 | 35 | 20 |
| 2 | 57 | `irgend` | 257 | 820 | 60 | 22 |
| 2 | 7 | `.CDE` | 292 | 916 | 100 | 28 |
| 2 | 19 | `C` | 457 | 1008 | 13 | 16 |
| 2 | 56 | `E,...,K` | 158 | 1060 | 90 | 20 |
| 2 | 50 | `K,...,` | 610 | 1086 | 69 | 20 |
| 2 | 54 | `D,C,` | 58 | 1112 | 48 | 21 |
| 2 | 54 | `B,` | 117 | 1112 | 21 | 20 |
