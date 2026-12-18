# Worked example: a scanned book in German, with three figures

David Hilbert, *Grundlagen der Geometrie*, Leipzig: Teubner, 1899, Kapitel I, § 3, "Die
Axiomgruppe II: Axiome der Anordnung" (printed pages 6 and 7).  Scan: Wellesley College
Library, Internet Archive item `grundlagendergeo00hilb`.  Public domain in the United
States.

OCR in German (`new-transcription.sh ... --lang deu`).  The axioms are a description list
cited by their labels; Figs. 1 to 3 are PreFigure diagrams redrawn from the scan
(`generated-assets/` holds them, so the example builds without PreFigure).  The notes
count the OCR's errors; the manifest records the judgments, and `upstream-notes.md` a
defect in PreTeXt's German quotation marks.
