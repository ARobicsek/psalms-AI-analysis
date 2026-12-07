# Session 421: GLM-5.4 essay + Gemini 4 Carbon helper on Psalm 89

The author's ask: "try this GLM 5.4 with Carbon helper on ps 89". This applies the S420 recipe `helper3`
(`archive/psalm_81_S420_cold_critic/README.md`) to Ps 89 and compares the result with the production Argon essay
from S418. Nothing under `output/psalm_89/` was written (the driver checks file mtimes before and after).

## Scripts

- `run_glm_helper.py essay|helper|all`: a thin driver. It imports the S419 scripts (`run_essay_arm.py`,
  `finish_arm.py`, `glm_client.py`) and the S420 script (`run_helper_arm.py`), points their `PSALM` and folder
  globals at Ps 89 and at this folder, and runs their code unchanged. The S420 safeguard still holds: the edit turn
  continues the essay conversation only if the rebuilt prompt is byte-identical to the one the essay call sent.
  - `essay` → `glm-essay/`: the production essay prompt (built by `MasterEditor`, length line "2,200–2,600"),
    GLM-5.4 at reasoning effort high. There is no production edit turn: the helper's edit is the only edit, as in S420.
  - `helper` → `helper3/`: Carbon's helper notes, GLM's edit turn, the production fact check (flex) and GLM's
    own revision.
- `render_pdf.py` → `Documents/Psalm study guide/Psalm 89 - Argon essay and GLM essay with Carbon helper.pdf`
  (11 pp.; the DOCX stays here): Argon's essay, then GLM's, then Carbon's notes as an appendix. **Argon's essay is
  taken from `psalm_089_revised.md`** (after Argon's revision, before the copy editor), so both essays stand at the
  same stage. That file keeps one newline between paragraphs, so the renderer adds the blank lines back.

## Results

| Step | Result | Cost |
|---|---|---|
| GLM essay call | 352K tokens in (no cache), 13.1K out (8.5K reasoning); **2,451 words** | $0.55 |
| Carbon helper notes | 1,285 words (asked for ≤ ~1,000); 12K tokens out | $0.28 |
| GLM edit turn | **cache hit** (351,744 of 367K cached); 2,451 → **2,145 words**; superlative hits 2 → 0 | $0.14 |
| Fact check (flex) | 45 claims: 40 supported, **2 contradicted**, 3 unverifiable (4.4/100) | $0.35 |
| GLM revision | 2/2 claims handled, 2 paragraphs rewritten | $0.01 |
| **Total** | | **$1.33** |

For comparison, Argon's Ps 89 essay call + edit cost $0.75 at the launch price (≈ $1.51 at today's $4/$20), with
no fact check, and ran 3,123 words. Its guide-wide fact check found 48 contradictions in 560 claims (8.6/100).

**The two contradictions** (both fixed by the revision): "in four words" for the three words וְאַתָּה זָנַחְתָּ
וַתִּמְאָס (v. 39); and the Tisha B'Av lament "amended in the singing" (the kinah reuses the verbs of v. 39; it does
not amend the psalm). **Unverifiable:** that both Sefire parties were Aramean; "a century or so before this
psalm"; and that the lament was "assigned" to the Ninth of Av.

## What the helper caught and the edit did

The draft repeated both faults the author named on Ps 81, and one of S420's tics word for word: "First, the shape,
because everything depends on its proportions." The helper flagged it, and also "its deepest craft", "the
sweetest lines in the royal tradition", "the poem's most astonishing restraint", "the oldest signatories there
are", and six paragraph-ending mic drops. On the thread: it moved the servant/vocative paragraph ahead of the MLK
comparison, cut the Jeremiah 31 / Exodus 24 tangle (which carried the slip "Psalm 45's complaint" for v. 45), and
finished the psalm through v. 53 before turning to Book IV and the tradition. Its three missed chances:
1. "his own mouth stops just short of perjury" → rebuilt on the psalm's mouths and lips (בְּפִי v. 2, מוֹצָא
   שְׂפָתַי v. 35) and on calling God a liar, which ties back to the Spanish sage;
2. "not a restoration … a redistribution" → servant (עַבְדִּי vv. 4, 21) widening to servants (עֲבָדֶיךָ v. 51),
   "What was sworn to one crown is paid to a whole people";
3. the Newton da Costa "paraconsistency" ending → sun and moon above the profaned crown, and the doubled Amen
   signing both facts.

The edit took up all of these. It added three `####` titles: "The floor gives way", "The withheld verdict" and
"Sun, moon, and Amen".

**Lost in the edit:** the Mishnah's reading of עִקְּבוֹת מְשִׁיחֶךָ (Sotah 9:15, "in the footsteps of the
Messiah"). The helper suggested moving it to the v. 52 note, and since there are no GLM verse notes it is simply gone.

**Still there (watch items):** "a precision worth stopping over", "runs exactly seven times", "a line rare enough
to stop at", "It could pray this and remain standing." (a short mic drop), and a closing callback line, which the
helper asked to keep. The section order ends on the tradition, not the doxology. The doxology paragraph sits in the
middle of the last section.

## Carried to the author

- The verdict on GLM + helper vs Argon on Ps 89.
- GLM's verse notes are still untested (see the 421 prompt §4); Argon retires 2026-12-15.
- Z.ai balance: about $7.40 before this session; this run spent about $0.70 on GLM (essay $0.55, edit $0.14,
  revision $0.01), so about $6.70 is left.
