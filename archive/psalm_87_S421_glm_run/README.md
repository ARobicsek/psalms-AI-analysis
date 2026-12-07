# Session 421: the first full guide on the GLM-5.4 writer with Gemini 4 Carbon as cold reader (Psalm 87)

After the Ps 89 essay test (`archive/psalm_89_S421_glm_helper/README.md`) the author said: "this was quite good.
let's plan to use this set of models and this workflow moving forward. pls make sure this orchestration is
correctly captured in the methods section of the output. now let's do the liturgical section and the verses. let's
do ps 87. as with the essay, let's do a GLM pass followed by carbon helping." S421 built the workflow into `src/`
behind `--master-editor-model glm-5.4` (default unchanged) and ran Ps 87 on it.

## The run

```
cp -r output/psalm_87/. output/_glm_ps87_S421/psalm_87/   # then removed: cost.json, the DOCX/PDF, forest_essay_call.json
PSALMS_OUTPUT_ROOT=output/_glm_ps87_S421 python scripts/run_enhanced_pipeline.py 87 \
    --output-dir output/_glm_ps87_S421/psalm_87 --skip-macro --skip-micro --skip-lit-echoes \
    --reuse-synthesis-discovery --master-editor-model glm-5.4
```

It reused S416's research and synthesis discovery. Exit 0, **$3.44**. `output/psalm_87/` was unchanged (mtimes
compared). Log: `output/_glm_ps87_S421/run.log`. Guide:
`Documents/Psalm study guide/Psalm 87 - GLM-5.4 with Carbon helper.pdf` (19 pp.).

| Writer call | Result | Cost |
|---|---|---|
| GLM essay | 147K tokens in, 13.3K out (8.8K reasoning); 2,292 words | $0.26 |
| Carbon essay notes (thinking **high**) | 1,079 words; 39K out (37K thinking), 475 s | $0.80 |
| GLM essay edit | cache read 147K; 2,271 → 1,992 words, 3 `####` sections | $0.09 |
| GLM liturgy + verses | cache read 163K; 18.4K out | $0.14 |
| Carbon verse notes (thinking **high**) | 1,291 words; 37K out (34K thinking), 394 s | $0.78 |
| GLM verse edit | 3,056 → 3,002 words; 0 Hebrew/translation lines changed | $0.13 |
| **Writer total** | | **$2.20** |

Then: citation check $0.06, echo-repeat check $0.01, **fact check $0.61: 117 claims, 87 supported,
24 contradicted (20.5/100), 6 unverifiable** (the S416 Argon guide had 17/150, 11.3/100); GLM revision $0.17,
24/24 handled, 17 paragraphs rewritten; copy editor $0.40.

The contradictions are mostly commentator attributions (Alshich, Malbim, Chida, Ketubot), verse references (Exod
20:24, Ps 137:5, Ps 69:29), Tanchuma and Targum details, Genesis 10, and Paul's use of the Septuagint. GLM's
error rate is about twice Argon's, as on the Ps 81 essay (16.7/100). Carbon cannot help here: by design it never
sees the sources.

The verse edit cleared most of what Carbon marked: four "The introduction took up…" openings, "the only",
"nowhere else", "remotest peoples", and v. 2's "brackets" promise, which v. 3 never kept. One "exactly" stayed.

The methods page lists, in order: Master Writer glm-5.4; Cold Reader (…) gemini-4-carbon; Fact Check gpt-6-sol;
Revision glm-5.4; Copy Editor gpt-5.4. The reasoning appendix is GLM's raw reasoning for each call, the draft
first and then, after "Editing pass:", its edit from Carbon's notes. Carbon's notes and thinking are not printed:
they are `psalm_087_{essay,verses}_helper_{notes.md,thinking.txt,prompt.txt}` in the run folder.

## Carbon's thinking level (`helper_thinking_ab.py`, $0.35)

The author asked: "can we get carbon to think less to reduce cost and time?" This re-sent the same two saved
prompts at lower levels (Gemini accepts minimal / low / medium / high):

| Read | high | medium | low |
|---|---|---|---|
| Essay | $0.80, 475 s | **$0.11, 66 s** | $0.06, 33 s |
| Verses | $0.78, 394 s | **$0.09, 38 s** | $0.09, 43 s |

At `medium` the notes caught the same big things as at `high`:
- Essay: the same three flat sentences, plus cut the Haudenosaunee detour, unpack the שָׁם/בָּהּ crux, and move
  ושרים to the notes.
- Verses: v. 2's broken brackets promise; v. 6's missing ספר root; v. 7's lexicon dump; the "introduction"
  openings.

`high` caught a few more tics, including one logic slip ("the nations never do a thing", but they sing and dance
in v. 7). `medium` found the v. 5 tension `high` missed ("the one born in her will establish her" against the
claim that the nations are passive). It also wrote one Arabic letter in place of a Hebrew ס. `low` was no
cheaper on the verse read, and thinner (two missed chances). **Production now uses `medium`**
(`writer_helper.HELPER_THINKING`). All six sets of notes are in `helper_ab/`.

## Also changed during the session (after this run)

- The author: "I'd like the new carbon helper to also look for flat sentences in the liturgy and verse notes."
  Part 4 of the verse helper's prompt is now "Flat sentences and missed chances", over the liturgical section
  AND the notes. Its cap is `max(3, n_verses // 4)` (Ps 87: 3; Ps 89: 13). The verse edit request names both
  places. This run used the old text (at most three, verse notes only).
