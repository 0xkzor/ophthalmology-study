# Verification report (honest version)

Made 2026-12-27 by program and by looking at the page pictures. This book is a PHONE SCAN, so the text was read from photos; it is not copied from real printed text. Numbers below are what was actually done.

## 1. What was done
| Item | Result |
|---|---|
| Pages in the PDF | 660 (each page = one photo + hidden text from the scanning app, "vFlat") |
| Pages used exactly once in the files | 660 of 660 |
| Printed pages not in the scan | 9 (20, 22, 56, 58, 436, 462, 488, 490, 622); they sit beside Section title pages and are very probably blank |
| Two independent readers | vFlat's hidden text (base) and the Windows OCR engine (second reader), compared word by word by position on all 660 pages |
| Words where the readers agreed (same letters) | about 376,000 |
| Places where they disagreed | about 6,500 (most: the second reader is the noisier one; it reads `°` as `0`, subscripts as digits, glues words) |
| Disagreements looked at in the page photo | 368 of the unclear ones (plus 92 numbers that only the second reader saw): **49 corrections** made (for example `≥` read as `>`, `Adnexa` read as `Aanexa`, `to`/`of`/`is` that were cut off, `H2O2`, `HCO3-`, `KMnO4`) |
| Disagreements NOT looked at | about 1,600 places where the base reading was kept because the second reading was clearly noise (known word vs garbage, look-alike marks, same words in another order) and about 386 on the index pages (PDF 630-659) |
| Numbered tables | 58 of 58 written by hand from the photo, cell by cell, each with its picture. One reading each (no second full pass) |
| Figures | 588 of 656 captions have a picture cut out by program (the part of the page between the last text line above and the caption). About 72 pictures were looked at on contact sheets: the cut is usually right; some have a sliver of neighbouring text or are a little too wide/narrow. 68 captions have no picture (no room found above the caption): use the page pictures. Words inside drawings are listed under the caption as "Labels in the figure". |
| Page pictures | all 660 in `pages/` |
| Chapter openings | all 28 found and checked on the photo |

| Page markers | every page has a `[p. N]` marker; every file part starts with the marker of the page it starts on |
| Book index (PDF 630-659, printed 627-656) | REBUILT on 2026-12-27 (columns found from the real gutters, sub-entry levels from the indent) and then EVERY page compared with its photo, number by number. About 45 mistakes found and fixed (lost or wrong f / t after a page number, a lost number, lost entry, scrambled line, scan stamps). Still possible: a page number that both readers and my eye took wrong in a blurry spot; words cut off at the curved page edge (left column) |
| Self-test | `tests/self_test.md`: 15 facts read from pictures were found in the files (a model answering questions was NOT tested) |

## 1b. Added on 2026-12-27 (second round)
- Rare-word check: every word that appears only once or twice in the book and that the second reader does not have was looked at (about 195 words). Real mistakes fixed: cut-off or glued words (detachmen, lase, burs, chambe, nasa!, ofcomputer, ofbinocular, Athorough, phacoanaphylac, Eeyes, orta, Illb, Deritance, Aanosomal, Taxic, Pyrimidineflucytosine), mirrored show-through text from the back of the page (chapter 8, 9, 10, 24, 26, 28 openings) and a scan stamp ("Join for me @mbbsbookstreasury", 5 places). Words printed oddly by the book were left as printed (notes/print-notes.md).
- NOT done in this round: the 50-random-page line-by-line round, the 20-question test with a model, a second reading of every table.


## 1c. The 50-page check (2026-12-27, second session)
- 50 pages picked by chance (printed pages 36, 50, 86, 89, 113, 115, 118, 134, 141, 146, 156, 191, 208, 221, 228, 234, 247, 252, 260, 264, 266, 276, 285, 296, 305, 335, 346, 360, 365, 377, 395, 414, 428, 440, 442, 447, 484, 492, 509, 518, 520, 534, 544, 552, 553, 559, 561, 575, 595, 616). Every page was opened as a picture next to its built text and compared. Notes per page: `notes/page-check-round1.txt`.
- Result of round 1 (honest count): about 12 of the 50 pages had at least one wrong, missing or scrambled WORD or NUMBER (examples: "<+2D" and "> +5D" printed as "≤ +2D" and "≥ +5D"; "1/2 disc diameter" read as "2"; "KPs" read as "KPS"; "30 H3" read as "30 H,"; the Arden ratio formula; the levator-function grades; a chalcosis answer that lost its end); about 25 pages had only layout slips (a caption or label sitting inside a sentence, two columns mixed, a list item moved); about 13 pages were clean. Roughly 40 wrong or missing words/numbers in about 45,000 words checked = under 0.1%.
- Every mistake kind found was then searched for in the WHOLE book and repaired by program, not only on the 50 pages: all 190 "<" and ">" signs were looked at in the photos (2 were really ≤ ≥); the two columns of every page are now split at that page's own gap (129 pages were re-read in the right order); 63 whole lines (list items, headings, questions) that the first reader had dropped were put back from the second reader after looking at them in the photos, plus 9 half-lost lines; 56 empty bullets, 38 lone full stops, scan stamps and mirrored show-through text were removed; the book's index was compared page by page.
- NOT done: a second round of 30 new random pages (the prompt asks to repeat until a round finds nothing: round 1 DID find mistakes, so the repeat is still owed); the 20-question test with a model; a second reading of every table; about 45 "Labels in the figure" lines still hold real paragraphs (words are present, but filed under the picture).

## 2. What this does NOT prove
- The text of ordinary paragraphs was NOT read by eye page by page. Only the places where the two readers disagreed were looked at. Mistakes that both readers share, or that the first reader made where the second reader had nothing to compare, can remain.
- Headings, bullets and paragraph breaks were found by program; bold and italic are not kept.
- Subscripts and superscripts are mostly plain digits (F2, 10-12).
- Pieces of a printed line that the scanning app stored out of order may be out of order in a few places (about 90 places were found by program; the ones that touch numbers were fixed by hand). Pages 304-306 and 321 are blurred in the photo.
- The CBME competency tables in the front matter are text in reading order only. Use `pages/pdf008.jpg` to `pages/pdf013.jpg`.
- The index was checked page by page against the photos on 2026-12-27 (see above), but it is still a scan: verify a page number in the picture if it matters.

## 3. Advice for the student
Use the newest Opus. Before using a dose, a number or a grade, open the page picture and read it there. The picture is the truth.
