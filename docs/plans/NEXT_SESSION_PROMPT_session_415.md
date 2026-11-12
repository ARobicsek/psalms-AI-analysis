# Next session (415) — start here

Session 414 (record: `IMPLEMENTATION_LOG.md` Session 414; `archive/psalm_39_S414_si_run/README.md`) did not run Ps 87.
The author asked for a fresh re-run of **Ps 39** for a Chayei Sarah dvar Torah, reading the psalm as the dying David's
prayer through the elder Abraham of Gen 23–25, "using the SI version of the pipeline". `run_si_pipeline.py` turned out
to be far behind production, so the production runner gained `--special-instruction FILE` and ran Ps 39 on every
current stage ($7.81, exit 0) into `output/_si_ps39_S414/psalm_39/`. Guide: `Documents/Psalm study guide/Psalm 39 -
Abraham and David (SI 2026-11).docx` (+ PDF, 24 pp). `output/psalm_39/` and the March `Psalm 39.docx` are untouched.

## 1. Ask the author

- **Their read of the Ps 39 SI guide.** The essay (3,172 words after the edit turn, over target) argues the reading
  in three sections, says where Abraham does not fit (sin, plague, the gloating enemy), and brings in David and
  Shimei (2 Sam 16:10 ~ 39:10), 1 Chr 29:15, Shabbat 30a and the Halevi stanza.
- **Brahms, *Ein deutsches Requiem* III**: it SETS Ps 39:5–8, but it was already used in the Ps 49 guide, so the S412
  repeat rule had the copy editor cut it from Ps 39. Offer an exemption for works that set the psalm itself
  (`echoes_v3.guide_repeats`, or the repeat prompt); do not build unasked.
- **`run_si_pipeline.py`**: retire it, or make it a thin wrapper over `run_enhanced_pipeline.py --special-instruction`
  (keeping its auto-detect only there). It still runs the one-call V4 writer with no fact check.
- **The author's earlier Ps 39 SI** (the "angry man / McEnroe" reading, March 2026) is in
  `archive/psalm_39_S414_si_run/originals_before_rerun/`; the new file replaced it in `data/special_instructions/`.

## 2. Watch

- **A checker vowel error** reached the guide through the revision: Halevi's עֲצָמַי "corrected" to עַצְמִי on the
  evidence of an unpointed quotation (reverted by hand). If it recurs, the fact checker's judge prompt needs a line
  saying an unpointed witness cannot settle a vowel.
- The deep-research cleaner skipped one WRONG edit as ambiguous (the same wrong citation occurred twice in the raw
  report); applied by hand. Watch whether that happens again.

## 3. Carried whole: the 414 prompt

Everything in `docs/plans/NEXT_SESSION_PROMPT_session_414.md` still stands: Ps 87 is next (check
`data/deep_research/psalm_087_*`); the S413 fixes to confirm on a live run (Rashi pin WARNING gone, no glued `---`,
qamats qatan); Sound Patterns first appears on Ps 90; the author's read of Pss 83, 85, 86; the offered items (the
citation checker's pairing, the methods-page re-render of Pss 29, 81, 82, the `--skip-micro` deep-research gap); the
watch items (Gemini verse-call cache, the revision's block-quote guard, flex 429s, doublet psalms, the Argon price row
after 2026-11-30).
