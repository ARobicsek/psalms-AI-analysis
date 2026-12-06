# Session 419: Ps 81 essay-only writer test (Argon, Carbon, GPT-6.2 Sol, GLM-5.4)

**Why.** Google's email (2026-12-02): `gemini-4-argon` is deprecated and from **2026-12-15** its requests
redirect to `gemini-4-carbon` (same $4/$20, cache read $0.20; Carbon "can spend more tokens per turn"; 65,536
sync output cap). The author: Argon is "(by far, IMHO) the best writer we've tested". They asked to see Ps 81
essays from Carbon and GPT-6.2 Sol ("just the edited essay - not the verse commentary ... track cost"), with
the fact check and the writer's own revision; then Sol asked for ~2,500 words; then GLM-5.4 (Z.ai).

**Method.** One prompt for every arm, built by production code (`MasterEditor.write_commentary` on Ps 81's saved
macro, micro, research bundle and synthesis discovery, intercepted before the writer): inputs 364,657 chars +
essay instructions 20,572. Essay call, then the edit turn only when `forest_writer.essay_edit_request` asks
(production rule), then `FactChecker` (production defaults, flex) on the essay set as a guide's Introduction,
then `WriterRevision` with the arm's own model. Nothing under `output/psalm_81/` was touched. Argon ran as the
control because the production Ps 81 essay predates later essay-instruction changes.

The two "long" arms (`-long`) swap one line: "1,200–2,000 words of English." → "2,200–2,600 words of English.",
and raise the edit trigger from 2,400 to 2,800 words (target 2,300–2,600). Everything else is the same.

## Results

| Arm | Words (draft → final) | Edit | Fact check | Revision | Cost |
|---|---|---|---|---|---|
| `gemini-4-argon` (thinking high) | 2,883 → 2,547 | applied | 53 claims, 5 contradicted, 2 unverifiable | 5/5 | **$1.53** |
| `gemini-4-carbon` (thinking high) | 2,552 → 2,285 | applied | 73, 3, 2 | 3/3 | **$3.32** |
| `gpt-6.2-sol` (effort high) | 1,446 | not needed | 47, 0, 0 | none | **$0.60** |
| `gpt-6.2-sol-long` | 2,180 | not needed | 52, 1, 0 | 1/1 | **$0.61** |
| `glm-5.4-long` (reasoning high) | 2,084 | not needed | 48, 8, 1 | 8/8 | **$0.62** |

Total about **$6.70**. Word counts are `essay_measures` (before the revision).

- **Carbon thinks far more**: essay 30,338 thinking tokens vs Argon's 8,142 (501 s vs 183 s); its edit turn
  thought 15,718 and **missed Gemini's implicit cache** (200K input at full price, $1.21 vs Argon's $0.22).
  Risk for production: the 65,536 cap includes thinking, and Argon's Ps 89 verse call already used 44K.
- **Sol** obeys the length line exactly (1,446 inside 1,200–2,000; 2,180 when asked for 2,200–2,600), writes
  **no section headings** at either length, 0% sentences of 40+ words. Its fact checker is GPT-6 Sol, the same
  family, so its low error count is not independent. Most of its cost is a one-time 1.25× cache write on
  167K tokens. Not wired as a production writer: `MasterEditorV2._call_gpt_writer` refuses `gpt-6-*`; a
  Responses-API forest path would be needed.
- **GLM-5.4**: 16.7 contradictions per 100 claims (Argon 9.4, Carbon 4.1, Sol-long 1.9). Several are slips the
  others also made (v. 14 "ending on לִי", the Rosh Hashanah liturgy "only vv. 4–5", Herbert "three centuries
  ago"). No section headings. 12K reasoning tokens, 157 s; no "marathon thinking". Its revision's P14
  replacement carried the Herbert poem; the block-quote guard dropped those lines and the correction landed.
- Shared Gemini material: both Argon and Carbon used the Rekhmire brick-makers and an "open beak" idea.

## Files

- `run_essay_arm.py MODEL [long]`: essay + edit turn → `MODEL[-long]/` (`essay_draft.md`, `essay_final.md`,
  `thinking.md`, `result.json`, `sent_prompt_essay_call.txt`).
- `finish_arm.py ARM`: fact check + own revision → `psalm_081_fact_check.*`, `essay_revised.md`,
  `writer_revision.*`, `finish_result.json`. Sol's revision via the Responses API (`ResponsesRevision`),
  GLM's via `GLMRevision`.
- `glm_client.py`: GLM-5.4 over Z.ai's OpenAI-compatible endpoint (`https://api.z.ai/api/paas/v4/`, key
  `ZAI_API_KEY` in `.env`), streamed, `thinking: enabled`, `reasoning_effort` high, max 131,072; the edit turn
  sends the earlier `reasoning_content` back unmodified (docs require it). Prices from docs.z.ai, 2026-12-04.
- `render_packet.py`: summary table + the first four essays → `Documents/.../Psalm 81 - Essay test (Argon,
  Carbon, Sol, Sol long).docx` (+ PDF); an earlier three-essay version also sits there.
- `render_reading_pdf.py [glm]`: the psalm + four essays, each page headed with its writer →
  `Documents/.../Psalm 81 - Four essays with the psalm.pdf`; with `glm`, the GLM essay alone, no psalm →
  `Psalm 81 - Essay test (GLM-5.4).pdf`.
- Price rows added (`cost_tracker.py`): `gemini-4-carbon`, `gpt-6.2-sol` (aggregator prices, not OpenAI's own
  page; its long-context tier at ≥272K input is not encoded), `glm-5.4`; cache-read exceptions in
  `tests/test_prompt_caching.py`.

**Verdict: pending** (the author is reading the PDFs).
