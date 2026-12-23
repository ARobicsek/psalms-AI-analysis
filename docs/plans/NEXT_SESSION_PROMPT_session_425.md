# Next session (425): start here

Session 424 (record: `IMPLEMENTATION_LOG.md` Session 424) added **diagrams of the connections between verses** as a
separate last step, pipeline STEP 5e. Session 423 (Ps 90, the first run of the S422 writer changes) is logged there too.
There is no 424 prompt: S423 ended without a handoff.

## 1. The author's read of the diagram samples (open)

`Documents/Psalm study guide/Psalm 85 - verse diagrams sample.pdf` (15 diagrams in 18 pages) and `Psalm 90 - verse
diagrams sample.pdf` (9). Questions put to the author, not yet answered:
- Are there too many? A few only follow one word through several verses ("salvation" in Ps 85). If the author does not
  want those, the lever is WHAT A DIAGRAM IS FOR in `diagram_placer.PROMPT` ("one word passes from hand to hand").
- Hebrew only is still on trial ("let's try"). The version with English is
  `archive/verse_diagrams_prototype/verse_diagrams_with_english.py`.

The stored Ps 90 guide has the two diagrams the author asked for, not the sample's nine. No other finished guide has
any. `python scripts/run_diagrams.py N --pdf` adds them to one (~$0.20); run it only for guides the author names.

## 2. Watch on the next new psalm (Ps 91): the first full run with STEP 5e

- STEP 5e has been tested by itself on finished guides, never inside a full run. Read the `[diagrams]` log lines, the
  "verse diagrams" row in the cost file, and the methods page's "Verse Diagrams" line. Look at the pages.
- The writer's prompts have no diagram text. If a diagram block or a sentence about a diagram shows up in the drafts,
  something is wrong.
- The S423 edits, also new in a full run: the verse echo target counts the notes alone, and Carbon and GLM may not cut
  an echo. Check for non-Hebrew poetry in the notes, for at least 3 far associations, and for length creep.
- Carbon's notes ran over their cap on Ps 90 (1,967 words against ~1,200) and it reports 0 thinking tokens at `medium`.
- GLM's fact rate: Ps 87 20.5 contradictions per 100 claims; Ps 90 18.4, 14.9 and 16.1.
- Sound Patterns: Ps 90's item was chosen in GLM's thinking and never written.
- Deep research: the Ps 90 files each held two Gemini outputs glued together, and the doubled check hit the cleaner's
  $0.20 cap and stopped the run. Look at Ps 91's two files before the run.
- Z.ai balance: a guide now costs about $0.9-1.2 of GLM.

## 3. Carried

`NEXT_SESSION_PROMPT_session_423.md` §2 (the author's standing decisions) and §3 (the 422 prompt and those behind it).
Its §0-1 were done in S423. `_find_originals` did not fire on Ps 90, so it is still unproven in a full run.

## Housekeeping

- S423 and S424 were committed together. Run outputs and guides stay untracked, as usual.
- **665 tests pass.** S424 cost about $3.40; Ps 90 (S423) $13.02.
