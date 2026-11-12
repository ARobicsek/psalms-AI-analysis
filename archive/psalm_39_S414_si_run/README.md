# Ps 39 re-run with a special instruction (Session 414, 2026-11-04/05)

**The ask.** The author is preparing a dvar Torah for Chayei Sarah (haftarah 1 Kgs 1:1–31) that reads Ps 39 as the
prayer of the dying David through the elder Abraham of Gen 23–25. Re-run Ps 39 without overwriting the original,
everything fresh, through "the SI version of the pipeline"; save the attached deep research and its check under the
right names; write a special-instructions file from the author's notes, fleshed out.

## Why not `run_si_pipeline.py`

Read in full before running: it had not kept up. Its writer is the one-call V4 prompt on Opus (no forest writer, no
Argon, no essay edit turn), its echoes are the S374 legacy pipeline, and it has no fact check, writer revision or
editors' report. Its SI section is spliced in above `## YOUR INPUTS`, which the forest writer never sends. So the
production runner got the SI instead: `run_enhanced_pipeline.py --special-instruction FILE` (explicit only, never
auto-detected), which puts the instruction last in the forest writer's INPUTS block (writer-only tail, after the
cross-verse observations; the dossier head synthesis discovery caches is unchanged), so both writer calls read it.
`forest_writer.with_special_instruction`; `MasterEditor(special_instruction=...)` (refused with `writer_mode="v4"`).
Tests +3 (588 pass). `run_si_pipeline.py` is unchanged.

## Files

- `originals_before_rerun/`: everything the run overwrote (data/ is gitignored): the March 2026 deep research,
  literary echoes, the author's earlier SI (the "angry man" reading), and the two `output/debug` writer files.
- New: `data/deep_research/psalm_039_deep_research.txt` (the author's `psalm-39-research.md`) and `_check.txt`
  (`ps 39 check.txt`), byte as given; `data/special_instructions/special_instructions_Psalm_039.txt` (new, 12,389 chars;
  every Hebrew quotation and count checked against tanakh.db / Sefaria before writing).
- Output: `output/_si_ps39_S414/psalm_39/` (with `PSALMS_OUTPUT_ROOT=output/_si_ps39_S414`); log `output/_si_ps39_S414/run.log`
  (copy here). `output/psalm_39/` untouched (0 files changed). Guide: `Documents/Psalm study guide/Psalm 39 - Abraham
  and David (SI 2026-11).docx` (+ PDF, 24 pp); the March `Psalm 39.docx` untouched.

Command:
```
PSALMS_OUTPUT_ROOT=output/_si_ps39_S414 python scripts/run_enhanced_pipeline.py 39 \
    --output-dir output/_si_ps39_S414/psalm_39 \
    --special-instruction data/special_instructions/special_instructions_Psalm_039.txt
```

## Run ($7.81, exit 0)

| stage | $ |
|---|---|
| deep research cleanup (Sonnet, one pass) | 0.074 |
| macro | 0.345 |
| echoes v3 (35 entries; 1 dropped as used; one flex 429 absorbed) | 1.013 |
| micro + bundle (304K; reception 20 of 135, incl. Shabbat 30a) | 1.328 |
| synthesis discovery | 1.668 |
| Argon writer (essay 278 s; edit; verse call) | 1.006 |
| citation check (13 → 1 kept: Ps 141:3, fixed by the copy editor) | 0.126 |
| echo repeat check | 0.004 |
| fact check (270 claims: 224 / 34 contradicted / 12; 12.6/100) | 1.220 |
| writer revision (34/34 handled, 26 paragraphs) | 0.580 |
| copy editor (13 changes) | 0.447 |

- **Cleanup**: 12 of 13 edits; all five WRONG items fixed. The miss (Top Findings 10 still citing *Keter Malkhut* 2:5,
  skipped as ambiguous) was applied by hand to `_clean.txt` before the bundle was built (logged in the clean log).
- **Essay**: 3,529 → 3,172 words after the edit turn (target 2,000–2,400; Ps 83 3,084). Headings: The Pressure Cooker
  of Muzzled Speech / Bargaining with the Landlord in Handbreadths / The Dying King's Unsettled House. It argues the
  Abraham–David reading, says where Abraham does not fit (sin, plague, the gloating enemy) and fills that with David
  and Shimei (2 Sam 16:10 ~ 39:10), quotes Shabbat 30a and the Halevi stanza, ends on 39:8 → 40:2.
- **Fact check, the SI's material**: the checker caught one error that came from the SI itself (Gen 18:27 is not
  Abraham's OPENING plea; it follows the fifty) and writer overreach (David "hands the treasure to Solomon"; the death
  notices "exact"; Radak and Meiri made to say "set his house in order"; Shabbat 30a "ends" with Solomon). All fixed
  by the revision.
- **One checker error, reverted by hand**: it called Halevi's וְיֹאכַל עֲצָמַי עָשׁ wrong and wanted עַצְמִי, on the
  evidence of an UNPOINTED quotation (עצמי spells both). The vocalized Sefaria (Wikisource) text has עֲצָמַי. The
  revision applied it; restored in `copy_edited.md` and `edited_intro.md`, DOCX + PDF re-rendered ($0,
  `run_docx_only.py 39 --pdf` with the same PSALMS_OUTPUT_ROOT). Same class as S386's lesson: an unpointed witness
  cannot settle a vowel.
- **Echo repeat**: Brahms, *Ein deutsches Requiem* III (already in the Ps 49 guide) was cut by the copy editor. That
  movement SETS Ps 39:5–8, so this is reception, not an echo; the rule has no exemption for a work that sets the
  psalm itself. Offered to the author, not changed.
