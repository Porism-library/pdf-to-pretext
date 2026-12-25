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

## German quotation marks close the wrong way

- kind: pretext
- where: page 6, the word zwischen in quotation marks
- what the skill says now: nothing
- what happened: with `xml:lang="de-DE"`, `<q>zwischen</q>` builds to „zwischen” in the PDF: U+201E then U+201D.  German closes with U+201C, “.
- what was done: left as PreTeXt sets it.
- proposed change: an issue for PreTeXtBook/pretext, with `<p xml:lang="de-DE"><q>Wort</q></p>`.

## Footnote on a heading

- kind: skill
- where: page 6, the heading of § 3
- what the skill says now: nothing
- what happened: `fn` is not allowed in `title`.
- what was done: the footnote hangs on the first words of the section, with a comment.
- proposed change: references/scans.md (done on the branch).
