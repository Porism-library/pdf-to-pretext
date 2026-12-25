# scan-to-pretext

A skill for [Claude Code](https://claude.com/claude-code) and
[Codex](https://developers.openai.com/codex) that transcribes scanned mathematics, old
books and journal articles whose pages are pictures, into
[PreTeXt](https://pretextbook.org): every word and every formula as printed, in PreTeXt's
own structure, validated, built to HTML and PDF, and compared with the original.  From
that source PreTeXt makes accessible HTML, EPUB, braille, and print.  The words are read
with Tesseract and checked against the page; the mathematics is read from the page images.

It is the skill that [Porism](https://porism-library.github.io/porism-catalog/), a library
of public-domain mathematics in PreTeXt, transcribes its books with.

**Have a modern PDF, or the LaTeX source?**  Use
[pdf-to-pretext](https://github.com/PreTeXtBook/pdf-to-pretext), by Rob Beezer.  This skill
grew out of that one and keeps its method, most of its text, and its history; the two are
now maintained separately, that one for typeset articles and this one for scans.

## What you need

- Claude Code (you can type `claude` at a terminal), or Codex (the `codex` command or the
  Codex app).
- A TeX distribution with `xelatex`.  If it is missing, the skill gives you the one
  command that installs it.
- [Tesseract](https://github.com/tesseract-ocr/tesseract), which reads the words of a page
  picture, with the data for your document's language.  The skill gives you the command for
  it too.

That is all.  The first time it is used, the skill gets PreTeXt itself and builds a
Python environment for it, in `~/.local/share/scan-to-pretext`, and it keeps both up to
date.  It runs PreTeXt's own script, `pretext/pretext`, and it reads PDFs with PyMuPDF,
which is among PreTeXt's own requirements.

## Installing

Claude Code looks for skills in `~/.claude/skills/`.  The skill is the directory
`skill/scan-to-pretext` of this repository.  Put it there as a copy or as a link.

**A copy** is the simplest.  Clone the repository anywhere (or download it as a zip
file), and copy the one directory:

```
git clone https://github.com/porism-library/scan-to-pretext.git
mkdir -p ~/.claude/skills
cp -r scan-to-pretext/skill/scan-to-pretext ~/.claude/skills/
```

To update a copy, get the repository again and copy the directory again.

**A link** keeps the skill in step with a clone, and is the one to choose if you might
send a correction back, since a change you make is then in a working tree:

```
git clone https://github.com/porism-library/scan-to-pretext.git ~/src/scan-to-pretext
mkdir -p ~/.claude/skills
ln -s ~/src/scan-to-pretext/skill/scan-to-pretext ~/.claude/skills/scan-to-pretext
```

To update a link, `git pull` in the clone.

Either way the skill is then available in every directory.  To have it in one project
only, put the copy or the link in `.claude/skills/` inside that project's directory
instead.

**In Codex**, skills are found in `~/.agents/skills/` for every project, and in
`.agents/skills/` inside one project's directory.  Copy or link the same directory there:

```
mkdir -p ~/.agents/skills
ln -s ~/src/scan-to-pretext/skill/scan-to-pretext ~/.agents/skills/scan-to-pretext
```

Codex runs commands in a sandbox that may write only in the project and has no network,
so run `scripts/setup.sh` once yourself, in a terminal, before the first transcription:
it is the step that downloads PreTeXt.  After that the skill works offline, except for
the HTML build, which fetches Runestone's files.  Ask Codex to keep going to the end of
each pass; it otherwise tends to stop early in a long task, and use a strong model: a light
one misreads relation symbols that look alike.

There is nothing more to install by hand.  If you would like to see it get ready before
you give it a scan, run `~/.claude/skills/scan-to-pretext/scripts/setup.sh`: it gets
PreTeXt, builds the Python environment, checks for TeX, and builds a small trial
article.  When it says "Ready", it is.

If you already keep a clone of PreTeXt and want the skill to use it, name it and its
Python in a file `config.local` in the skill's directory (`PRETEXT_HOME=...` and
`PRETEXT_PYTHON=...`, one to a line).  The skill then leaves both alone.

## A first transcription

In the directory where you want the result, start Claude Code (or Codex) and say:

```
Use the scan-to-pretext skill to transcribe the scan at <path> into a new directory <name>.
Tell me what its copyright status is before you begin.  Do pass 1 and show me the
manifest before going on.
```

Read the manifest it writes (`<name>/transcription/manifest.md`).  It lists every
division, numbered item, equation, figure, and bibliography entry of the document, with the
decisions the page did not settle.  Correct anything there, then say "on to pass 2".  The
transcription ends with the source validated, HTML and PDF built, and the built PDF
compared with the original.

## What you get

```
<name>/
    source/           the PreTeXt: main.ptx and one file per section
    publication/      the publication file (numbering)
    assets/           the figures, cropped from the pages
    output/web        the HTML build
    output/print      the PDF build
    transcription/    the manifest, the notes, the original, its page images
    project.ptx       so that an author who uses the PreTeXt-CLI can carry on from here
```

The layout is the PreTeXt-CLI's.  `examples/` has ten excerpts from scans, each with its
manifest and its notes (`examples/hardy-orders-of-infinity` is a good one to start with),
and `examples/sylow-subgraphs`, a complete transcription of a typeset ten-page article.

## Rights

A transcription is a derivative work of the original.  Whether you may distribute it
depends on whether the original is in the public domain where you are, on its license, or
on permission, not on this skill.  The skill finds what it can and tells you before it
starts, and the project's `.gitignore` keeps the original and its page images out of
version control.  The license of this repository covers the skill, not what you transcribe
with it.

## What it has been tried on

Ten scans of works published from 1801 to 1915, in English, French, German, and Latin,
excerpted in `examples/`: monographs, textbooks, a journal article, and a table of
integrals.  Tesseract got about 1 word in 100 of the English and French prose wrong and 3
in 100 of the German, before correction, and 1 in 5 of the Latin of 1801; it reads no
mathematics, which always comes from the page images.  `references/scans.md` in the skill
has the details.  Porism has since used it for whole books, among them
[Hardy's Orders of Infinity](https://porism-library.github.io/hardy-orders-infinity-1910/).

Before that, as pdf-to-pretext, it was tried on four typeset papers of 10 to 28 pages
(`notes/2026-10-03-pdf-only-versus-latex.md`).

Symbols that look alike (a relation sign and its near twin, an italic a and an alpha) are
where a scan is most often misread.  Have a second reader, a person or another model,
check the mathematics against the page.

## When the skill is wrong

It will be, on some construct nobody has met yet.  While it works, the skill writes
`transcription/upstream-notes.md`: what it had to work out for itself, sorted into gaps
in the skill, defects in PreTeXt, and peculiarities of your one document.  At the end it
offers to draft an issue from the first two kinds.  Please send it: that file is how one
person's transcription improves the next person's.  `CONTRIBUTING.md` says what makes a
report or a change easy to accept.

## This repository

| | |
|---|---|
| `skill/scan-to-pretext/` | the skill: `SKILL.md`, its reference files, scripts, and templates |
| `examples/` | worked examples |
| `corpus/round-trip/` | small articles written as test cases; `tests/run.sh` checks them |
| `tests/` | the checks that need no model, and the comparison of a transcription with its key |
| `corpus/MANIFEST.md`, `evaluation/`, `notes/` | the documents the skill was developed on, their scores, and reports |
| `CLAUDE.md`, `TRANSITION.md` | the maintainers' working rules and state of work; not needed to use the skill |

## License

GNU General Public License, version 2 or version 3, the license of PreTeXt itself.  See
`COPYING` and the directory `legal`.
