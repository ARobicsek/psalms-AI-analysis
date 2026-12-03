# Psalm 89 — Session 418 run

`python scripts/run_enhanced_pipeline.py 89` (all defaults), 16:18–18:00 on 2026-11-26, exit 0, **$12.99**. Log
`run.log` (local only). Guide `output/psalm_89/`, copied to `Documents/Psalm study guide/Psalm 89.docx` (+ PDF, 40 pp).

## Cost by stage

| stage | $ |
|---|---|
| deep research cleanup | 0.08 |
| macro (Opus 5.5, no refusal) | 0.34 |
| echoes v3 (62 entries: 30 literature / 20 beyond / 12 far; 0 dropped as used; ~20 min, no flex 429s) | 1.49 |
| micro + bundle (reception 39 of 504 passages; trimmed bundle 476,594 chars) | 3.13 |
| synthesis discovery (Opus 5.5; in 351K, out 77K tokens; 13 min; no refusal) | 2.94 |
| Argon writer (essay $0.63, edit $0.12, verses $0.49) | 1.24 |
| citation check (13 candidates, 0 kept) | 0.11 |
| repeat check (53 works, 1 repeat) | 0.01 |
| fact check (560 claims, **48 contradicted = 8.6/100**, 37 unverifiable) | 2.31 |
| writer revision (48/48, 36 paragraphs) | 0.63 |
| copy editor (10 changes) | 0.71 |

## Watch items from the 418 handoff

- **No refusal** anywhere (macro and SD both on Opus 5.5); the fallback did not fire.
- **Micro on a long psalm, unchunked** (Sonnet 5.5, one Stage-1 call): commentary 241 chars/verse (Ps 78: 171;
  Pss 84–88: 222–315), 2.3 lexical insights/verse at 247 chars each (short psalms 300–530), **3 of 53 verses with no
  figurative entry** (Ps 78: 27 of 72). Thinner in lexical depth than a short psalm, far better than Ps 78: chunking
  not needed here.
- **Argon's 65,536-token cap**: the verse call used 44,254 (68%), thinking only 5,537; 53 verses in 38 notes
  (grouped runs: 4–5, 6–7, 10–11, 12–13, 16–18, 20–21, 22–24, 25–26, 27–28, 29–30, 31–32, 34–35, 41–42). The verse
  call is not chunked; Pss 104–107 and 119 may not fit.
- **Essay length**: draft 3,283 → edit 3,123 → copy-edited 3,032 words; the edit turn cut only 4% (Ps 88: 16%).
  Shape: a four-paragraph opening (Mozart's 1775 Munich offertory on 89:2, which loops the vow and stops) and three
  `####` sections (Sealing Every Exit / The Eighth "You" and the Unspoken Charge / From the Mouth to the Bosom), one
  argument: vv. 1–38 build the case that makes v. 39 impossible, and the indictment stops one word short of calling
  God a liar.
- **Repeat**: the Christian Legal Fellowship coat of arms (used in Ps 72), cut by the copy editor.
- Revision guard on P144, P145, P150: only the block quotation Argon repeated inside its replacement was dropped;
  all three fixes landed.
- No Rashi warning; no OpenAI flex 429s this time.

## Wrap-up (2026-12-02)

The author: "the output looks fine". At the wrap-up, `test_no_model_is_on_expired_introductory_pricing` failed as
designed: Argon's $2/$10 launch price ended 2026-11-30. The durable row ($4/$20, cache read $0.20) was re-checked
against current reports of Google's page and stands; the `INTRO_PRICING` entry is removed. Neon's $3/$15 (cache
$0.15) is now confirmed in Google's launch post. At December prices Ps 89's writer + revision would have cost
≈ $3.70 instead of $1.87.
