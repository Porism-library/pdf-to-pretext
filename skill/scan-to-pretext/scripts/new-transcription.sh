#!/bin/bash
# Start a transcription: lay out the project, copy the original in, render its pages,
# extract its text, and begin the notes.
#
# Usage: new-transcription.sh <paper.pdf> <project-directory> <model-id> [--lang eng]
#   The directory must not exist yet, or be empty.  The model id is what the session
#   knows about itself; it goes in the notes' header.  A scan is given a text layer by
#   Tesseract (scripts/ocr.py); --lang names the language data it reads with.
#
# The layout is the PreTeXt-CLI's (source/, publication/, assets/, generated-assets/,
# output/, project.ptx), so that an author who uses the CLI can carry on from the result.
# The skill itself builds and validates with PreTeXt's own script only.  Its working
# papers are in transcription/.  See references/project-layout.md.
set -eu
. "$(dirname "$0")/pretext-location.sh"
paper=$1
project=$2
model=$3
lang=eng
if [ "${4:-}" = "--lang" ]; then
    lang=${5:?--lang needs a language, as Tesseract names it (eng, deu, eng+fra)}
fi
if [ ! -f "$paper" ]; then
    echo "no such file: $paper" >&2
    exit 2
fi
if [ -e "$project" ] && [ -n "$(ls -A "$project" 2>/dev/null)" ]; then
    echo "$project exists and is not empty; name a new directory" >&2
    exit 2
fi
mkdir -p "$project"
cp -R "$skill/assets/." "$project/"
mv "$project/gitignore" "$project/.gitignore"
mkdir -p "$project/assets" "$project/generated-assets"
work=$project/transcription
# A scan keeps its own file as scan.pdf, and original.pdf is the same scan with a text
# layer made here, which is what every later step reads.  A text layer that came with the
# scan (a library's or a digitizer's OCR) is replaced, so the words have one known source;
# it is kept beside them as library.txt, a second reading to compare with (references/scans.md).
kind=$("$PRETEXT_PYTHON" "$skill/scripts/ocr.py" check "$paper" | tail -1)
if [ "$kind" = digital ]; then
    cp "$paper" "$work/original.pdf"
else
    cp "$paper" "$work/scan.pdf"
    echo "This is a scan ($kind); reading it with Tesseract, language $lang ..."
    "$PRETEXT_PYTHON" "$skill/scripts/ocr.py" run "$work/scan.pdf" "$work/original.pdf" --lang "$lang"
    if [ "$kind" = scan-with-text ]; then
        "$skill/scripts/extract-text.sh" "$work/scan.pdf" "$work/library.txt"
    fi
fi
"$skill/scripts/render-pages.sh" "$work/original.pdf" "$work/pages" 150
"$skill/scripts/extract-text.sh" "$work/original.pdf" "$work/original.txt"
{
    echo "# Notes"
    echo
    "$skill/scripts/run-header.sh" "$model"
    echo
    echo "## Effort"
    echo
    echo "| pass | started | finished | notes |"
    echo "|---|---|---|---|"
    echo
    if [ "$kind" != digital ]; then
        echo "Scan: transcription/scan.pdf ($kind).  Text layer: Tesseract $(tesseract --version 2>/dev/null | head -1 | cut -d' ' -f2), language $lang;"
        echo "see transcription/original-ocr-report.md."
        if [ "$kind" = scan-with-text ]; then
            echo "The scan's own text layer, a second reading: transcription/library.txt."
        fi
        echo
    fi
    echo "## Pass 1"
    echo
} > "$work/notes.md"
echo
echo "project: $project"
"$PRETEXT_PYTHON" "$skill/scripts/pdftool.py" info "$work/original.pdf"
pages=$("$PRETEXT_PYTHON" "$skill/scripts/pdftool.py" pages "$work/original.pdf")
words=$(wc -w < "$work/original.txt")
if [ "$words" -lt $((pages * 50)) ]; then
    echo "WARNING: fewer than 50 words a page, even after any OCR.  Look at the page images:"
    echo "         a blank or unreadable scan, or the wrong language for Tesseract (--lang)."
fi
if [ "$kind" != digital ]; then
    echo "OCR report: $work/original-ocr-report.md (read references/scans.md before pass 1)"
    if [ "$kind" = scan-with-text ]; then
        echo "the scan's own text layer, for comparison: $work/library.txt"
    fi
fi
echo "page images: $work/pages/$(ls "$work/pages" | head -1) ... $(ls "$work/pages" | tail -1)"
