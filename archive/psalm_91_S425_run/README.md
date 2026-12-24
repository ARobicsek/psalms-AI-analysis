# Ps 91 run, Session 425 (2026-12-23 to 12-24): the first full run with STEP 5e and the S423 echo edits

Command: `python scripts/run_enhanced_pipeline.py 91 --fact-check --delay 30` (all other defaults), 22:36 to 23:58, exit 0.
Log: `run.log` (untracked). Guide: `Documents/Psalm study guide/Psalm 91.docx` + `.pdf` (31 pp: guide 15, then the
methods page and the writer's-reasoning appendix). No code changed.

## Deep research
- The first Gemini report had no web search (every tag `[memory]`, section 8 empty). The author sent a second one, which
  held two drafts glued together. With the author's OK they were merged into one: the second draft is the base; the items
  only the first draft had (Goldingay, 11Q11 on vv. 9-10, Athanasius, Evagrius, Benson, Gordon, Watts, "root metaphor of
  refuge") were added word for word. A script checked that every line came from the paste.
- Kept here, untracked: `deep_research_v1_no_web_search.txt`, `deep_research_v2_as_pasted.txt`.
- Cleanup: one pass, 10/10 edits, $0.086 (Ps 90's doubled files hit the $0.20 cap). Merging first is the cheap fix.

## Cost: $7.99
Cleanup $0.09; macro $0.29; echoes $1.10; micro + bundle $1.86; SD $2.17; writer $1.10; citation filter $0.02; fact check
$0.81; revision $0.08; copy editor $0.38; diagrams $0.11. Bundle 294K chars (Ps 90: 393K).

## Watch items (NEXT_SESSION_PROMPT_session_425 section 2)
- **STEP 5e**: 8 diagrams usable, 2 sent back because a verse was not cited in the note, 10 in the guide. The cost row and
  the methods-page line are there. No diagram text in any draft. All 10 looked at: right.
- **Echoes**: non-Hebrew poetry in the notes (St Patrick's Breastplate, Dante). Four far associations survived Carbon and
  the edit (Faraday's cube, Hufford's "Old Hag", Wald's bombers, Winnicott).
- **`_find_originals` fired in a full run for the first time**: 1 entry without its original, 1 found.
- **Length**: essay 2,114 -> 2,068 words in the edit; verse notes 5,350 -> 5,520 (+3%).
- **Carbon**: notes 1,353 and 1,648 words (cap ~1,200); 0 thinking tokens reported again.
- **"quiet"**: 1 in each draft, 0 in the guide.
- **Fact check**: 185 claims, 12 contradicted (**6.5 per 100**; Ps 87 20.5, Ps 90 14.9-18.4), 11 unverifiable, 3 web
  searches. The writer fixed 11; the copy editor restored a line missing from the Primo Levi quotation.
- Copy editor 11/11 edits. Citation check: 3 flags, all false alarms.

## Errors that got through every check, found by reading the guide
Fixed by hand on 12-24 at the author's request ($0):
1. **The essay against the liturgy section**: the essay said the bedtime liturgies carry the psalm to its last verse; the
   liturgy section says Chabad and Edot HaMizrach stop at v. 9 (the catalogue agrees). Now "did not always stop there" and
   "in the Ashkenaz and Sefard rites".
2. **One note against another**: v. 4 called one word "the poem's one word that appears nowhere else"; v. 8 names a
   second. The fact check marked both claims supported, each by itself. Now "a word that appears nowhere else".
3. **Arithmetic between two dates**: Evagrius (about 390) "four centuries" before Ibn Ezra (12th century). Marked
   unverifiable, and the copy editor listed it and left it. Now "more than seven centuries".
4. Dante "living under that rule" (the Rule of St Benedict): unsupported, also marked unverifiable. Cut.

Two gaps, then: nothing checks the guide against itself, and an UNVERIFIABLE claim reaches print unless a person reads the
report.

## How the hand fix was done (reusable)
- Change the same sentence in `edited_intro.md` / `edited_verses.md` (the DOCX is built from these) AND `copy_edited.md`
  (STEP 5c rebuilds the other two from it). They have CRLF line ends: replace bytes, one exact match each.
- Update the text hash in `psalm_091_diagrams.json` (`verse_diagrams.save(figs, dir, psalm, hash)`), or a later STEP 5e
  pays to place the diagrams again.
- `python scripts/run_docx_only.py 91 --pdf`, then compare the old and new DOCX paragraph by paragraph: 745 paragraphs and
  11 tables before and after, only the five edits different.

## Cosmetic
A few of the writer's planning notes print as large blue headings in the appendix (p. 20). Not fixed.
