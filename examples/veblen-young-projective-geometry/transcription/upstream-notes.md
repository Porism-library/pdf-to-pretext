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

## A reader's pencil marks

- kind: skill
- where: pages 2 to 4
- what the skill says now: nothing
- what happened: circles and underlining in pencil destroyed the OCR of the labels and headings they touched.
- what was done: read those places on the image; the marks are not transcribed and the head comment says they are there.
- proposed change: scans.md, "Marks that are not the book's" (done).

## Positions read off a scaled image

- kind: skill
- where: page 3
- what the skill says now: SKILL.md, the zoom box is "in the pixels of the 150-dpi page image, where you read it off"
- what happened: the page image as shown to the model had been scaled, so boxes read off it zoomed on the wrong lines.
- what was done: boxes taken from the OCR report's word boxes instead.
- proposed change: scans.md warns of it (done); SKILL.md could say the same for born-digital papers.
