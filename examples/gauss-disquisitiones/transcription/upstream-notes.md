# Notes for upstream

Where the skill was silent or wrong while this document was transcribed.  Add an entry
each time something had to be worked out that the skill should have said; not every
decision belongs here.  Write nothing that quotes the document: describe the construct,
or show it with a few lines of your own.

Each entry is one of three kinds, and they go to different places:

- `skill`: the skill lacks it, or says it wrongly.  An issue or pull request for the skill.
- `pretext`: PreTeXt itself misbehaves.  An issue for PreTeXtBook/pretext, with a minimal
  source that shows it.
- `document`: a peculiarity of this one document.  Recorded so that it is not mistaken for
  either of the others; it goes nowhere, and no issue is drafted from it.

The test for `skill` is whether the same thing would trip the transcription of a
different paper by different authors.  One publisher's styling, or one author's habit, is
`document`: a rule made from it would mislead on the next ten papers.  When in doubt,
`document`.

<!-- Copy this block for each entry.

## A short title

- kind: skill | pretext | document
- where: page N
- what the skill says now: the file and the sentence, or "nothing"
- what happened:
- what was done: the PreTeXt settled on, as a minimal example of your own writing
- proposed change: the sentence to add or correct, and the file it belongs in

-->

## No Latin localization

- kind: pretext
- where: page 2
- what the skill says now: nothing
- what happened: with `xml:lang="la"` the source validates, but the PDF prints "Theorem" and LaTeX loads no Latin hyphenation.
- what was done: kept `la`, recorded.
- proposed change: a Latin localization for PreTeXt (an issue upstream).

## The library's OCR was better

- kind: skill
- where: the whole excerpt
- what the skill says now: scans.md, the library's text layer "is taken off first"
- what happened: on 1801 type, Tesseract missed 19% of words and the library's ABBYY layer 13%.
- what was done: new-transcription.sh now keeps the library's layer as library.txt, a second reading (done).
