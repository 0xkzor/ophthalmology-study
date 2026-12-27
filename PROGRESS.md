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

## 2026-12-27 morning state (Sonnet 5.5) — DONE and pushed
- Repo: https://github.com/axiovfirm-star/ophthalmology-study (PRIVATE). 166 book files, 58 tables by eye (+pictures), 579 figure pictures (auto-cut), 660 page pictures, index.md, abbreviations.md, manifest.json, CLAUDE.md, CLAUDE_INSTRUCTIONS.md, verification_report.md, tests/self_test.md.
- Checked by eye: ~370 doubtful places + 92 numbers + 58 tables + ~10 random pages (90, 250, 332, 456, 520, 596, 212, 633...). Not read page by page: ordinary paragraphs.
- Known gaps: orphan line pieces out of order (~90 places, only numbers fixed by hand), CBME competency tables (PDF 8-13) are raw text, index page numbers not corrected, subscripts are plain digits, bold/italic lost.
- To rebuild: python tools/make_fixes.py; python tools/build_book.py; python tools/make_docs.py; then git add/commit/push (images in chunks).

## 2026-12-27 second round (owner: "finish all checks")
- Index (printed 627-656) rebuilt by tools/idxbuild.py (real column gutters, indent levels, f/t markers from the second reader) and every page compared by eye with its photo: ~45 fixes in tools/post_fixes.json (run by tools/rebuild.sh after build_book).
- Rare-word check done (about 195 words); mirrored back-of-page text and the "@mbbsbookstreasury" stamp removed; word fixes in tools/post_fixes.json.
- Rebuild everything: bash tools/rebuild.sh   (make_fixes, build_book, post_fixes, make_docs).
- STILL OPEN: the 50-random-page eye round; page 90 right column (lines mixed with the left); ~90 out-of-order pieces; tables read once; no model test.

## 2026-12-27 third part: the 50-page check
- Done: 50 random pages compared with the photos (notes/page-check-round1.txt). Mistake kinds found were fixed in the whole book. Rebuild: bash tools/rebuild.sh.
- New tools: tools/pg.py (one page: text + two crops), idxbuild.py (index), wordcheck.py / linecheck.py (words and lines missing per page), lsheet.py / dsheet.py / llsheet.py / wsheet.py (crop sheets), post_fixes.py + post_fixes.json (hand fixes applied after build), lost_add.json (lines recovered from the second reader).
- STILL OPEN: round 2 (30 new pages), 20-question test, second table pass, ~45 'Labels in the figure' lines with real paragraphs.
