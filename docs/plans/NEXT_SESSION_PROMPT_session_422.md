# Next session (422): start here

Session 421 (record: `IMPLEMENTATION_LOG.md` Session 421; `archive/psalm_89_S421_glm_helper/README.md`,
`archive/psalm_87_S421_glm_run/README.md`) ran the GLM-5.4 + Carbon-helper essay recipe on Ps 89. The author:
**"this was quite good. let's plan to use this set of models and this workflow moving forward."** S421 then built the
workflow into `src/` behind `--master-editor-model glm-5.4` and ran the first full guide on it, Ps 87.

**Gemini 4 Argon, still the default writer, retires on 2026-12-15** (it silently becomes `gemini-4-carbon`). The default
must move before then.

## 0. First: the author's read of the Ps 87 guide

`Documents/Psalm study guide/Psalm 87 - GLM-5.4 with Carbon helper.pdf` (19 pp.; side folder `output/_glm_ps87_S421/`).
The essay recipe is approved; **the liturgy + verse half is new and unread**: the verse helper prompt and the verse
edit request (`writer_helper.VERSE_HELPER_PROMPT`, `VERSE_EDIT_REQUEST`) were written in S421 on the essay's
principles. Ask what the author thinks of the verse notes, the liturgical section, and the appendix.
The production Argon Ps 87 guide is `Documents/Psalm study guide/Psalm 87.docx`, for comparison.

## 1. If the author approves: make GLM the default (before 2026-12-15)

- `scripts/run_enhanced_pipeline.py`: the function default `master_editor_model: str = "gemini-4-argon"` and the CLI
  fallback `args.master_editor_model = "claude-opus-5-5" if args.writer_prompt == "v4" else "gemini-4-argon"`; the
  flag's help text. `tests/test_forest_writer.py::test_the_default_writer_is_gemini_4_argon` pins both: rename and
  update it deliberately.
- Update the memory `writer-model-choice`, CLAUDE.md's Quick Commands (first line) and the writer bullet.
- Decide what happens to `gemini-4-argon` after 12-15. Requests then redirect to Carbon, which as a writer cost about
  2.2× Argon's essay path in S419. Either leave Argon selectable with a warning, or refuse it after the date.
- `ZAI_API_KEY` must be in `.env` on any machine that runs the pipeline. The Z.ai balance was about $6.70 at the
  start of S421's Ps 87 run, minus about $0.70 for it, so roughly **$6 is left** (about 5–8 guides). Tell the
  author to top it up.

## 2. Watch on the next GLM runs

- **Facts.** Ps 87: 24/117 contradicted (20.5/100) vs Argon's 11.3/100; Ps 81 essay 16.7/100. All were revised,
  but a writer that errs twice as often probably slips more past the checker. They were mostly commentator
  attributions and verse references. If it persists, the lever is the writer's instructions (accuracy) or the
  checker's budget, not the helper (it never sees the sources, by design).
- **Carbon at thinking `medium`** (changed after the Ps 87 run, from one comparison): watch that its notes still
  catch the thread breaks and flat sentences. Notes and thinking are in `psalm_NNN_{essay,verses}_helper_*` beside
  the outputs. Carbon's thinking varies a lot from run to run.
- **The new flat-sentence check** in the verse helper (part 4, over the liturgy AND the notes, cap
  `max(3, n_verses // 4)`): Ps 87's run predates it. On a long psalm (13 for Ps 89) check that the verse edit does
  not balloon.
- **Long psalms.** GLM's output cap is 131,072 tokens; the verse edit re-writes the whole liturgy + verse section,
  so on Pss 89, 104–107, 119 it is a second full-length output. It has not been tried on a long psalm. Argon's
  Ps 89 verse call used 44K.
- **Z.ai's cache.** All of the Ps 87 GLM turns after the first read the cached conversation (147–163K tokens). A miss
  costs ~$0.25–0.55 a call on a long psalm.
- The editors' report and `writer_calls.json` list six writer calls (essay, essay_helper, essay_edit, verses,
  verses_helper, verses_edit).

## 3. Smaller items

- Ps 89's GLM essay lost the Mishnah's reading of עִקְּבוֹת מְשִׁיחֶךָ in the edit (the helper said "move it to the
  v. 52 note"; in a full run the verse call comes after and could take it, but nothing tells it to).
- PDF cosmetic (production renderer): a long Hebrew quotation lifted out of a sentence leaves the next line starting
  ". A hymn follows" (seen in the Ps 89 test PDF).
- The SI pipeline (`run_si_pipeline.py`) and `--writer-prompt v4` have no GLM path (Opus only); the S414
  `--special-instruction` route goes through the forest writer and so works with GLM.

## 4. Carried whole: the 421 prompt

Everything in `docs/plans/NEXT_SESSION_PROMPT_session_421.md` that §0–3 do not settle still stands (its §4 "what a
production GLM writer would still need" is now built), and so do the 420/419 prompts behind it: Ps 90 is the next new
psalm (Sound Patterns' first appearance).

## Housekeeping

- **Uncommitted:**
  - S419: `src/utils/cost_tracker.py`, `tests/test_prompt_caching.py`, its archive;
  - S420: its archive;
  - S421: `src/agents/writer_helper.py`, `src/utils/glm_client.py`, the edits to `master_editor.py`,
    `writer_revision.py`, `run_enhanced_pipeline.py`, `document_generator.py`, `commentary_formatter.py`,
    `pipeline_summary.py` and `editors_report.py`, `tests/test_writer_helper.py`, `tests/test_forest_writer.py`,
    two archives, and the docs.

  Offer the author a commit.
- **613 tests pass.** S421 cost about $5.10 (Ps 89 essay $1.33, Ps 87 run $3.44, Carbon thinking A/B $0.35).
