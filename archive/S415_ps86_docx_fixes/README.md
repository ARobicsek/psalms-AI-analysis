# Session 415 (2026-11-12): Ps 86 DOCX formatting fixes

The author, on the Ps 86 guide: "the dash in the hebrew adonai is causing weird line breaks in
quotations. and some quoted hebrew sentences don't have a period."

## Three causes

1. **The lifter split Hebrew at the divine-name hyphen** (`document_generator._split_long_hebrew_block`).
   The U+2011 that splits a converted name (אֲדֹ‑נָי, `divine_names_modifier.SPLIT`) was neither a
   letter nor a separator in `heb_word`, so a quotation was lifted up to אֲדֹ and the rest
   (‑נָי טוֹב…) was lifted again as a second block, the hyphen printed at its far end (`.-`).
   Fix: U+2011 is inside a word (before a Hebrew letter); the look-arounds exclude it.
   Sweep over all copy-edited guides: 21 lines change (Ps 86: 19, Pss 80 and 84: 1 each), every one
   containing U+2011.
2. **A translation ending in a nested quotation left the Hebrew without an end mark**
   (`hebrew_punctuation.end_hebrew_quotations`): `_END_MARK` allowed only `*`/`_` after the `.?!`, so
   `…'House of Jacob.'"` and `'Do not fear!'"` did not count as ending the sentence. Now `'`/`’` too.
   `_WORD` also takes U+2011 (and `norm` drops it, so the Bible match still works). Sweep: 43 lines in
   23 guides gain their mark, all checked as correct additions.
3. **The copy editor's quote stripper deleted real quote marks, unreported**
   (`CopyEditor._strip_quotes_around_source_text`). It reads `"…"` around a Latin-free span with Hebrew
   in it as a wrapper to strip, and took a CLOSING quote for an opening one:
   `וְאַתָּה, "But You": <Hebrew…>, "But You, O Lord…"` became `"But You: <Hebrew…>, But You, O Lord…"`.
   Fix: an opening quote starts a word (start, whitespace, `(`, `[`, a dash), the closing one does not
   run into a letter or digit, and the pair hugs its content. Tests in `tests/test_copy_editor_quote_strip.py`.

## The quote-strip damage is in other guides too (NOT repaired: the author, "no need to repair the others")

`quote_strip_damage_sites.txt`: **123 sites in 31 guides (Pss 27, 29, 54–86)** where the old stripper
deleted a closing + opening pair (`X, "a"; Y, "b"` → `X, "a; Y, b"`), each confirmed present in that
guide's `copy_edited.md`. Earlier guides (Pss 8, 22, 30…) show candidates the check could not confirm
(their copy editor ran in full-rewrite mode, so the input is not a reliable baseline).

Ps 86's four sites were restored with `repair_quotes.py 86 --write` (it edits `copy_edited.md`,
`edited_intro.md`, `edited_verses.md` only where the damaged string occurs exactly once). The same
script backfills any other psalm, followed by `python scripts/run_docx_only.py N --pdf` and a copy to
Documents.

## Ps 86

Repaired markdown, re-rendered (20 pp), copied to `Documents/Psalm study guide/Psalm 86.docx`.
Blocks still without an end mark are all quotations the English sentence runs on past (the Shema
before its parenthesised translation; `"…comforted us," and in Edot HaMizrach…`), left alone by the
S405 design.

Scripts here: `sweep_strip.py` (old vs new stripper over all guides), `repair_quotes.py`,
`sweep_docx_side.py` (old vs new lifter and end mark).
