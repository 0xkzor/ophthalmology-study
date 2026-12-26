# PROGRESS.md (resume point: read PROMPT.md first, then this)

Owner asleep from 2026-12-27 ~00:30; job = whole book, no stops, private GitHub push at the end.

## Facts found
- PDF = 660 phone-scan pages (one JPEG each + vFlat hidden text). Printed page map: tools/pagemap.py. Chapter openings: tools/chapters.json (28 chapters, Annexure PDF 626-629, Index 630-659, back cover 660).
- vFlat = base reading (reading order right, columns right). Windows OCR = second reader (noisier; glues words; reads some figure parts vFlat misses).
- Method: tools/pagetext.py (geometry compare) -> tools/resolve.py (auto-decide, eye queue) -> look at crops of every unsure place -> tools/build_page.py + assemble.py (chapters).

## Done
- Step 1: raw/jpg, raw/vflat (660 each). raw/winocr in progress (tools/win_ocr.ps1, resumable).

## Decisions
- vFlat's text is kept unless the picture or a known word says otherwise.
- Bold/italic are NOT in the scan; headings are guessed by program (all capitals, small standalone lines) and marked as such in README.
- Tables are transcribed by eye from the picture (pages are photo-curved, no usable grid).

## 2026-12-27 night log (Sonnet 5.5, owner asleep, no stops)
- DONE + PUSHED (private, axiovfirm-star/ophthalmology-study): 165 book files, 58 tables (by eye), indexes, CLAUDE files, 660 page pictures (pages/), manifest, verification_report.md (honest).
- Method as built: tools/pagetext.py (geometry compare) -> resolve.py -> triage.py -> eye sheets (tools/sheet.py, tools/decide.py -> eye_decisions.json -> make_fixes.py) -> build_page.py/assemble.py -> build_book.py -> make_docs.py. Rebuild everything: python tools/make_fixes.py; python tools/build_book.py; python tools/make_docs.py.
- Known open: figure crops not made; front-matter competency tables are raw text; index pages (630-659) not corrected; ~90 out-of-order line pieces (fixed by hand only where numbers: p458, p570).
- NEXT: random-page check (step 9) vs pictures; figure crops; unclear.md; 20-question test; push again.
