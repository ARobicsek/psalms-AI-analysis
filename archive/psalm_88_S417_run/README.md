# Psalm 88 — Session 417 run: the Opus 5.5 refusal, and an Argon vs Neon writer A/B

The author asked for an A/B: arm A is the current pipeline (Argon writer + revision) and arm B uses Gemini 4 Neon at
thinking "high" for the writer and the revision. Neon "should be long term less costly than Argon (uses fewer
tokens and after the price change of Argon it will be cheaper per token)".

- **Arm A**: `python scripts/run_enhanced_pipeline.py 88` (all defaults). Exit 0, 15:06–16:47. Guide `output/psalm_88/`
  (production), log `A_run.log`. Copied to `Documents/Psalm study guide/Psalm 88 - A test (Gemini 4 Argon).docx` (+ PDF, 27 pp).
- **Arm B**: A's macro, micro_v2, research_v2/trimmed, synthesis_discovery, liturgy_catalogue, liturgy_set_aside and
  `echoes/` copied to `B/psalm_88/`, then
  `PSALMS_OUTPUT_ROOT=archive/psalm_88_S417_run/B … 88 --output-dir archive/psalm_88_S417_run/B/psalm_88
  --master-editor-model gemini-4-neon --skip-macro --skip-micro --reuse-synthesis-discovery --skip-lit-echoes --delay 0`,
  started when A's SD finished (in parallel with A's writer). Exit 0, 16:12–16:38. Log `B/run.log`. Copied to
  `Psalm 88 - B test (Gemini 4 Neon).docx` (+ PDF, 21 pp).
- Both PDFs printed on the Epson ET-3850 (the author's permission, driver default sides).

## 1. The refusal (first run, `run1_refused.log`, 09:42)

Opus 5.5's macro call returned `stop_reason == "refusal"` after 20 s: 0 chars of text, `stop_details` and
`diagnostics` null. Probes (`probe_macro.py`, `probe_refusal_parts.py`, ~$1 in all):

| prompt | Opus 5.5 |
|---|---|
| full macro prompt, Ps 88 (3 tries) | refusal every time, after 1.3K–3.4K output tokens (thinking only) |
| full macro prompt, Ps 87 | end_turn |
| macro prompt without the RAG context (the LXX, 1,776 chars) | end_turn |
| plain "analyse Ps 88" + Hebrew / English / both | end_turn |
| full prompt on Opus 5, Sonnet 5.5, Fable 5.2 | end_turn (all three) |

An output-side classifier, tripped by the whole (the psalm's death language twice over, Hebrew and Greek), not by
any one input. No category is given; a self-harm/despair classifier is a guess. In the real run, echoes (Opus 5.5
proposer, 287 s, end_turn), the liturgy librarian and synthesis discovery (Opus 5.5, $2.00) all passed: only macro refused.

**Fixed** (the author: *"can we try Neon high thinking as a fallback?"*): `src/utils/refusal_fallback.py`. A refusal
(only a refusal) in `MacroAnalyst`, `SynthesisDiscoveryAgent._stream_call` or `EchoesV3Agent._call` re-asks
`gemini-4-neon` at thinking `high`, once, with the same prompt text; never the refusing model. WARNING in the log +
a cost-tracker event. `gemini-4-neon` price row ($3/$15, cache read $0.15; launch reports, not yet on Google's page);
`--master-editor-model` accepts it; macro's `model_used` records the fallback (A's methods page said Opus 5.5 because
A's runner was loaded before that fix: stats + md corrected by hand and re-rendered at $0; the printed A copy has the
old line). SD's methods line is NOT yet fallback-aware (the agent is built inside `run_synthesis_discovery`).
Tests `tests/test_refusal_fallback.py` (+4); **601 pass**.

**The Neon macro output** (110 s, out 5,032 + 7,216 thinking): same keys as Opus 5.5's Pss 84–87; thesis 555 chars,
6 sections, 11 devices, 9 research questions (Opus: 501–618, 5–9, 13–19, 11); historical context and notes ~40%
shorter. Same telegraphic register. Spot-checked a dozen facts (four יְהוָה vv. 2/10/14/15, שַׁתַּנִי ×2, Selah vv. 8/11,
the hapaxes, 2 Kgs 15:5, Heman refs, KTU *bt ḫptt*, every LXX divergence vs Brenton): all right. Absolutes ("the
Psalter's sole fully unresolved lament", "sole imperative") left to the writer and fact check.

## 2. The A/B

| | A: Argon | B: Neon |
|---|---|---|
| essay draft | ~3,607 words, 12% long | ~3,126 words, 6% long |
| essay after the edit turn | **3,040** words, 2% long | **2,480** words, 2% long |
| headings | Architecture of a Room Without Doors / The Sabotaged Dawn / Why a Book of Praises Keeps This Poem | A Grammar with No Exit / The Living Dead and the Missing Answer / What an Unanswered Prayer Is For |
| writer output tokens (essay / edit / verses) | 14.5K / 14.6K / 34.7K = 63.8K | 18.4K / 12.3K / 21.9K = 52.6K |
| essay-edit cache | **MISS** (read 0, $0.46) | hit (read 141K, $0.26) |
| verse call | 331 s, cache read 156K | 186 s, cache read 160K |
| writer cost today / at Argon's Dec price | $1.28 / ≈ $2.56 | $1.36 / $1.36 |
| fact check | 330 claims, **35 contradicted (10.6/100)**, 19 unverifiable, $1.24 | 255 claims, **20 (7.8/100)**, 11 unverifiable, $0.97 |
| revision | 35/35 in 23 ¶, 1 rejected (P50, block-quote guard), $0.40 (Dec ≈ $0.80) | 20/20 in 12 ¶, 0 rejected, $0.38 |
| copy editor | 17 changes (28 of 29 edits applied), $0.51 | 16 changes (17/17), $0.44 |
| repeat check | 20 works, 0 used elsewhere | 22 works, 0 used elsewhere |
| guide (copy-edited, English words) | 12,184 | 9,210 |
| writer-onward cost | $3.66 | $3.25 |
| PDF | 27 pp | 21 pp |

Writer + revision: A $1.68 today, ≈ $3.36 at December's $4/$20; B $1.74 either way. About $0.55 of A's December figure
is the edit turn's cache miss (one psalm; Ps 84 also missed once). Neon's lower contradiction rate is ONE psalm, and
B makes fewer claims (shorter guide); compare per 100 claims, and read before concluding.

## 3. Full arm A cost: $8.78

macro $0.24 (Opus refused + Neon) · echoes $1.37 (~32 min, OpenAI flex 429s absorbed again) · micro + bundle $1.51
(bundle 320K, no Rashi warning: the S416 alias fix held) · SD $2.00 · writer $1.28 · citations $0.11 · repeat check
$0.004 · fact check $1.24 · revision $0.51 · copy editor $0.51. Plus the first run's cleanup $0.13 and ~$1 of probes.
Arm B's own spend $3.25.

## 4. The author's verdict

The author read both essays and **"strongly preferred A"**: "much more engaging and resonant. But the biggest reason I
preferred it was that its explanations were much more clear to me." (I had called B the clearer, by length and
density; wrong: A sets each point up, quotes in full, then shows the move; B front-loads claims and compresses the
evidence into lists and labels.) **Decision: keep things as they are.** Argon stays the writer; Neon is used only as
the Opus-refusal fallback.
