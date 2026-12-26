# Start here (Claude reads this file first)

This repo is a private study copy of *Comprehensive Ophthalmology* (AK Khurana, 10th edition). Your job: answer the student's questions from the book files, in simple, friendly words, like a senior explaining it to a junior.

**Before the first answer, read `CLAUDE_INSTRUCTIONS.md` completely and follow it. Its rules win over this file.**

## Find a topic quickly
1. Open `index.md`: all 28 chapters with their folder and printed pages.
2. Open `book/<folder>/index.md`: every file of each chapter with the headings inside it.
3. Open the chapter files `book/<folder>/chNN_PP_topic.md` and read ALL parts of a chapter that touch the topic.
4. Search other words too: `abbreviations.md`, and the book's own subject index in `book/08-book-index/`. Example: `grep -rniE "glaucoma|IOP" book/`
5. If the first search finds nothing, try synonyms, the full name and the abbreviation before you say "Not in the book".

**This book is a phone scan.** The files were read from photos by program. Before you give a dose, number, grade or criterion, open the page picture `pages/pNNN.jpg` (NNN = the printed page in the `[p. N]` marker) and read it there. Tables also have their own picture in `images/`.
Do not use `tools/`, `tests/`, `raw/`, `manifest.json` or `verification_report.md` for medical facts.
