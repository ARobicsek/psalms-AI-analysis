# Next session (416) — start here

Session 415 (record: `IMPLEMENTATION_LOG.md` Session 415; `archive/S415_ps86_docx_fixes/README.md`) fixed three
DOCX-side defects the author found in the Ps 86 guide, at $0:

- the lifter split a quotation at the divine-name hyphen (U+2011): now part of the word;
- a translation ending in a nested quote (`…'House of Jacob.'"`) left the Hebrew with no end mark: fixed;
- the copy editor's quote stripper paired a closing quote with the next opening one and deleted both, unreported.

Ps 86 was repaired, re-rendered and copied to Documents. **The same quote damage sits in 123 places in 31 other
guides (Pss 27, 29, 54–86); the author chose NOT to repair them** — do not re-offer. Any future re-render of those
psalms keeps the damage (it is in their markdown); `archive/S415_ps86_docx_fixes/repair_quotes.py N --write` fixes
one psalm if the author ever asks.

## Watch on the next run (Ps 87)

- The copy editor's log line `Stripped N redundant quote pair(s)`: N should drop (closing+opening pairs no longer
  count). Spot-check any glossed-word list (`X, "a"; Y, "b"`) in the copy-edited guide keeps its quotes.
- Lifted quotations containing אֲדֹ‑נָי print as one block.

## Then: the 415 prompt, carried whole

Everything in `docs/plans/NEXT_SESSION_PROMPT_session_415.md` still stands (the author's read of the Ps 39 SI guide;
the Brahms repeat exemption and `run_si_pipeline.py`, offered not built; the watch items; then the 414 prompt
carried whole, with Ps 87 next).
