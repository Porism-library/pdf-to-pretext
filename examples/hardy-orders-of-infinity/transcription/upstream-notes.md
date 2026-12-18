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

## Numbered divisions with no titles

- kind: skill
- where: pages 1 to 4
- what the skill says now: references/article-elements.md: divisions "each with @xml:id and title"
- what happened: older books number their articles (1, 2, 3, ...) with no titles, and cite them as "§ 2".
- what was done: `<section xml:id="section-rate-of-increase"><title/>...`, which validates and prints the number alone.
- proposed change: in references/scans.md (books), say that an untitled numbered article is a division with an empty title.

## Mathematics in the OCR text layer

- kind: skill
- where: every page with mathematics
- what the skill says now: SKILL.md, pass 2: "Prose from the text layer"; compare.py's absent runs and symbol counts
- what happened: OCR reads a formula as letters and currency signs.  compare.py then reports those as absent words and lost symbols.
- what was done: accounted for in the notes as OCR noise.
- proposed change: references/scans.md: on a scan, compare.py's similarity is a floor, and its symbol report lists OCR guesses.
