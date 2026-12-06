# Next session (420) — start here

Session 419 (record: `IMPLEMENTATION_LOG.md` Session 419; `archive/psalm_81_S419_essay_ab/README.md`) did not run
a psalm. **Gemini 4 Argon, the default writer, retires on 2026-12-15**: from then its requests silently redirect
to `gemini-4-carbon` (same $4/$20). S419 tested replacements on the Ps 81 essay only (essay + edit turn + fact
check + the writer's own revision, one shared prompt):

| Writer | Words | Contradicted | Cost |
|---|---|---|---|
| Gemini 4 Argon (control) | 2,547 | 5 / 53 | $1.53 |
| Gemini 4 Carbon | 2,285 | 3 / 73 | $3.32 |
| GPT-6.2 Sol | 1,446 | 0 / 47 | $0.60 |
| GPT-6.2 Sol, asked for 2,200–2,600 | 2,180 | 1 / 52 | $0.61 |
| GLM-5.4, asked for 2,200–2,600 | 2,084 | 8 / 48 | $0.62 |

The author is reading `Documents/Psalm study guide/Psalm 81 - Four essays with the psalm.pdf` and
`Psalm 81 - Essay test (GLM-5.4).pdf`.

## 1. First: the author's verdict, then act before 2026-12-15

- **Carbon** needs no code (it is what Argon becomes). Risks: it thinks 3–4× more, and the 65,536-token cap
  includes thinking (Argon's Ps 89 verse call already used 44K), so the verse call may need a lower thinking level,
  chunking, or `background=True` long decode. A full Carbon guide likely costs $3–5 more than Argon's. Its edit
  turn missed Gemini's implicit cache on Ps 81: check the cache on a full run.
- **GPT-6.2 Sol** is not wired: `MasterEditorV2._call_gpt_writer` refuses `gpt-6-*`, and `WriterRevision` has no
  GPT path. It needs a Responses-API forest writer (essay, edit, verse calls chained by `previous_response_id`)
  and a revision `_call` (the archive's `ResponsesRevision` is the model). It obeys the length line literally, so
  production would need a Sol-only length target, and it writes no section headings. Its fact checker is the same
  family (gpt-6-sol), so its error counts are not independent.
- **GLM-5.4** is not wired either (archive `glm_client.py` only); it had the highest error rate.
- If the author wants more Argon guides before the cut-off, Ps 90 is next (§2).
- When the successor is chosen: update `--master-editor-model`'s default, the memory `writer-model-choice`, and
  log the model actually served (Gemini's `model_version`) so a silent redirect is visible.

## 2. Ps 90 watch items (carried from the 419 prompt)

- **Sound Patterns' first appearance** (90:2): the section should appear in the bundle; check the writer describes
  the sound and does not claim it chose the words.
- The writer's cost line at Argon's December price; the essay edit turn's cut (4% on Ps 89).

## 3. Carried whole: the 419 prompt

Everything in `docs/plans/NEXT_SESSION_PROMPT_session_419.md` still stands: the long-psalm verse-call cap
(Pss 104–107, 119; now also a Carbon question), the refusal-fallback watch, the Ps 88 Documents name, and the
prompts behind it.

## Housekeeping

- Uncommitted: `src/utils/cost_tracker.py` and `tests/test_prompt_caching.py` (the three new price rows), the
  S419 archive folder, and these docs. 601 tests pass.
- `ZAI_API_KEY` is in `.env` (Z.ai balance ~$9.38).
