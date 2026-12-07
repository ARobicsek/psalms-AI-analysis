# Next session (423): start here

Session 422 (record: `IMPLEMENTATION_LOG.md` Session 422) made **GLM-5.4 + the Gemini 4 Carbon cold reader the
default writer** (the author, on the S421 Ps 87 guide: "the final product was good. let's switch over our production
orchestration to the one we used for generating ps 87"). It then fixed the author's Ps 87 notes in the GLM path, added a
second search for Hebrew poem originals in echoes v3, and rewrote the two Gemini deep-research skills.
**None of the S422 writer or echoes changes has had a paid run.** Ps 90 is the next new psalm and will be the first.

**Gemini 4 Argon retires on 2026-12-15.** It is no longer the default. If someone picks it after that date, the run
warns, and Google sends the requests to Carbon.

## 0. Before Ps 90 runs

- **Deep research.** The author re-uploads the two skills to Gemini (`docs/prompts_reference/gemini_skills/
  psalm-research-v2.txt`, `psalm-data-checker.txt`) and runs the research and checker chats for Ps 90 with them.
  New in the research skill: item 8, poems and songs that QUOTE the psalm word for word, with lines copied from a page
  [seen]. New in the checker: a poem or song that no page prints is WRONG and gets deleted, and every WRONG item now
  carries its correction (the author's live skill had lost that phrase). Check that the cleaned report keeps the item-8
  entries that the checker confirmed. Then check that the writer uses them.
- **Z.ai balance.** It was about $6 after S421. Each guide costs about $0.7–1 of GLM. Ask the author whether they topped
  it up. `ZAI_API_KEY` must be in `.env`: without it the run now stops at argument parsing.

## 1. Watch on Ps 90 (the first paid run of the S422 changes)

All of these are in `src/agents/writer_helper.py` (`S422_*_EDITS`, `SOUND_RULE`, `glm_*_instructions`) unless named
otherwise:

- **Headings.** The GLM draft now has no headings. Carbon's part 5 ("Where it turns") says where the essay turned, and
  the edit divides it there, with no number given. Check three things:
  - the thinking no longer counts headings;
  - the titles are plain and concrete, taken from the poem's words, not slogans or paradoxes;
  - the edit does not leave the essay with no headings at all, or one heading every paragraph.
- **Sound.** Read every sound claim in the guide. Each should be a true rhyme, a repeated root, a pun the meaning needs,
  or an item from the Sound Patterns section. **Ps 90 is the first psalm with a Sound Patterns section** (S412), so
  also check that GLM uses it without claiming the sound chose the words. Carbon's notes should say which claims it did
  not hear, and the edit should cut those.
- **"quiet/quietly"** should be gone, or nearly gone.
- **Greek** should appear as Greek, then *transliteration* in italics, then English. The edit requests now list any Greek
  that lacks its Roman letters.
- **Hebrew originals** (`echoes_v3._find_originals`).
  - Find the log line for the original-only search and see how many originals it recovered, and at what cost (Ps 87's
    test: 2 of 2, 1.2¢).
  - Check that a Sefaria URL is read through the API.
  - Where an original is still missing, check that the guide quotes the poem in English rather than dropping it.
- **Non-Hebrew poetry in the verse notes.** Ps 87 had none. The echo count covers the whole guide, so GLM counted the
  essay's two echoes and then chose rabbinic and Hebrew items for the notes. If Ps 90's notes have none again, this is
  a real pattern. The lever is the verse instructions' echo target (count the notes alone), not the helper.
- **Carried from 422:**
  - GLM's fact rate (Ps 87: 20.5 contradictions per 100 claims, Argon 11.3);
  - Carbon at thinking `medium`;
  - the flat-sentence cap on a long psalm (it has not run on one yet);
  - Z.ai cache hits;
  - six writer calls in `writer_calls.json`.

## 2. The author's standing decisions from S422 (in memory)

- Do not widen the Sefaria reception search. No Kook-like (mystical or philosophical) or kabbalistic sources
  (`reception-source-scope`).
- A Hebrew poem whose original cannot be retrieved may be quoted in English alone (`divine-names-and-hebrew-quotes`).
- Helper preferences: flag "quietly"; allow a sound claim only if it can be heard; put headings where the argument
  turns, with no count (`essay-helper-preferences`).

## 3. Carried whole: the 422 prompt

`docs/plans/NEXT_SESSION_PROMPT_session_422.md` §2–3 still stand:
- the Ps 89 Mishnah reading lost in the essay edit;
- the PDF line that starts with ". A hymn follows";
- no GLM path in `run_si_pipeline.py` or `--writer-prompt v4`.

So do the 421/420/419 prompts behind it.

## Housekeeping

- S421 and S422 were committed together at the end of S422. The archives' outputs were left untracked as usual (the
  READMEs, scripts and the two Ps 89 files the tests pin were committed).
- **622 tests pass.** S422 cost about $0.01.
