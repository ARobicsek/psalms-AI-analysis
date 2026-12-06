# Next session (421): start here

Session 420 (record: `IMPLEMENTATION_LOG.md` Session 420; `archive/psalm_81_S420_cold_critic/README.md`) did not
run a psalm. It took the author's verdict on S419's Ps 81 essay test and built, on the GLM-5.4 essay, an editing
pass the author likes: **a cold-reading helper (Gemini 4 Carbon) whose notes GLM edits from.**

**The author's ask for this session: "try this GLM 5.4 with Carbon helper on ps 89".**

**Gemini 4 Argon, the default writer, still retires on 2026-12-15** (requests then redirect to `gemini-4-carbon`).
Nothing in production has changed yet.

## 0. The author's verdicts so far

- **S419 writers:** Argon best ("as expected"); Carbon "almost as good as argon, though was quite expensive"; GPT-6.2
  Sol "not good; poorly explained, incoherent seeming at times"; GLM-5.4 "a happy surprise ... not as good as
  argon/carbon but it WAS pretty good". GLM's two faults: LLM-style superlatives ("few psalms command more noise",
  "the only question the poem leaves is who will hear") and ideas not always explained clearly.
- **S420 round 1** (three cold critics, GLM-5.4 / Opus 5.5 / Carbon, each followed by a GLM edit): all three
  essays **worse**. Opus and GLM critiques "overly pedantic and detail oriented", without "great taste". Carbon's
  read was good, but the edit came out "too long, too careful (e.g. 'But two clarifications will keep the argument
  honest.'), kind of losing the thread". The critic script is deleted; outputs kept.
- **Round 2** (Carbon reframed as a HELPER + section titles + length and tone guard): "MUCH improved!!!!"
- **Round 3** (+ the brief's-words check + "missed chances"): fixed the two misses the author named ("First, the
  shape, once." and a flat thesis sentence). **This is the recipe to run on Ps 89: `helper3`.**

## 1. The recipe (`archive/psalm_81_S420_cold_critic/run_helper_arm.py`, arm `helper3`)

1. **GLM essay call** (S419 `run_essay_arm.py MODEL long`): the production essay prompt, with the instructions'
   "1,200–2,000 words" swapped for "2,200–2,600"; GLM-5.4 at `reasoning_effort` high, streamed (`glm_client.py`).
2. **Carbon helper notes** (thinking high), from a fresh call with only the psalm and the essay. The reader:
   an educated lay person who READS HEBREW and asks what the psalm is about, what makes it interesting, what they
   had never seen. Five parts, ≤ ~1,000 words: what I came away with; the thread; tics (superlatives, mic drops,
   the brief's words, signposts that announce a step); missed chances (≤ 3 flat big sentences); keep.
   Two $0 lists go in: `superlatives.find_candidates` hits and `echo_list` (4-word runs shared with the essay
   instructions + `ECHO_PATTERNS`).
3. **GLM edit turn** in the SAME conversation as the essay call (its reasoning sent back as `reasoning_content`):
   about 3 `####` section titles (steps of the argument, not runs of verses), mend the thread, fix tics, rewrite
   the brief's words and the missed chances, keep length at about the draft's (2,000–2,400), no caveats and no
   defence of the argument.
4. **Production fact check + GLM's own revision** (S419 `finish_arm`'s `GLMRevision`).

Ps 81 costs: helper notes $0.25–0.73 (Carbon's thinking varies), edit $0.10 cached / $0.40 not, check + revision
~$0.15–0.26. With the essay call (~$0.39 on Ps 81) the whole essay ≈ $1.00–1.25 (Argon's essay path: $1.53).

## 2. What Ps 89 needs (the scripts are hard-wired to Ps 81)

- `run_essay_arm.py`, `finish_arm.py` (S419) and `run_helper_arm.py` (S420) all set `PSALM = 81`, and
  `glm_history()` reads S419's `glm-5.4-long/` folder. Make the psalm and the essay folder arguments (or copy the
  three scripts into a new `archive/psalm_89_S421_glm_helper/`); write nothing under `output/psalm_89/`.
- `glm_history()` refuses to continue if the rebuilt prompt is not byte-identical to the one the essay call
  saved; keep that check.
- Ps 89 is big: trimmed bundle 476,594 chars (Ps 81 ~295K into the writer). GLM's context is 1M, so the size is
  fine, but the essay call's input cost grows (~$0.50–0.60 fresh at $1.40/MTok).
- **The comparison:** the production Argon essay from S418 (`output/psalm_89/`: 3,032 words, a Mozart opening,
  three `####` sections). It has been through the copy editor and the GLM essay will not have been, so compare
  either against Argon's pre-copy-edit essay (the revision's `_revised.md`) or say so in the PDF. Render as S420's
  `render_pdf.py` does (essays with the writer in each page header; the helper notes as an appendix) into
  `Documents/Psalm study guide/`.

## 3. Watch on the Ps 89 run

- Superlatives and mic drops after the edit (Ps 81 round 3 left "exactly", "Everything ... serves", and a
  superlative swapped for another: "the poem's most startling sentence").
- Length: the edit should hold ~2,000–2,400 (Ps 81: 2,084 → 1,870). Round 1's notes made it balloon.
- The fact check's rate (GLM S419 16.7/100; round 3 3/32). The checker missed a claim it caught in S419
  ("לוּ ... past mending"; Rashi reads "still"), so a low count is not proof.
- Z.ai's cache on the edit turn (it hit twice on Ps 81 and missed three times).

## 4. After Ps 89: what a production GLM writer would still need

- **GLM's verse notes are untested.** The essay is half the writer's output; the verse call is the larger half
  (Argon's Ps 89 verse call used 44K tokens). GLM's output cap is 131,072.
- A GLM forest path (`MasterEditor`: essay, edit, verse calls; `glm_client` is archive-only), a `WriterRevision`
  GLM `_call` (the archive's `GLMRevision`), and the helper stage between the essay call and the edit turn.
- Or keep Argon's successor (Carbon, no code) as the writer and test the helper on top of it.
- If the author picks a successor: update `--master-editor-model`'s default and the memory `writer-model-choice`,
  and log the model actually served (Gemini's `model_version`) so the silent Argon → Carbon redirect is visible.

## 5. Carried whole: the 420 prompt

Everything in `docs/plans/NEXT_SESSION_PROMPT_session_420.md` that §0 does not settle still stands: the Carbon
writer risks (thinking against the 65,536 cap, its edit turn missing the cache), the Sol notes, Ps 90's watch
items (Sound Patterns' first appearance), and the 419 prompt behind it.

## Housekeeping

- Uncommitted: the S419 changes (`src/utils/cost_tracker.py`, `tests/test_prompt_caching.py`, the S419 archive),
  the S420 archive, and these docs. No `src/` change in S420.
- Z.ai balance: about $7.40 (S419 left ~$9.38; S420 spent ~$2.00 on GLM).
- S420 cost about $6.30 (round 1 $3.92, round 2 $1.37, round 3 $0.98).
