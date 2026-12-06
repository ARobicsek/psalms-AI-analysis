# Session 420: a cold-read critic for the GLM-5.4 essay (Ps 81)

**Why.** The author's read of S419: Argon best, Carbon close but expensive, Sol poor, and GLM-5.4 "pretty good"
with two weaknesses: LLM-style superlatives and ideas not always clearly explained. They asked for an editing pass
on GLM's essay, and chose (2026-12-05):
- a critic reading COLD, with only the psalm and the essay (no dossier, no writer reasoning);
- each superlative taken as a chance to ask "what would a stronger writer do here?";
- clarity judged by what a naive reader would make of a passage ("I'd always rather use more words if that will
  cause it to lay out the argument better");
- three critics: GLM-5.4, Opus 5.5 (effort xhigh), Gemini 4 Carbon (thinking high).

**Method** (round 1's script, `run_critic_arm.py`, was deleted at the author's request at the end of the session; its outputs stay in `critic-*/` and its shared helpers now live in `run_helper_arm.py`): the critic reads S419's GLM draft (with the `superlatives.py` hits listed),
then GLM edits in the SAME conversation as its S419 essay call (the prompt rebuilt by production code and checked
byte-for-byte against S419's; reasoning sent back), then the production fact check and GLM's own revision
(S419 `finish_arm` pieces). In S419 GLM had no edit turn at all (2,084 words, under the 2,800 trigger).

## Results

| Critic | Notes (words) | Essay words (S419 2,084) | Fact check | Critic | Edit | Check + revision | Total |
|---|---|---|---|---|---|---|---|
| GLM-5.4 | 3,642 | 3,088 | 59 claims, 6 contradicted | $0.06 | $0.40 | $0.26 | **$0.72** |
| Opus 5.5 | 7,630 | 3,291 | 58, 9 | $1.20 | $0.41 | $0.24 | **$1.86** |
| Carbon | 6,723 | 2,891 | 51, 8 | $1.01 | $0.13 | $0.21 | **$1.34** |

Word counts are of the revised essay. The superlative detector's 5 hits fell to 1, 2 and 0.
- Opus and Carbon critics are NOT cheap: 58K and 49K output tokens (mostly thinking). GLM's is 6¢.
- GLM's edit turn read 252K tokens; Z.ai's cache hit only on the Carbon arm (run last), $0.13 vs $0.40.
- The Opus critic caught real errors no one else did (the five-imperatives count includes a lyre verb that is
  not there; שׁוּכְמוֹ misspelled; the essay's translations contradict the printed ones; v. 17's tense).
- Carbon's edit added "the people ... are also, as verse 10 will reveal, bowing to other gods" (v. 10 is a
  prohibition); the fact check did not flag it.

PDF: `Documents/Psalm study guide/Psalm 81 - GLM essay with cold-read critics.pdf` (S419 essay, the three edits,
the three critiques as an appendix); `render_pdf.py`. **Verdict:** all three edited essays WORSE than the original. The Opus and GLM critiques "overly pedantic and detail oriented", without "great taste"; Carbon's read good, but its edit "too long, too careful (e.g. 'But two clarifications will keep the argument honest.'), kind of losing the thread".

## Round 2 (the author: round 1's essays "all worse"; Opus/GLM critiques "overly pedantic", no "great taste"; Carbon's read good but its edit "too long, too careful ... losing the thread")

`run_helper_arm.py ARM`. Carbon as a HELPER (an educated lay reader who reads Hebrew, asking what the psalm is
about, what makes it interesting, what they had never seen; tics and mic drops; flow and arc; no minutiae; not
bulletproofing; notes ≤ ~1,000 words). Both edit turns ask for ~3 `####` section titles (steps of the argument,
not runs of verses), keep length near the draft's, and forbid caveats / defending the argument.

| Arm | Notes | Essay words | Fact check | Total |
|---|---|---|---|---|
| `sections` (titles only, no notes) | none | 2,149 | 43 claims, 7 contradicted | **$0.58** |
| `helper` (Carbon notes + titles) | 1,125 words, $0.25 | 1,848 | 37, 6 | **$0.79** |

- `sections` changed little but the titles (as asked); every tic survives.
- `helper`: the tics mostly gone ("Little wonder" and two "exactly" survive); the Deut 31 witness-song idea moved
  up to v. 6's "testimony"; the Deut 32–33 links, the Greek "winepresses" and the Syriac dropped (notes
  material); the endings land on the scene rather than a one-liner.
- Checker variance: S419's check corrected "לוּ in verse 14 (past mending)" (Rashi: עֲדַיִן, "still"); round 2's
  checks extracted only "the particles occur in those verses", so the claim survives in both essays.

PDF: `Documents/Psalm study guide/Psalm 81 - GLM essay, sections and helper.pdf` (`render_pdf.py round2`).

## Round 3 (the author: round 2 "MUCH improved"; left: "First, the shape, once." and a flat thesis sentence)

`run_helper_arm.py helper3`: round 2 plus (1) a $0 instruction-echo check (`echo_list`: 4-word runs shared with
the essay instructions, plus `ECHO_PATTERNS`), listed for the helper as "the brief's words"; on the S419 draft it
finds exactly "This essay argues", "First, the shape, once." and "What, finally, does this poem do to its hearer?"
(the instructions' own question 1); (2) "Missed chances": at most three important sentences that fall flat, no
line editing (the author: "just big awkward misses").

| Arm | Notes | Essay words | Fact check | Total |
|---|---|---|---|---|
| `helper3` | 1,242 words, $0.73 (Carbon's thinking varies: round 2 was $0.25) | 1,870 | 32 claims, 3 contradicted | **$0.98** |

- All three echoes gone ("The shape is easily told."). The thesis now runs through the mouth: הַרְנִינוּ →
  הַרְחֶב־פִּיךָ → honey (the helper pointed to the essay's own para. 9).
- Survivors: "Everything strange in the poem serves that journey", two "exactly", "the poem's most startling
  sentence" (the superlative swapped, not removed), "is not a contradiction. It is Deuteronomy's own design".
- "לוּ in verse 14, no longer within reach": the S419-corrected claim (Rashi: "still"), reworded, again unflagged.
- The GLM edit turn hit Z.ai's cache this time ($0.10).

PDF: `Documents/Psalm study guide/Psalm 81 - GLM essay, helper round 3.pdf` (`render_pdf.py round3`).

**Verdict (rounds 2–3):** round 2 "MUCH improved"; round 3 fixed the two misses the author named. Next (S421): GLM-5.4
writer + Carbon helper (the `helper3` recipe) on Ps 89, against the production Argon Ps 89 essay.

## Files

- `run_helper_arm.py ARM [notes|edit|finish|all]`: arms `sections`, `helper`, `helper3` (the recipe to carry
  forward). Hard-wired to Ps 81 and to S419's GLM conversation (`glm_history`); Ps 89 needs a GLM essay call first.
- `render_pdf.py [round2|round3]`: the reading PDFs (no argument = round 1's).
- Outputs: `critic-glm/`, `critic-opus/`, `critic-carbon/` (round 1), `sections/`, `helper/`, `helper3/`; logs `*.log`.
