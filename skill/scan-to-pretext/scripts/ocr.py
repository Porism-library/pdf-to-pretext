#!/usr/bin/env python3
"""Give a scanned document a text layer of its own, with Tesseract, so that the rest of
the skill can read it as it reads a born-digital PDF.

Usage: ocr.py check <file.pdf>
           whether the PDF is a scan: for each kind of page (born digital; a scan whose
           text layer someone else made; a scan with no text), how many pages are of it,
           and a verdict on the last line: "digital", "scan-with-text", or "scan"
       ocr.py run <scan.pdf> <out.pdf> [--lang eng] [--dpi 300] [--jobs N]
           every page read by Tesseract.  out.pdf holds the scan's own page images,
           untouched, with an invisible text layer laid over them; any text layer the
           scan had before is taken off first, so the words come from one reading only.
           Beside it, <out>-ocr.tsv holds every word Tesseract read with its confidence
           (0 to 100) and its box in the pixels of the 150-dpi page images, and
           <out>-ocr-report.md summarizes each page and lists the words read with low
           confidence, for checking against the page image.

--lang takes Tesseract's language names, joined with "+" (eng+deu); the language data
must be installed (`tesseract --list-langs`).  --dpi is the resolution at which a page
is handed to Tesseract when its scan is not a single picture at a known resolution.

What OCR gives is the words, and only the words.  A formula comes out as nonsense, and a
symbol in the running text (a Greek letter, a prime, a subscript) is read as whatever
letter it resembles.  The mathematics of a scan is read from the page image, as it is
for every document this skill transcribes, and the words are checked there too wherever
the report marks them as doubtful.
"""
import csv
import io
import os
import statistics
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

import venv_python
venv_python.ensure("pymupdf|fitz")
try:
    import pymupdf
except ImportError:  # PyMuPDF before 1.24.3
    import fitz as pymupdf

LOW = 60          # a word read with less confidence than this goes on the report
PAGE_DPI = 150    # the resolution of the page images in transcription/pages


def page_kind(page):
    """born-digital, scan-with-text, or scan."""
    area = abs(page.rect)
    covered = 0.0
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"]) & page.rect
        covered = max(covered, abs(r) / area if area else 0)
    words = page.get_text("words")
    # a page with a picture and no text at all is a scan even when the picture leaves wide
    # margins: Google's PDFs set a small book's pages on letter paper, covering half of it
    if not words and covered >= 0.25:
        return "scan"
    if covered < 0.75:
        return "digital"
    # text over a full-page picture: either OCR (invisible, render mode 3) or a page
    # that merely has a background picture; the former is drawn with no visible glyphs
    trace = page.get_texttrace()
    invisible = sum(len(t["chars"]) for t in trace if t.get("type") == 3 or t.get("opacity", 1) == 0)
    visible = sum(len(t["chars"]) for t in trace) - invisible
    return "scan-with-text" if invisible >= visible else "digital"


def check(path):
    doc = pymupdf.open(path)
    kinds = [page_kind(page) for page in doc]
    for kind in ("digital", "scan-with-text", "scan"):
        if kinds.count(kind):
            pages = [str(i + 1) for i, k in enumerate(kinds) if k == kind]
            shown = ", ".join(pages[:12]) + (", ..." if len(pages) > 12 else "")
            print("{:<15} {:>4} pages ({})".format(kind + ":", len(pages), shown))
    verdict = max(("digital", "scan-with-text", "scan"), key=kinds.count) if kinds else "digital"
    print(verdict)
    return verdict


def page_image(doc, number, dpi):
    """The page as a PNG for Tesseract, and the resolution it is at.  A page that is a
    single picture is handed over at the picture's own resolution, capped at 600 dpi."""
    page = doc[number]
    infos = page.get_image_info(xrefs=True)
    if len(infos) == 1 and infos[0]["xref"]:
        bbox = pymupdf.Rect(infos[0]["bbox"])
        native = infos[0]["width"] / (bbox.width / 72) if bbox.width else 0
        if native >= 200:
            dpi = min(round(native), 600)
    pixmap = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
    return pixmap.tobytes("png"), dpi


def read_page(doc_path, number, lang, dpi, work):
    doc = pymupdf.open(doc_path)
    png, dpi = page_image(doc, number, dpi)
    image = os.path.join(work, "page-{:04d}.png".format(number))
    with open(image, "wb") as f:
        f.write(png)
    base = os.path.join(work, "page-{:04d}".format(number))
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    subprocess.run(["tesseract", image, base, "-l", lang, "--dpi", str(dpi),
                    "-c", "textonly_pdf=1", "pdf", "tsv"],
                   check=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    return number, base + ".pdf", base + ".tsv", dpi


def tsv_words(path, number, dpi):
    """Every word of Tesseract's report, its box converted to the 150-dpi page image."""
    scale = PAGE_DPI / dpi
    words = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            if row["level"] != "5" or not (row.get("text") or "").strip():
                continue
            words.append({
                "page": number + 1,
                "block": int(row["block_num"]), "line": int(row["line_num"]),
                "conf": round(float(row["conf"])),
                "left": round(int(row["left"]) * scale), "top": round(int(row["top"]) * scale),
                "width": round(int(row["width"]) * scale), "height": round(int(row["height"]) * scale),
                "text": row["text"],
            })
    return words


def run(source, out, lang="eng", dpi=300, jobs=None):
    for program in ("tesseract",):
        if subprocess.run(["which", program], stdout=subprocess.DEVNULL).returncode:
            sys.exit("Tesseract is not installed.  scripts/check-setup.sh gives the command that installs it.")
    doc = pymupdf.open(source)
    jobs = jobs or max(1, (os.cpu_count() or 2))
    stem = os.path.splitext(out)[0]
    with tempfile.TemporaryDirectory() as work:
        with ThreadPoolExecutor(jobs) as pool:
            results = list(pool.map(lambda n: read_page(source, n, lang, dpi, work), range(doc.page_count)))
        result = pymupdf.open(source)
        words = []
        for number, layer_pdf, tsv, used in results:
            page = result[number]
            # take off a text layer made before, leaving pictures and drawings alone
            if page.get_text("words"):
                page.add_redact_annot(page.rect)
                page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                                      graphics=getattr(pymupdf, "PDF_REDACT_LINE_ART_NONE", 0))
            layer = pymupdf.open(layer_pdf)
            page.show_pdf_page(page.rect, layer, 0, overlay=True)
            words += tsv_words(tsv, number, used)
        result.save(out, garbage=3, deflate=True)
    with open(stem + "-ocr.tsv", "w", encoding="utf-8", newline="") as f:
        fields = ["page", "block", "line", "conf", "left", "top", "width", "height", "text"]
        writer = csv.DictWriter(f, fields, delimiter="\t", quoting=csv.QUOTE_NONE, escapechar="\\")
        writer.writeheader()
        writer.writerows(words)
    report(words, doc.page_count, lang, stem + "-ocr-report.md")
    print("text layer by Tesseract ({}): {}".format(lang, out))
    print("words: {}, of which {} below confidence {}".format(len(words), sum(w["conf"] < LOW for w in words), LOW))
    print("report: {}-ocr-report.md".format(stem))


def report(words, pages, lang, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("# OCR report\n\n")
        f.write("Tesseract {}, language {}.  Boxes are in the pixels of the 150-dpi page images\n".format(
            tesseract_version(), lang))
        f.write("(`transcription/pages`), the units `pdftool.py zoom` takes.\n\n")
        f.write("A low-confidence word is very often mathematics that OCR has read as letters; that is\n")
        f.write("expected and harmless, since mathematics is read from the page image.  The rest are\n")
        f.write("words to read again on the image before the prose is trusted.\n\n")
        f.write("| page | words | mean confidence | below {} |\n|---|---|---|---|\n".format(LOW))
        for number in range(1, pages + 1):
            on = [w["conf"] for w in words if w["page"] == number]
            if on:
                f.write("| {} | {} | {:.0f} | {} |\n".format(number, len(on), statistics.mean(on), sum(c < LOW for c in on)))
            else:
                f.write("| {} | 0 | | |\n".format(number))
        f.write("\n## Words below confidence {}\n\n".format(LOW))
        f.write("| page | confidence | word | left | top | width | height |\n|---|---|---|---|---|---|---|\n")
        for w in words:
            if w["conf"] < LOW:
                f.write("| {page} | {conf} | `{t}` | {left} | {top} | {width} | {height} |\n".format(
                    t=w["text"].replace("|", "\\|").replace("`", "'"), **w))


def tesseract_version():
    try:
        out = subprocess.run(["tesseract", "--version"], capture_output=True, text=True).stdout
        return out.split()[1]
    except Exception:
        return "(version unknown)"


def main(arguments):
    if len(arguments) < 2:
        sys.exit(__doc__)
    if arguments[0] == "check":
        check(arguments[1])
    elif arguments[0] == "run" and len(arguments) >= 3:
        options = {"--lang": "eng", "--dpi": "300", "--jobs": "0"}
        rest = arguments[3:]
        for i in range(0, len(rest), 2):
            if rest[i] not in options or i + 1 >= len(rest):
                sys.exit(__doc__)
            options[rest[i]] = rest[i + 1]
        run(arguments[1], arguments[2], options["--lang"], int(options["--dpi"]), int(options["--jobs"]) or None)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
