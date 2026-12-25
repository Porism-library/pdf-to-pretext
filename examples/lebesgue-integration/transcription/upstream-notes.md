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

## A footnote of two paragraphs

- kind: pretext
- where: page 4
- what the skill says now: nothing
- what happened: `fn` allows no `p`, so a footnote of two paragraphs cannot be kept as two.
- what was done: `<fn>First paragraph. Second paragraph.</fn>`, recorded in the manifest.
- proposed change: ask PreTeXt whether a structured `fn` is planned; scans.md records the workaround (done).

## A superscript in text

- kind: pretext
- where: page 2
- what the skill says now: nothing
- what happened: French ordinals ("2<sup>e</sup>") have no PreTeXt markup outside mathematics.
- what was done: "2e".
- proposed change: scans.md records it (done).

## PreFigure not installed by setup.sh

- kind: skill
- where: Fig. 1
- what the skill says now: scans.md says to generate diagrams with `pretext -c prefigure`
- what happened: the skill's venv had no `prefig`, so nothing was generated and no error was shown.
- what was done: installed prefig into the venv; setup.sh now installs it and check-setup.sh reports it (done).
