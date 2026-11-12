# Next session (417) — start here

Session 416 (record: `IMPLEMENTATION_LOG.md` Session 416; `archive/psalm_87_S416_run/README.md`) ran **Ps 87** on all
defaults ($5.95, exit 0) into `Documents/Psalm study guide/Psalm 87.docx` (+ PDF, 15 pp), then fixed Rashi's pin:

- The S415 fixes held on a live run: the copy editor stripped 0 quote pairs (372 quotes before and after); the one
  split divine name (the essay's quotation of 86:9) lifts as one Hebrew paragraph with its end mark.
- Fact check 17/150 contradicted (11.3/100), revision 17/17; essay 2,618 words after the edit turn, one argument in
  three sections.
- **Rashi**: Sefaria renamed the Hebrew a second time ("Sefaria Vocalized Edition"). The pin now sends
  `HEBREW_TITLE_ALIASES` in the same request, so a rename between known names no longer warns. If the WARNING fires
  again under a NEW title: check the text is byte-identical (compare with `data/sefaria_cache/commentary/Rashi/`) before
  adding it as an alias; a different edition must keep falling back loudly.

## 1. Ask the author

- Their read of the Ps 87 guide.

## 2. Watch on the next run (Ps 88)

- No Rashi fallback WARNING in the log.
- Echoes took ~30 min on Ps 87 under OpenAI flex 429s ("Flex processing is temporarily unavailable"); the fallback
  absorbed them. If it gets much slower, look at the luna locator's retry/fallback timing.

## 3. Carried whole: the 416 prompt

Everything in `docs/plans/NEXT_SESSION_PROMPT_session_416.md` still stands except its Ps 87 watch items (done above):
the S415 quote damage in 31 older guides is NOT to be repaired or re-offered; then the 415 prompt carried whole (the
author's read of the Ps 39 SI guide; the Brahms repeat exemption and `run_si_pipeline.py`, offered not built), and the
414 prompt behind it (Sound Patterns first appears on Ps 90; the author's read of Pss 83, 85, 86; the citation
checker's pairing, the methods-page re-render of Pss 29, 81, 82, the `--skip-micro` deep-research gap; the watch items,
including the Argon price row after 2026-11-30).
