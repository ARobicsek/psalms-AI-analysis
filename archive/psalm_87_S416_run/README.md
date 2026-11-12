# Psalm 87 — Session 416 run

Command: `python scripts/run_enhanced_pipeline.py 87` (all defaults: Gemini 4 Argon writer + revision, Opus 5.5 SD and macro,
fact check on). Exit 0, 08:38–10:03. Guide: `output/psalm_87/`, copied to `Documents/Psalm study guide/Psalm 87.docx`
(+ PDF, 15 pp). Log: `run.log` here (local only). One code change after the run (the Rashi pin, below).

## Cost: $5.95

| stage | cost |
|---|---|
| deep research cleanup (Sonnet 5.5, pre-flight, one pass) | $0.098 |
| macro analysis (Opus 5.5) | $0.180 |
| echoes v3 | $0.899 |
| micro analysis + research bundle | $1.261 |
| synthesis discovery (Opus 5.5; 453 s, 45.6K out) | $1.518 |
| writer (Argon: essay $0.35, edit $0.10, verses $0.21) | $0.658 |
| citation verification (8 candidates, GPT-5.1 kept 0) | $0.060 |
| echo repeat check (STEP 5a⅝) | $0.003 |
| fact check (flex) | $0.529 |
| writer revision (Argon) | $0.299 |
| copy editor (gpt-5.4) | $0.442 |

A 7-verse psalm: the cheapest full run since the Argon writer (Ps 86 $7.94).

## The S415 watch items

- **Quote stripper**: no `Stripped N redundant quote pair(s)` line (N = 0; the line logs only when N > 0). Straight
  quotes: 372 in `psalm_087_revised.md`, 372 in `psalm_087_copy_edited.md`. No glossed-word list (`X, "a"; Y, "b"`) in
  this guide to spot-check.
- **Split divine name**: one U+2011 in the guide, inside the essay's opening quotation of 86:9
  (`… לְפָנֶיךָ אֲדֹ‑נָי, וִיכַבְּדוּ לִשְׁמֶךָ.`); the DOCX lifts it as ONE Hebrew paragraph, with its end mark.

## What else happened

- **Rashi pin fell back again**: `pinned he version 'Vocalized Edition' … unavailable … using 'Sefaria Vocalized Edition'`.
  S413 re-pinned FROM "Sefaria vocalized edition" TO "Vocalized Edition"; Sefaria has renamed it again (casing differs
  from the pre-S413 title too). Harmless (the default is the same text), but the pin was chasing renames.
  **FIXED after the run** (the author: "make the fix you suggested"): Sefaria matches version titles exactly (case
  included; tested live) and accepts several in one request, returning those that exist. `commentary_librarian`
  pins Rashi to "Sefaria Vocalized Edition" and sends `HEBREW_TITLE_ALIASES["Rashi"]` ("Vocalized Edition", "Sefaria
  vocalized edition") in the SAME request; the pinned title wins if several come back; a title absent under every
  name still falls back with the WARNING. Live: Ps 87 and Ps 29 fetch with no warning, one request, text identical to
  the cache (Ps 29's cache is under the pre-S413 title: all three names are the same text). Tests +3, **597 pass**.
- **Echoes**: $0.90; 30 entries (far 6, literature 15, beyond 9); 1 dropped as already used (Joyce, *The Dead*, Ps 62).
  ~30 min, with OpenAI flex 429s ("Flex processing is temporarily unavailable"), absorbed by the S397 retry/fallback.
- **Bundle 204,566 chars** (Ps 86 304K); SD dossier head 235K; writer inputs 270K. No trimming.
- **Essay** 2,826 → **2,618 words** after the edit turn, long sentences 16% → 3%. Three sections (bedrock and threshold;
  the enemy roster becomes a birth register; the ledger breaks into song), arguing one point: no one in the psalm walks
  to Zion; belonging is a birth God registers. Uses Ps 83's enemy list and Ps 48's labour pangs; Amichai's *Jerusalem*.
- **Gemini verse-call cache HIT** (read 124K; $0.21). Three hits running since Ps 84's miss.
- **Repeat check**: 16 works in the guide, 0 already used elsewhere.
- **Fact check**: 150 claims, **17 contradicted (11.3/100)**, 11 unverifiable; $0.53. Commentators (Ibn Ezra's second
  "there" points back to Zion; Radak's second explanation; a Balaam quotation present only in the English rendering of
  Radak; Tanchuma Buber vs standard recension); absolutes (all five nations "enemies" — Tyre; "no other Torah or Psalm
  writes אזכיר" — 77:12 ketiv; Ps 48 a "neighbouring" Korahite psalm); grammar in the notes (מַעְיָנַי/יֹדְעָי called
  plurals; Song 8:8's יְדֻבַּר called a participle); echo framing (Virgil's peoples "in chains", Egypt in the list; Leah
  Goldberg born in Königsberg, not Lithuania; paper sons and "recorded city births").
- **Revision**: 17/17 in 15 paragraphs; block-quote guard on 2 (P31 dropped 1 line, P41 6), prose fixes kept; citation
  re-check 0.
- **Copy editor**: 10 changes; no citation mismatches introduced.
- **Sound Patterns**: none (expected; next on Ps 90).
