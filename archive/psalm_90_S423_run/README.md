# Ps 90 run, Session 423 (2026-12-13): the first paid run of the S422 GLM + Carbon default

Command: `python scripts/run_enhanced_pipeline.py 90 --fact-check` (all defaults). Log: `run.log`.
Guide: `Documents/Psalm study guide/Psalm 90.docx` + `.pdf` (21 pp).

## Deep research
- The author's `psalm_090_deep_research.txt` held two Gemini drafts glued at line 231 (Draft A cut off
  mid-quote in section 8, then Draft B's `## TOP FINDINGS` on the same line); the check file was likewise
  two checker outputs glued at line 56. Both checks audited both drafts. Kept both drafts; split the seam
  line only (originals backed up outside the repo).
- First run STOPPED at the cleanup (exit 3): the doubled check made a longer edit list, cut off at the
  $0.20 cap. Re-ran `d.clean(90, max_cost=0.40)`: Sonnet 5.5, one pass, 26/26 edits applied, $0.22.
  Section 8 (Housman, Watts, the Bobov niggun, Potash, Shai Gaz) kept.

## Cost
Pipeline $8.65 + cleanup $0.42 (failed $0.20 + $0.22) = **$9.07**.
Macro $0.29; echoes $1.08; micro + bundle $2.15; SD $2.61; writer $1.13 (GLM $0.94, Carbon $0.19);
fact check $0.86; revision $0.13; copy editor $0.39. Bundle 393K after trimming (doubled research ~+31K).

## Watch items (NEXT_SESSION_PROMPT_session_423 §1)
- Six writer calls, all clean stops. Carbon reports 0 thinking tokens at `medium` (notes 1,296 / 1,480 words,
  over the ~1,000 cap).
- Headings: draft none; edit made 5 concrete titles. Essay ~2,480 → 1,968 words.
- "quiet": 4 in the drafts, 0 in the guide.
- Sound: Carbon did not hear the essay's ע־ב־ר/ע־ב־ד link or v. 14's shiv'im/sabbe'enu; both cut. v. 6's
  ḥolel/molel kept. The computed Sound Patterns item (90:2 -el) was chosen in GLM's thinking but never
  written: unused, not misused.
- Greek: all 8 runs Greek → *transliteration* → English.
- Hebrew originals: `_find_originals` did not fire (no Hebrew/Aramaic entry lacked its original).
- Non-Hebrew poetry in the verse notes: NONE again (Ps 87 too). Only Ives mentioned; Housman unused; Watts
  in the essay only. The handoff's lever: the verse instructions' echo target should count the notes alone.
- Fact check: 163 claims, 30 contradicted (18.4/100; Ps 87 20.5), 1 web search; all 30 revised.
- Copy editor: 16/16 edits applied; no citation mismatches.

## Verses rerun (same day): the echo target counts the notes alone
The author: "change the verse echo target to count the notes alone and re-run the verses section".
- Code: `writer_helper.S423_VERSE_ECHO_EDITS`, applied in `glm_verse_instructions` (GLM path only; the pinned
  production text is unchanged). The heading becomes ECHOES AND RESONANCES IN THE VERSE NOTES; the essay's
  echoes no longer count; and only the echoes section's three kinds count (a Bible verse, rabbinic text,
  commentator or ancient translation is not an echo). Test `test_the_glm_verse_echo_targets_count_the_notes_alone`;
  623 tests pass.
- How: the first run is kept whole in `first_run/`. The essay-call file was rebuilt into its resumable form
  (draft + edit request + edit, all from saved files; the thinking matched byte for byte). Then the pipeline
  ran from the writer (`--skip-macro --skip-micro --skip-lit-echoes --reuse-synthesis-discovery --fact-check`)
  under a guard that raised on any essay call (scratch driver, not kept). The essay was reused at $0. Log:
  `rerun_verses.log`.
- Result: the notes now quote Housman (v. 10), Amichai (v. 12), Dostoevsky (v. 15) and Shakespeare's Sonnet 60
  (v. 17), plus Ives, Adon Olam and Hamavdil. In the first run the only outside artist was Ives.
- BUT Carbon called the six far associations at the ends of the notes "detachable decorations" (Borges,
  Hutton, Pierre Janet, Pacioli, Arizona clay fingerprints, error-correcting codes), and the edit cut ALL six.
  The final has no far associations against a target of at least 3. In the first run Carbon's "bright
  tangent" also cut Dostoevsky. The helper is now the lever for far associations.
- Verse edit changed one fixed line: it restored the dagesh in v. 7's כִּי (the MT has it). A correct fix.
- Fact check 188 claims, 28 contradicted (14.9/100; first run 18.4); none on the new echoes; all 28 revised.
  Revision P40: the guard dropped 4 block-quote lines and kept the prose fix. Copy editor 7/7; it fixed the
  Prov 8:25 misquote.
- Cost of the rerun $2.11 (verses 52c: Z.ai cache cold after ~4 h; Carbon 13c; edit 18c; fact check 82c;
  revision 12c; copy editor 32c). Psalm total $10.76 + cleanup 42c = **$11.18**. Guide 20 pp.

## Carbon told to keep echoes; its read + GLM's edit rerun on the same verse draft
The author ("yikes ... tweak carbon's prompt, then use the most current version of the verse commentary BEFORE
the carbon edits, run carbon again, then GLM 5.4").
- Code: `writer_helper.S423_VERSE_HELPER_EDITS` adds a paragraph "The echoes." to Carbon's verse read, at the end
  of part 2. The echoes and far associations are wanted. Say for each whether it lit up the line; where one felt
  detachable, say what would tie it to the line; never suggest cutting one. `S423_VERSE_EDIT_EDITS` gives GLM's
  verse edit request an **Echoes** bullet: keep every one; tie a detachable one to its line; never cut one. Pin
  test extended; new test `test_the_verse_helper_and_edit_keep_the_echoes`. The essay helper is unchanged.
- How: `echo_keep_rerun.py` rebuilds the conversation from saved files (turn1 hash checked; `--check` is $0),
  then runs Carbon on the rerun's verse DRAFT and GLM's edit. Outputs in `echo_keep/`; production untouched.
  Cost 32c (Carbon 14c; GLM 18c, Z.ai cache warm: 301K read).
- Result: every echo survived (draft -> old edit -> new edit):
  Borges, Hutton, Janet, Pacioli, Arizona clay: 1 -> 0 -> 1; error-correcting code: kept as "repetition code"
  (Carbon's tic note); Housman, Amichai, Dostoevsky, Shakespeare, Ives, Mimnermus, Blake, Pindar: kept throughout.
  Carbon said most "lit up the line". For four it gave a tie-in (Borges -> בְּעֵינֶיךָ; Blake -> עֲלֻמֵנוּ, before
  the conservation image; Pacioli -> the verse's two parallel columns; Arizona clay -> v. 17), and GLM used them
  (the Arizona clay moved to v. 17).
- Length: draft 5,757 -> new edit 5,881 words (+2%; the old edit was 5,235). Carbon's notes 1,967 words
  (cap ~1,200), 0 thinking tokens reported again.
- Not yet carried into the guide: it still needs the fact check, revision, copy edit and DOCX (~$1.3).

## The echo-keep edit put into the guide (the author: "yes run and replace")
- `replay_echo_keep.py` runs the pipeline from the writer step with no model calls in the writer. The essay comes
  from the saved essay call. The verse draft is the first rerun's. Carbon's notes and GLM's edit come from
  `echo_keep/`, and the script asserts that the pipeline built the same helper prompt and edit request. Their
  32c is billed into psalm_090_cost.json here. Any other writer call raises. Log: `replay_echo_keep.log`. The
  guide it replaced is kept in `rerun1_far_cut/`.
- Fact check 180 claims, 29 contradicted (16.1/100). One on the echoes: Borges's Hladík finishes a verse DRAMA,
  not a poem; the revision fixed it ("to finish his play"). 29/29 revised, 23 paragraphs. The guard dropped
  quote lines from P29/P44 and kept the prose. Copy editor 17/17 edits; Prov 8:25 fixed.
- The final keeps every echo: Borges, Hutton, Janet, Pacioli, Arizona clay (now v. 17), the repetition code,
  Housman, Amichai, Dostoevsky, Shakespeare, Ives, Mimnermus, Blake, Pindar. One fixed line changed: v. 7's
  כִּי dagesh (correct, as before).
- Replaced `Documents/Psalm study guide/Psalm 90.docx` + `.pdf` (20 pp).
- Cost: this step $1.52 new spend (fact check 97c, copy editor 42c, revision 11c, citations 1c), plus the 32c
  billed from echo_keep. Psalm 90 total: cost file $12.60 + deep-research cleanup 42c = **$13.02**
  (first run $8.65; verses rerun $2.11; echo-keep $0.32; this step $1.52).
