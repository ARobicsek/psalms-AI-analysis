# Implementation Log

This file contains detailed session history for sessions 300 and later.

**Archived Sessions**:
- Sessions 1-149: [IMPLEMENTATION_LOG_sessions_1-149_2025-12-04.md](../archive/documentation_cleanup/IMPLEMENTATION_LOG_sessions_1-149_2025-12-04.md)
- Sessions 150-199: [IMPLEMENTATION_LOG_sessions_150-199_2026-01-12.md](../archive/documentation_cleanup/IMPLEMENTATION_LOG_sessions_150-199_2026-01-12.md)
- Sessions 241-299: [IMPLEMENTATION_LOG_sessions_241-299_2026-03-18.md](../archive/documentation_cleanup/IMPLEMENTATION_LOG_sessions_241-299_2026-03-18.md)

---

## Session 425 (2026-12-23 to 12-24): Ps 91, the first full run with the verse diagrams; four errors fixed by hand ($7.99)

Detail: `archive/psalm_91_S425_run/README.md`. No code changed.
- **The ask**: "please run ps 91 through our pipeline and supervise." While the author was away: an email at the end with the PDF.
- **Deep research**: the first Gemini report had no web search and was replaced; the second held two drafts glued together. With the author's OK they were merged into one report (every line checked against the paste). The cleanup then cost $0.086, 10/10 edits.
- **Run**: all defaults, 82 minutes, exit 0, $7.99. Fact check 185 claims, 12 contradicted (6.5 per 100; Ps 87 20.5, Ps 90 14.9–18.4), all fixed. Copy editor 11/11.
- **STEP 5e, first time inside a full run**: 8 usable, 2 sent back, 10 in the guide; no diagram text in any draft. **S423 echo edits**: non-Hebrew poetry in the notes, four far associations kept. **`_find_originals`** fired in a full run for the first time and found its one original.
- **Reading the guide found four errors no check caught**: the essay contradicted the liturgy section (which rites say the whole psalm at bedtime); the v. 4 note contradicted the v. 8 note ("the poem's one word that appears nowhere else"); "four centuries" for more than seven; Dante "living under that rule". The last two had been marked unverifiable and left. The author: "go ahead, and save over the current copies". Fixed in the three markdown files, the diagram hash updated, DOCX and PDF rebuilt at $0; a paragraph comparison shows only those edits.
- **Offered in the handoff, not built**: a check of the guide against itself; unverifiable claims to the writer's revision.
- 665 tests passed before the run.

---

## Session 424 (2026-12-22): diagrams of the connections between verses, a separate last step (~$3.40)

**Read the last part first.** The design of the first two parts (the writer places the diagrams) was built, tried and removed on 12-23.
**The ask.** Connections between verses (shared words, new order, changed words) "when written out in narrative form are sometimes hard to follow"; example, the Ps 89 notes on vv. 40 and 41–42. Two prototype rounds in `archive/verse_diagrams_prototype/`. Round 1: trimmed verses, unexplained colors, red on shared words. Round 2, after the author's rules (whole verses; easy colors = shared; one other color = important differences): "I like this! and we can leave out the connecting lines ... I print in color so color is OK ... please build efficiently and accurately into the pipeline."

**How it runs.**
1. `forest_writer.S424_DIAGRAM_EDITS` teaches the format in the essay instructions (one worked example, Ps 132:18 / 89:40 / 89:46) and points to it from the verse instructions. (First version: at most one in a note, English under the Hebrew. Changed the same day, below.)
2. Carbon's cold read sees the diagram as plain text (`for_reader`). The edit requests ask GLM to return each block unchanged and to cut prose that walks through the same words (`keep_note`), and list any diagram that would be dropped, with the reason and the verse's text (`fix_note`).
3. `verse_diagrams.extract` (after `fw.assemble`) checks each block against `tanakh.db`: references, no missing or invented word, quoted whole or to a clause end (by the accents). The pointed Hebrew comes from the database. `settle_marks` removes a color with no partner in another verse and red on a shared word. Good ones go to `psalm_NNN_diagrams.json`; the text keeps `[[Diagram N ...]]`; bad ones are dropped and logged (`diagrams` in `writer_calls.json`).
4. The writer revision and the copy editor cannot change the placeholder line. `DocumentGenerator._draw_diagrams` draws the tables last.

**Trial** (`archive/psalm_90_S424_diagram_trial/`, $0.89: draft 55c, Carbon 14c, edit 21c). GLM wrote one diagram, Exod 34:7 against Ps 90:16, and the edit kept it. The check dropped it wrongly: GLM had added an "and" to the first word, and the section finder then started too early in a long verse. Fixed with a best-fit alignment (`_find_section`); an "and" the verse lacks also comes out of the English. GLM's thinking read "at most one in a note" as one for the whole guide, so the wording was changed.

**Free check**: `archive/verse_diagrams_prototype/production_check.py OUT_DIR` runs the six Ps 89 samples through extract, DOCX and PDF (all six used).

**Second round, the same day.** The author: "REMOVE the restriction on >1 diagram per note. I'm fine with as many as we need. also let's try removing the english translation in the diagram since the translation is shown above in the verse note", and a rerun of GLM's verse notes.
- The limit is gone (notes and essay). A diagram is now one running Hebrew line a verse, reference beside it; a `= English` gloss written from habit is ignored. The version with English: `archive/verse_diagrams_prototype/verse_diagrams_with_english.py`.
- Run 2 (57c): **no diagrams**; GLM's thinking never mentions them, though its v. 7 note compares Ps 78:33 word by word. Fix: `offers` / `offer_note` ($0) list, in the verse edit request, every cited verse that shares two or more words (by dictionary form) with a verse of the psalm, and every word the note follows through three verses. On the old Ps 89 guide it finds all of the author's own examples.
- Edit rerun (19c): 2 written, 1 used. GLM's thinking dropped a Prov 8:25 diagram because it could not be sure of the Hebrew ("Let me not risk a wrong quote"); the Exod 34:7 block stopped inside a clause and was refused; the English of Ps 78:33 was cut. Fixes: the list carries each verse's Hebrew; a quotation is carried to its clause's end by code; the request says to keep the English of each compared verse just before the diagram.
- Edit rerun (57c, the cache had expired or the prefix changed): **3 written, 3 used**, English kept for all. Then one more instruction line, not yet run: mark a shared word both times when a verse has it twice (Exod 34:7 "children").
- 659 tests pass. The trial PDF: `Documents/Psalm study guide/Psalm 90 - verse diagrams trial.pdf` (finished essay + the new notes; no fact check, revision or copy edit). The trial's notes are a full rewrite (5 of ~200 sentences the same) and misquote Prov 8:25.
- 2026-12-23: the author kept the checked Ps 90 guide and asked for two of the diagrams in it (v. 11: Jonah 3:9 / 90:11 / 90:13; v. 16: Exod 34:7 / 90:16), $0; no prose changed; the earlier files are in `archive/psalm_90_S424_before_diagrams/`. It is the first production guide with diagrams.

**Third round, 2026-12-23: out of the writer.** The author: "is there any reason to believe that the new diagram instructions will cause the writer to behave differently in it's WRITING of essay or verse notes?" Yes: the same Ps 90 draft edited with the diagram list gave a v. 13 note that repeated the v. 11 note and lost two points, and the essay had never been tested with the instructions. The author agreed to make diagrams a separate last step.
- **Removed** from `forest_writer`, `master_editor`, `writer_helper` (its S423 edits kept), `writer_revision`, `copy_editor`; backup `archive/verse_diagrams_prototype/diagrams_inside_the_writer.patch`. A test forbids diagrams in those files.
- **Built**: `src/agents/diagram_placer.py` (STEP 5e, after 5c/5d, before the DOCX). GLM reads the finished essay and notes, prose paragraphs numbered, plus the `offers` list (the essay included now), and returns blocks with `after: P12`. Checks: the block (as before), and that each verse is cited in that note or in the essay (a chapter named without a verse is enough; a note's neighbor verses are allowed). Refused ones go back once with the reason. `place` inserts lines only and raises if taking them out does not give back the text. Saved with a hash of the text: a resumed run puts them back at $0. A failure or a missing key: the guide is printed without diagrams. Methods-page line "Verse Diagrams". Standalone `scripts/run_diagrams.py`.
- **Paid tests in side folders** ($1.17): effort `high` $0.37 (Ps 90, 8 diagrams) and $0.42 (Ps 85, 13), up to 9 minutes, 53–58K tokens of thinking; effort `low` $0.18 (9) and $0.20 (15), up to 3.6 minutes, nearly all the same comparisons. `low` is the setting. `low` wrote "title | label" into titles: cut by code, wording fixed. Pages looked at.
- The stored Ps 90 guide keeps its two diagrams (its `copy_edited.md` is back to the text before them; the DOCX comes out the same). 665 tests pass; the Ps 89 check still draws 6 of 6.

**Watch on the next guide**: the number of diagrams (Ps 85 got 15 in 18 pages; a few follow one single word through three or four verses), and the `[diagrams]` log lines.

---

## Session 423 (2026-12-13): Ps 90 on the GLM + Carbon default; echoes in the verse notes ($13.02)

Written in Session 424 from the run's record, `archive/psalm_90_S423_run/README.md`, which has the detail.
- **Ps 90** ran on all defaults ($8.65 + deep-research cleanup $0.42). The first run stopped at the cleanup: the research and check files each held two Gemini outputs glued together, and the longer edit list hit the $0.20 cap. S422 changes held: no headings in the draft, "quiet" 4 → 0, unheard sound claims cut, Greek transliterated. 30 of 163 claims contradicted, all revised.
- **Echo target**: no non-Hebrew poetry in the verse notes, as on Ps 87. The author: "change the verse echo target to count the notes alone and re-run the verses section". `writer_helper.S423_VERSE_ECHO_EDITS`, GLM path only. The rerun ($2.11) quoted Housman, Amichai, Dostoevsky and Shakespeare's Sonnet 60.
- **Far associations**: Carbon called six of them "detachable decorations" and GLM's edit cut all six (the author: "yikes"). `S423_VERSE_HELPER_EDITS` and `S423_VERSE_EDIT_EDITS`: they are wanted; tie a loose one to its line; never cut one. Carbon and the edit were rerun on the same draft ($0.32) and every echo survived; the author had it put into the guide ($1.52).
- Two new tests; the S422 pin test covers the new edits.

---

## Session 422 (2026-12-07): GLM-5.4 + the Carbon cold reader becomes the default writer; the author's Ps 87 notes fixed in the GLM path; a second search for Hebrew poem originals; new Gemini deep-research skills (~$0.01)

**The ask.** The author's notes on the S421 Ps 87 GLM guide: "the final product was good. let's switch over our production orchestration to the one we used for generating ps 87." Then: flag "quietly" (an LLM tic); is the lack of non-Hebrew poetry in the verse notes a coincidence; show Greek as Argon did (Greek, italic transliteration, English); discuss only real rhymes; the headings were "flat, inelegant, leaden", and the writer "obsesses" over their number (the author does not care if there are 2 or 5, only that they divide where the argument does); the thinking repeats itself; why is the Hebrew missing for poems the thinking mentions; and did our deep research find Gemini's list of works quoting כָּל־מַעְיָנַי בָּךְ (87:7). Second message: "let's fix the retrieval AND allow quotes from Hebrew poems even if we only have English"; edit the two Gemini skills (psalm-data-checker, psalm-research-v2) and save them as txt files to re-upload; "please don't extend the sefaria search. I generally don't want Kook-like sources/kabbalah."

**Default writer** (`scripts/run_enhanced_pipeline.py`). The function default and the CLI fallback are `glm-5.4` (`--writer-prompt v4` still falls back to `claude-opus-5-5`). A glm-* model without `ZAI_API_KEY` is a `parser.error`, before anything is spent. Choosing `gemini-4-argon` on or after 2026-12-15 warns (it redirects to Carbon then); it stays selectable. `tests/test_forest_writer.py::test_the_default_writer_is_glm_5_4` (renamed) pins both and the key check.

**The author's notes, in the GLM path** (`src/agents/writer_helper.py`). The approved texts were renamed `ESSAY_HELPER_PROMPT_S421`, `ESSAY_EDIT_REQUEST_S421`, `VERSE_HELPER_PROMPT_S421`, `VERSE_EDIT_REQUEST_S421` (still pinned byte for byte to the Ps 89 files); the live texts are `_apply(X_S421, S422_..._EDITS)`, and a test pins live = approved + edits.
- **"quietly"**: the final Ps 87 guide had five (quietly ×3, "a quiet interpretation", "a quieter shock"). A tic bullet in both helper prompts and a $0 list (`TIC_PATTERNS`, `tic_rows`) handed to Carbon.
- **Sound**: of Ps 87's four sound claims only tsiy-YŌN / ʿel-YŌN was real ("nearly rhymes", "share their final letter", כבד/דבר "share two letters in reverse order"); Ps 87 had no Sound Patterns section, so all four were GLM's own. Three layers: `SOUND_RULE` in the GLM essay and verse instructions (a true rhyme, a repeated word or root, a pun the meaning needs, or a Sound Patterns item; never shared letters or near-rhymes); `sound_list` ($0) gives Carbon every sound claim, which it says aloud and reports what it did not hear; both edit requests cut every sound claim the helper did not hear.
- **Headings**: the count fixation came from two rules that disagreed ("at most three headings" in the essay instructions, "about three sections" in the edit request); the essay thinking raised the count four times. Now the GLM draft has no headings (`_HEADINGS_GLM`), the essay helper has a new part "## 5. Where it turns" (Keep is now part 6; "five parts" → "six parts"), and the edit divides where the argument turns, with no number and "do not deliberate over it"; titles are a few plain, concrete words, best from the poem's own words or images, not a slogan, paradox or abstract summary (Ps 87's: "A register in which no one moves", "The ledger turned upside down", "Springs, not deeds").
- **Greek**: the S403 rule was there; GLM followed it for ἀρχόντων and skipped it for Μήτηρ Σιὼν ἐρεῖ ἄνθρωπος. `greek_without_roman()` lists any Greek run not followed by `(*…*)` at the end of both edit requests (`essay_edit_request(notes, draft)`, `verse_edit_request(notes, draft)`; `MasterEditor._call_forest_writer` passes the drafts).
- New `glm_verse_instructions()` (the verse instructions get the sound rule and the Hebrew-poem line).

**Looked into, not changed.** The thinking: the essay plan is written out about three times before drafting and again for the edit; part of it was the heading count (gone); the rest is cents on GLM. Non-Hebrew poetry in the verse notes: partly real. The dossier offered ten (Virgil, Cavafy, Hughes, Shakespeare…), but the echo target counts the whole guide, so the thinking counted six including the essay's two, called that fine, and chose rabbinic, Hebrew and science items; it also dropped Goldberg's "Oren" for want of its Hebrew. One psalm is not enough: watch Ps 90.

**Missing Hebrew** (`src/agents/echoes_v3.py`). Over the Pss 77–89 dossiers, 23 of 68 Hebrew/Aramaic/Yiddish literature entries had no original: ~10 pages refused us (403: chabad.org, opensiddur, piyut.org.il, lyricstranslate, hebrewsongs; not circumvented), ~10 entries had no original URL at all, ~5 quotes were not found on the page. GLM then drops the poem (Hebrew sources need their Hebrew), where Argon had quoted it in English. Fixes:
- `sefaria_api_url` / `sefaria_lines`: a Sefaria text or sheet URL (voices.sefaria.org included) is read through the API (`/api/v3/texts/<ref>?version=hebrew&version=english`, `/api/sheets/<id>`), Hebrew first; the site renders with JavaScript, so the HTML had almost nothing.
- `WIKIMEDIA_UA`: wikisource / wikipedia / wikiquote return 429 to our browser-like UA and serve an honest one.
- `RETRIEVE_LIT_PROMPT`: for Hebrew, Aramaic and Yiddish, look first at Sefaria, Ben-Yehuda, he.wikisource, daat.ac.il; the refusing sites are named as useless; a PDF that prints the text is acceptable when no HTML page does.
- `needs_hebrew_original` + `EchoesV3Agent._find_originals`: `usable()` counts `translation_only` as usable, so the general retry never asked for the original. Now every Hebrew/Aramaic entry without its original (Yiddish excluded: English only, S403) gets one "ORIGINAL ONLY" locate with the translation's span and the URLs that failed; only a found original is merged (the translation is kept; `original_found_on_retry`), and the status is recomputed. Runs after the generic retry in `run_for_writer` and at the end of the retry/alternates step in `_finish`.
- **Live test, Ps 87, $0.012**: both missing originals found and cut: Goldberg's "Oren" from levana.org.il, Ketubot 75a from he.wikisource. The Sefaria API read Ketubot 75a.
- Still missing → the dossier note reads "*(The original could not be retrieved: quote the translation alone.)*" and the GLM instructions say so (`HEBREW_POEM_NO_ORIGINAL`: never leave a good poem out for want of its original). The author's exception to the always-Hebrew rule; memory `divine-names-and-hebrew-quotes` updated.

**Gemini's 87:7 list.** We had none of it: the deep-research prompt left literary material to the echoes step, which proposes from memory and never searches who quoted a phrase word for word, and the Sefaria reception section follows links within the author's S391 scope (no Jewish Thought, no Kabbalah). Sefaria's full-text search confirms Rav Kook's *Shemonah Kevatzim* 8:46 (Gemini's quote matches) and also finds Likutei Moharan 49, Rabbeinu Bahya on Deut 11:12, Ibn Gabbai; Perek Shirah we already had through the liturgy. The Hassine piyyut and the Sharon Maor song were not confirmed (the "Hassine" text reads like a cento of 101:1 and 132:1). **The author: do not widen the Sefaria search; no Kook-like or kabbalistic sources** (memory `reception-source-scope`).

**Gemini skills** (`docs/prompts_reference/gemini_skills/`, upload-ready txt with frontmatter; `deep_research_prompt.md` synced):
- `psalm-research-v2.txt`: the literary-echoes line says the echoes step does not find poems and songs that quote the psalm's words; new **item 8**, poems and songs that QUOTE the psalm (searched in Hebrew for its quotable phrases: piyyut, Andalusian and modern Hebrew verse, Yiddish, niggunim, Israeli and Jewish songs, then famous hymns in other languages), each with the quoted lines in the original + English copied from a page [seen] with its URL, else left out; kabbalistic / mystical-philosophical prose (the Zohar, Rav Kook) and Talmud/midrash excluded. FORMAT: an item-8 quotation is always [seen].
- `psalm-data-checker.txt`: the author's live text lacked "with the correction for every WRONG item" (the repo copy had it; the cleaner needs it): restored. New paragraph: a poem or song is CONFIRMED only with its lines quoted from a page with the URL; no page prints it, or the words differ → WRONG with "no page prints this text: delete the item" (so an unverifiable lyric is deleted by the cleaner rather than kept as [unconfirmed]).

**Tests**: `tests/test_writer_helper.py` (pins on the `_S421` constants; live = approved + edits; no headings in the draft + the sound rule; the quiet/sound checks catch the Ps 87 cases; Greek goes to the edit turn; `test_the_glm_essay_asks_for_2200_to_2600_words` reverses all four GLM changes), `tests/test_echoes_v3.py` (Sefaria URL mapping, `sefaria_lines`, `needs_hebrew_original` + prompt sites, `_find_originals` merge, English-alone rule + dossier note). **622 tests pass.** Trap hit again: Python strings with `\\n` written through a Bash heredoc arrived as real newlines and broke `test_writer_helper.py`; fixed with the Edit tool.

**Not yet run**: none of the S422 writer changes has had a paid GLM run; Ps 90 is the first (and the first psalm researched with the new skills, once the author re-uploads them).

**Cost**: ~$0.01 (the Ps 87 original-only search).

---

## Session 421 (2026-12-05 to 2026-12-07): the GLM-5.4 + Carbon-helper recipe on Ps 89's essay; the author chose it going forward; built into `src/` behind `--master-editor-model glm-5.4`; first full guide on it (Ps 87) (~$5.10)

**The ask.** "continue to the next phase of our GLM-carbon testing with the essay on ps 89". Then, after reading it: "this was quite good. let's plan to use this set of models and this workflow moving forward. pls make sure this orchestration is correctly captured in the methods section of the outpt. now let's do the liturgical section and the verses. let's do ps 87. as with the essay, let's do a GLM pass followed by carbon helping." Later: "I'd like the new carbon helper to also look for flat senteces in the liturgy and verse notes", and "can we get carbon to think less to reduce cost and time?"

**Ps 89 essay** (`archive/psalm_89_S421_glm_helper/README.md`; S420 `helper3` recipe; a thin driver repoints the S419/S420 scripts' `PSALM`). GLM essay 2,451 words ($0.55, 352K tokens in). Carbon notes 1,285 words ($0.28). GLM edit 2,451 → 2,145 words, with a cache hit ($0.14). Fact check 45 claims, 2 contradicted (4.4/100; "four words" → three; the kinah "amended the singing"). Revision $0.01. **$1.33 in all.** The draft repeated the Ps 81 tic word for word ("First, the shape, because everything depends on its proportions"); the edit fixed it, "most astonishing restraint", the "Psalm 45" slip, and all three missed chances (perjury → mouths and lips; redistribution → servant/servants; the paraconsistency ending → sun, moon and the doubled Amen). It lost the Mishnah's reading of עִקְּבוֹת מְשִׁיחֶךָ. PDF: `Psalm 89 - Argon essay and GLM essay with Carbon helper.pdf` (Argon taken from `revised.md`, before the copy editor).

**Built (production; the default writer is still Argon).**
- `src/utils/glm_client.py`: the S419 client, which now returns usage and leaves billing to the caller, plus `chat_messages` (Anthropic-shaped forest messages → chat messages, `reasoning_content` replayed).
- `src/agents/writer_helper.py`:
  - the essay helper prompt and essay edit request, byte-identical to the approved Ps 89 texts (a test rebuilds the saved files);
  - a new verse helper prompt + verse edit request on the same principles;
  - the GLM essay length line (2,200–2,600);
  - the $0 superlative and brief-echo lists;
  - `fixed_lines` (each verse's Hebrew + translation lines, which the edit must keep).
- `MasterEditor._forest_glm` (GLM's twin of `_forest_gemini`) and `_helper_notes` (Carbon; prompt, notes and thinking saved beside the outputs). `_call_forest_writer`, GLM branch: essay → Carbon notes → edit (always) → verse call → Carbon notes → verse edit. The verse edit is kept unless it adds structure problems; a warning fires if it changed a fixed line. All GLM turns are one conversation.
- `WriterRevision._call_glm`.
- Pipeline: `--master-editor-model glm-5.4`; GLM gets the same forest-only and revision rules as Gemini; model key `writer_helper`; stage name "master writer (forest: essay + helper notes + edit; verses + helper notes + edit)".
- Methods page: `pipeline_summary.WRITER_HELPER_METHODS_LABEL`, "Cold Reader (reads the essay draft, then the liturgy and verse-commentary draft, as a lay reader would; the Master Writer edits each from its notes)", right after the Master Writer line in the DOCX and the print-ready markdown. Also a GLM appendix note and the editors' report's "Inside the writer" text.
- Tests: `tests/test_writer_helper.py` (12). **613 tests pass.**

**Ps 87 full guide** (`archive/psalm_87_S421_glm_run/README.md`). Side folder `output/_glm_ps87_S421/`, with research and synthesis discovery reused from S416; production `output/psalm_87/` unchanged. Exit 0, **$3.44**:
- writer $2.20, of which Carbon at thinking high was $1.58 (37K thinking a read, 6–8 min);
- fact check $0.61: **117 claims, 24 contradicted (20.5/100; S416 Argon 11.3/100)**, mostly commentator attributions and verse references;
- GLM revision $0.17 (24/24 handled);
- copy editor $0.40.

The essay went 2,271 → 1,992 words in 3 sections; the verse section 3,056 → 3,002, with 0 fixed lines changed. The verse edit cleared the four "The introduction took up…" openings and most flagged absolutes. The methods page checked correct. PDF: `Psalm 87 - GLM-5.4 with Carbon helper.pdf` (19 pp.).

**Changes after the run.** (1) The verse helper's part 4 is "Flat sentences and missed chances", over the liturgical section and the notes, capped at `max(3, n_verses // 4)`; the edit request names both. (2) Carbon's thinking `high` → **`medium`** (`helper_thinking_ab.py` on the two saved Ps 87 prompts). Medium cost $0.11 / $0.09 against $0.80 / $0.78, in about a minute, and its notes caught the same big things. High caught a few more tics; medium found one tension high missed. Low was no cheaper on the verse read, and thinner.

**Cost estimate given to the author.** Writer + revision on Ps 87: Argon at today's price $1.92 vs GLM + Carbon (medium) ~$1.00; whole guide ~$6.90 → ~$6.10. On Ps 89 an estimated ~$14.90 → ~$13.30. Against Carbon as writer (what Argon becomes on 12-15) the saving is larger. GLM's higher error rate may add 10–15% to the fact check on long psalms.

**Pending:** the author's read of the Ps 87 verse notes; then make `glm-5.4` the default before 2026-12-15. Nothing committed (S419–S421 all uncommitted).

---

## Session 420 (2026-12-05): the author's S419 verdict; a cold-reading Carbon helper, with GLM-5.4 editing from its notes, fixes GLM's Ps 81 essay (~$6.30)

**The ask.** The author's read of the S419 essays: "argon was best, as expected. the carbon was almost as good as argon, though was quite expensive. the sol essays were not good; poorly explained, incoherent seeming at times. a happy surprise was the glm 5.4 essay ... I wonder whether we can get it better." Its two faults: "a tendency towards LLM-style superlatives ('few psalms command more noise', 'the only question the poem leaves is who will hear')" and "not always explaining its ideas as clearly as desired"; could the editing pass do "a careful cold-read"? Record: `archive/psalm_81_S420_cold_critic/README.md`.

**Round 1: three cold critics.** The author chose a critic in a FRESH call (only the psalm and the essay), superlatives taken as "an opportunity to ask - what would a stronger writer do here?", clarity judged by "what a naive reader would make of something" ("I'd always rather use more words"), and Opus 5.5 (effort xhigh) and Carbon beside GLM as critics. Each critique fed a GLM edit turn in the SAME conversation as S419's essay call (prompt rebuilt by production code and checked byte-for-byte; reasoning sent back as `reasoning_content`; GLM-5.4's context is 1M), then the production fact check and GLM's revision. Note: in S419 GLM had had no edit turn at all (2,084 words, under the long arm's 2,800 trigger). Results: notes 3,642 / 7,630 / 6,723 words; essays 3,088 / 3,291 / 2,891 words; 6/59, 9/58, 8/51 contradicted; $0.72 / $1.86 / $1.34 (Opus and Carbon critics thought 58K and 49K tokens). The Opus critic caught real errors no one else had (a lyre verb in the "five imperatives" that is not there; שׁוּכְמוֹ; translations contradicting the printed ones; v. 17's tense). **Verdict: all three essays worse.** "I didn't like the critiques from Opus or GLM. they were overly pedantic and detail oriented, and I didn't think they displayed great taste. I did think carbon's read was good, but it still led to an essay that was too long, too careful (e.g. But two clarifications will keep the argument honest.), kind of losing the thread." The author had the critic script deleted at the close (outputs kept).

**Round 2: a helper, and section titles.** The author: Carbon only, "not call it a critic; let's make it think of itself as a helper"; call out LLM tics and "the attempted mic drops (mostly not great)"; help it "read more easily to an educated lay person (note readers DO understand Hebrew), not make it bulletproof to a professional journal editor"; flow and arc, no minutiae; reading cold with "what is this psalm about? what makes it interesting? what have I never seen in it before?"; and "ask the essay writer to divide the essay into sections with brief titles". `run_helper_arm.py`: notes in four parts (what I came away with, the thread, tics, keep), ≤ ~1,000 words; both edit turns ask for ~3 `####` titles marking steps of the argument, hold the length (~2,000–2,400) and forbid caveats and defending the argument. Arm `sections` (titles only): 2,149 words, every tic kept, $0.58. Arm `helper`: notes 1,125 words ($0.25), essay 1,848 words (side material moved out, the Deut 31 witness-song idea moved up to v. 6, endings land on the scene), 6/37 contradicted, $0.79. **"MUCH improved!!!!"**

**Round 3: the brief's words and missed chances.** Two misses left: "First, the shape, once." and a flat thesis ("rebuilds the listener from someone who makes noise into someone who hears words into someone who receives food"). Diagnosis: the first is the essay instructions' own words ("Early, let the reader see the poem's shape, in prose, once"), turned into a sentence; so is GLM's "What, finally, does this poem do to its hearer?" (the instructions' question 1), and Argon does it more quietly ("take the poem's shape in a single glance"). A cold reader cannot know. The thesis was written before the essay found its best images. Built: `echo_list` ($0; 4-word runs shared with the instructions + `ECHO_PATTERNS`), listed for the helper; and "Missed chances", at most three flat important sentences (the author: "I don't want it trying to redline every sentence - just big awkward misses"). Arm `helper3`: notes $0.73 (Carbon's thinking varies 3×), all three echoes gone, the thesis now runs through the mouth (הַרְנִינוּ → הַרְחֶב־פִּיךָ → honey), 1,870 words, 3/32 contradicted, $0.98. Left: "exactly", "Everything ... serves that journey", "the poem's most startling sentence" (a superlative swapped). The fact check missed, twice, a claim S419's check had corrected ("לוּ in verse 14, past mending"; Rashi reads "still").

**Outputs** (`Documents/Psalm study guide/`): `Psalm 81 - GLM essay with cold-read critics.pdf`, `Psalm 81 - GLM essay, sections and helper.pdf`, `Psalm 81 - GLM essay, helper round 3.pdf`. **Next (the author): GLM-5.4 with the Carbon helper on Ps 89.** No `src/` change; **601 tests pass.**

---

## Session 419 (2026-12-02 to 2026-12-05): Argon retires 2026-12-15; a Ps 81 essay-only test of Carbon, GPT-6.2 Sol and GLM-5.4 against Argon (~$6.70)

**The ask.** The author forwarded Google's email: `gemini-4-argon` is deprecated and redirects to `gemini-4-carbon` on **2026-12-15** (same $4/$20; Carbon "can spend more tokens per turn"; 65,536 sync cap). "Argon was (by far, IMHO) the best writer we've tested ... thoughts on next steps and cost implications"; then "how does carbon compare to GPT 6.2 sol?"; then "run the ESSAY writer (with editing) functions on psalm 81 using gpt 6.2 sol and carbon. just the edited essay ... track cost" and "make sure we also run the fact check and self edits"; then Sol at ~2,500 words; a reading PDF (psalm + every essay, writer in each page header); then GLM-5.4 (Z.ai) at reasoning high aiming 2,200–2,600, as a PDF with no psalm. Record: `archive/psalm_81_S419_essay_ab/README.md`.

**Method.** One prompt for all arms, built by production code on Ps 81's saved files (`MasterEditor.write_commentary`, intercepted before the writer; 364,657 + 20,572 chars), essay call + the production edit-turn rule, production `FactChecker`, then `WriterRevision` with the arm's own model (Sol: Responses API subclass; GLM: chat-completions subclass). Argon re-ran as the control. The "long" arms swap only the instructions' "1,200–2,000 words" for "2,200–2,600" and lift the edit trigger 2,400 → 2,800 (target 2,300–2,600). Nothing under `output/psalm_81/` was touched.

**Results.** Argon 2,883 → 2,547 words, 5/53 contradicted, **$1.53**. Carbon 2,552 → 2,285, 3/73, **$3.32** (3.7× Argon's essay thinking; its edit turn thought 15.7K and missed the implicit cache, $1.21 vs $0.22). Sol 1,446 (it obeys the 1,200–2,000 line; Argon overshoots and the edit brings it to ~2,500), 0/47, **$0.60**; Sol-long 2,180, 1/52, **$0.61**; Sol writes no section headings at either length, and its checker is its own family. GLM-5.4 2,084, **8/48 (16.7/100, the worst)**, **$0.62**; several slips shared with the others (v. 14 "ending on לִי", Rosh Hashanah "only vv. 4–5", Herbert "three centuries ago"); 12K reasoning tokens, no runaway thinking.

**Built (archive only, not production).** `run_essay_arm.py MODEL [long]`, `finish_arm.py ARM`, `glm_client.py` (Z.ai OpenAI-compatible endpoint, streamed, `thinking: enabled`, `reasoning_effort` high, earlier `reasoning_content` sent back unmodified), `render_packet.py`, `render_reading_pdf.py [glm]`. Price rows `gemini-4-carbon`, `gpt-6.2-sol` (aggregator prices; ≥272K long-context tier not encoded), `glm-5.4` ($1.40 / $0.26 cached / $4.40, docs.z.ai 2026-12-04) in `cost_tracker.py`, cache-read exceptions in `tests/test_prompt_caching.py`. The author's Z.ai key moved from `src/utils/temp` (deleted; never tracked) to `.env` as `ZAI_API_KEY`; the account was topped up with $10 (~62¢ used). **601 tests pass.**

**Outputs** (`Documents/Psalm study guide/`): `Psalm 81 - Essay test (Argon, Carbon, Sol).docx` (+ PDF), `... (Argon, Carbon, Sol, Sol long).docx` (+ PDF), `Psalm 81 - Four essays with the psalm.pdf`, `Psalm 81 - Essay test (GLM-5.4).pdf`. **The author's verdict is pending**; the successor decision must land before 2026-12-15.

---

## Session 418 (2026-11-26, wrap-up 2026-12-02): Ps 89 run and supervised (53 verses, no chunking needed); Argon's launch price expired ($12.99)

**The ask.** The author: "pls run and supervise ps 89"; then "the output looks fine. is there any end of session documentation/commit/push to do here?" Record: `archive/psalm_89_S418_run/README.md` (log local only).

**Run.** `python scripts/run_enhanced_pipeline.py 89`, all defaults, exit 0, **$12.99** (Ps 78, 72 v: $15.31): cleanup $0.08, macro $0.34 (Opus 5.5, no refusal; 14 sections, 20 devices, 12 questions), echoes $1.49 (62 entries; ~20 min, no flex 429s), micro + bundle $3.13 (reception 39 of 504; trimmed bundle 476,594 chars, the largest yet), SD $2.94 (Opus 5.5, in 351K / out 77K, 13 min, no refusal), Argon writer $1.24 (essay $0.63, edit $0.12, verses $0.49), citations $0.11 (0 kept), repeat check 0.8¢ (53 works, 1 repeat: the Christian Legal Fellowship coat of arms from Ps 72, cut by the copy editor), fact check $2.31 (**560 claims, 48 contradicted = 8.6/100**, the lowest Argon-era rate), revision $0.63 (48/48 in 36 paragraphs; the guard dropped repeated block quotes from P144/145/150, all three fixes landed), copy editor $0.71 (10 changes). Essay 3,283 → 3,123 (edit turn cut only 4%; Ps 88 16%) → 3,032 words: a Mozart opening (the 1775 Munich offertory on 89:2) and three `####` sections, one argument. 53 verses in 38 notes (grouped runs). `Documents/Psalm study guide/Psalm 89.docx` (+ PDF, 40 pp).

**Watch items.** (1) Micro unchunked on a long psalm: 241 chars/verse commentary (Ps 78 171), 3 of 53 verses with no figurative entry (Ps 78: 27 of 72), lexical notes shorter (247 chars vs 300–530 on short psalms): chunking not needed here. (2) Argon's 65,536 cap: the verse call used 44,254 (68%); the verse call is not chunked, so Pss 104–107 and 119 may not fit. (3) No refusal; no Rashi warning.

**Argon's price.** At the wrap-up `test_no_model_is_on_expired_introductory_pricing` failed as designed: the $2/$10 launch price ended 2026-11-30. The durable row ($4/$20, cache read $0.20) was re-checked and stands; the `INTRO_PRICING` entry is removed (`cost_tracker.py`). Neon's $3/$15 confirmed in Google's launch post. **601 tests pass.**

---

## Session 417 (2026-11-21): Ps 88 run; Opus 5.5 refused the macro call, so a refusal now falls back to Gemini 4 Neon; an Argon vs Neon writer A/B, which Argon won ($8.78 + $3.25 arm B + ~$1 probes)

**The ask.** The author: "please run and keep an eye on ps 88"; then, after the refusal, "can we try Neon high thinking as a fallback?" and "can we make this an A/B test of our current pipeline vs a pipeline using Gemini Neon (high thinking) for all the writer steps?" (scope: writer + revision); "pls have a look at the neon macro agent output"; "please print both when they are done". Record: `archive/psalm_88_S417_run/README.md` (logs local only).

**The refusal.** The first run stopped at macro: Opus 5.5 returned `stop_reason == "refusal"` after 20 s, no text, `stop_details`/`diagnostics` null. Probes (`probe_macro.py`, `probe_refusal_parts.py`): the full macro prompt refused 3 of 3 on Ps 88, after 1.3K–3.4K tokens of thinking; Ps 87's passed; Ps 88 without the RAG context (the LXX) passed; a plain "analyse Ps 88" passed; Opus 5, Sonnet 5.5 and Fable 5.2 all passed the full prompt. So an output-side classifier is tripped by the whole (the death language in Hebrew and Greek), with no category given. In the real run only macro refused: echoes, the liturgy librarian and SD passed on Opus 5.5.

**Built: `src/utils/refusal_fallback.py`.** A refusal (and only a refusal) in `MacroAnalyst`, `SynthesisDiscoveryAgent._stream_call` or `EchoesV3Agent._call` re-asks `gemini-4-neon` at thinking `high`, once, with the same prompt text (streamed, 1,800 s timeout, MAX_TOKENS raised). It is never the refusing model, and it logs a WARNING plus a cost-tracker event. Also: a `gemini-4-neon` price row ($3/$15, cache read $0.15, from launch reports, to re-check on Google's page; its 0.05x cache rate is in `test_prompt_caching.CACHE_READ_MULTIPLIER_EXCEPTIONS`); `--master-editor-model gemini-4-neon`; macro's `model_used` / methods line records the fallback. NOT done: SD's methods line (the agent is built inside `run_synthesis_discovery`). **601 tests pass** (+4, `tests/test_refusal_fallback.py`).

**Neon's macro output** had the same keys and shape as Opus 5.5's on Pss 84–87 (thesis 555 chars, 6 sections, 11 devices, 9 questions); context and notes were ~40% shorter; a dozen facts spot-checked were all correct.

**Arm A** (all defaults, `output/psalm_88/`, $8.78): echoes $1.37 (~32 min under flex 429s again), bundle 320K, no Rashi warning (the S416 fix held), SD $2.00, Argon writer $1.28 (the essay-edit cache MISSED, $0.46), fact check 330 claims / **35 contradicted (10.6/100)**, revision 35/35 (P50 rejected by the block-quote guard), copy editor 17 changes. Essay 3,607 → 3,040 words; 27 pp. **Arm B** (A's upstream files, `--master-editor-model gemini-4-neon`, `archive/psalm_88_S417_run/B/`, $3.25): 52.6K writer output tokens vs 63.8K, edit-turn cache hit, fact check 255 / **20 (7.8/100)**, revision 20/20; essay 3,126 → 2,480 words; 21 pp. Writer + revision: A $1.68 today and about $3.36 at Argon's December price; B $1.74. Both copied to `Documents/Psalm study guide/Psalm 88 - A test (Gemini 4 Argon)` / `- B test (Gemini 4 Neon)` (.docx + .pdf) and printed on the Epson. A's printed methods page names Opus 5.5 for macro (the runner was loaded before that fix; files corrected and re-rendered at $0).

**The verdict.** The author "strongly preferred A ... much more engaging and resonant ... its explanations were much more clear to me". I had called B the clearer, from its length and density; that was wrong (see memory: clarity means walking through each step). **Kept as is**: Argon is the writer; Neon is only the refusal fallback.

---

## Session 416 (2026-11-12): Ps 87 run and supervised; the S415 fixes pass their first live run; Rashi's pin accepts Sefaria's renames ($5.95)

**The ask.** The author: "please run ps 87 and keep an eye on it"; then "make the fix you suggested then do wrap up". Record: `archive/psalm_87_S416_run/README.md` (log `run.log` there, local only).

**Run.** `python scripts/run_enhanced_pipeline.py 87`, all defaults, exit 0, **$5.95** (7 verses; the cheapest full Argon-era run): cleaner pre-flight $0.098 (Sonnet alone, one pass), macro $0.18, echoes $0.90 (30 entries; Joyce's *The Dead* dropped as used in Ps 62; ~30 min with OpenAI flex 429s absorbed by the S397 retry/fallback), micro + bundle $1.26 (reception 13 of 48 passages; bundle 204,566 chars), SD $1.52, Argon writer $0.66 (essay $0.35, edit $0.10, verses $0.21; verse-call cache HIT, 124K read), citation check $0.06 (8 candidates, 0 kept), repeat check 0.3¢ (16 works, 0 repeats), fact check $0.53, revision $0.30, copy editor $0.44 (10 changes, no citation mismatches). Essay 2,826 → **2,618 words** after the edit turn (16% → 3% long), three sections arguing one point (no one walks to Zion; belonging is a birth God registers). Fact check 150 claims, **17 contradicted (11.3/100)**, 11 unverifiable: commentators (Ibn Ezra's v. 6 "there", Radak's second explanation, a Balaam quotation only in Radak's English rendering, Tanchuma Buber vs standard), absolutes (Tyre among "enemies", אזכיר vs 77:12 ketiv, Ps 48 "neighbouring"), two grammar slips in the notes, echo details (Virgil's "chains", Leah Goldberg's birthplace, paper sons). Revision 17/17 in 15 paragraphs; block-quote guard on P31, P41 (prose kept). Guide copied to `Documents/Psalm study guide/Psalm 87.docx` (+ PDF, 15 pp).

**S415 checks (passed).** The copy editor stripped 0 quote pairs (no log line; 372 straight quotes before and after it); no glossed-word list in this guide. The one U+2011 (the essay's quotation of 86:9, אֲדֹ‑נָי) lifts as ONE Hebrew paragraph with its end mark.

**Fixed: Rashi's pin.** The fallback WARNING fired again: Sefaria now serves "Sefaria Vocalized Edition", undoing S413's re-pin to "Vocalized Edition" (itself from "Sefaria vocalized edition"). Sefaria matches version titles exactly, case included, and accepts several `hebrew|…` versions in one request, returning those that exist (tested live). `commentary_librarian.PINNED_VERSIONS["Rashi"]` is now "Sefaria Vocalized Edition" and the new `HEBREW_TITLE_ALIASES["Rashi"]` carries the two old names; `_fetch_chapter_raw` sends them in the same request and the pinned title wins when several come back. A version absent under every name still falls back loudly. Live: Pss 87 and 29 fetch with no warning, one request, text byte-identical to the cache (Ps 29's under the pre-S413 title). **597 tests pass** (+3 in `tests/test_commentary_librarian_fetch.py`).

---

## Session 415 (2026-11-12): Ps 86 DOCX fixes: the split divine name broke lifted quotations; missing Hebrew end marks; the copy editor's quote stripper deleted real quotes ($0)

**The ask.** The author, on the Ps 86 guide: "the dash in the hebrew adonai is causing weird line breaks in quotations. and some quoted hebrew sentences don't have a period." Record: `archive/S415_ps86_docx_fixes/README.md`.

**Found and fixed.** (1) `document_generator._split_long_hebrew_block`'s `heb_word` did not know U+2011 (`divine_names_modifier.SPLIT`), so a quotation was lifted up to אֲדֹ and the rest (‑נָי…) lifted again as a second block, the hyphen at its far end; U+2011 is now inside a word. Sweep: 21 lines change, all containing U+2011 (Ps 86: 19; Pss 80, 84: 1 each). (2) `hebrew_punctuation._END_MARK` did not see a sentence end inside a nested quote (`…'House of Jacob.'"`), so the Hebrew got no period; `_WORD` takes U+2011 and `norm` drops it. Sweep: 43 lines in 23 guides gain their mark, all correct. (3) The v. 15 essay printed `"But You: <Hebrew>, But You, O Lord…"`: `CopyEditor._strip_quotes_around_source_text` paired a CLOSING quote with the next OPENING one around a Latin-free span and deleted both, unreported. Now an opening quote must start a word, a closing one must not run into a letter, and the pair must hug its content.

**The stripper's damage is wider.** 123 confirmed sites in 31 guides (Pss 27, 29, 54–86), mostly glossed-word lists (`X, "a"; Y, "b"` → `X, "a; Y, b"`). Ps 86's 4 repaired (`repair_quotes.py`), re-rendered, copied to Documents; the rest offered; the author: "no need to repair the others". **594 tests pass** (+6: `tests/test_copy_editor_quote_strip.py` new; two each added to the punctuation tests).

---

## Session 414 (2026-11-04): Ps 39 re-run with a special instruction (the Abraham–David reading); the production runner takes `--special-instruction` ($7.81)

**The ask.** The author, preparing a dvar Torah for Chayei Sarah (haftarah 1 Kgs 1:1–31): re-run Ps 39 "not overwriting the original", "EVERYTHING runs fresh", through "the SI version of the pipeline", with a special-instructions file fleshing out their notes (Gen 23's גֵּר־וְתוֹשָׁב … עִמָּכֶם vs 39:13; the root שמע ×6 and בְּאׇזְנֵי ×3 in Gen 23; land vs time and Lev 25:23; "before I go" as settling affairs; מַה־הִוא / מַה־הִיא; Halevi's כְּגֵר תּוֹשָׁב … בְּבִטְנָהּ נַחֲלָתִי); and save the attached deep research and check under the right names. Record: `archive/psalm_39_S414_si_run/README.md`.

**Found.** `run_si_pipeline.py` had not kept up with production: one-call V4 writer on Opus, legacy S374 echoes, no fact check / revision / editors' report; and its SI splice sits above `## YOUR INPUTS`, which the forest writer never sends.

**Built.** `run_enhanced_pipeline.py --special-instruction FILE` (explicit only: auto-detect would make a plain production run of Pss 8, 19, 21, 28, 30, 39, 43, 67 pick up old files). `forest_writer.with_special_instruction` puts the text, under `### THE AUTHOR'S SPECIAL INSTRUCTION FOR THIS GUIDE` and a one-paragraph precedence note, as the LAST block of the INPUTS (writer-only tail; the SD-cached head byte-identical), so both forest calls read it, on Argon or Opus. `MasterEditor(special_instruction=...)` refuses `writer_mode="v4"`. Tests +3: **588 pass**. `run_si_pipeline.py` unchanged.

**Files.** Old Ps 39 deep research, echoes, the author's earlier SI and two `output/debug` writer files backed up to the archive (data/ is gitignored). The SI file (12,389 chars) states the author's five observations with checked texts and adds graded leads, all checked against tanakh.db / Sefaria: 1 Chr 29:15 (David's last prayer: גֵרִים … וְתוֹשָׁבִים כְּכׇל־אֲבֹתֵינוּ כַּצֵּל יָמֵינוּ … וְאֵין מִקְוֶה); בְּשֵׂיבָה טוֹבָה (4× in the Bible: Abraham ×2, Gideon, David in 1 Chr 29:28); Jeduthun in 1 Chr 25:1 inside the last-days section; the heir (Gen 15:2–3; 1 Kgs 1:20, 27 וְלֹא הוֹדַעְתָּ vs 39:5 הוֹדִיעֵנִי); Shimei (2 Sam 16:10 … עָשִׂיתָה vs 39:10 כִּי אַתָּה עָשִׂיתָ); Shabbat 30a (Rav reads 39:5 as David bargaining over his death day); Halevi's whole poem (moth, בְּטֶרֶם, fathers, וּמָתַי גַּם אֲנִי אֶעְשֶׂה לְבֵיתִי).

**Run** (`PSALMS_OUTPUT_ROOT=output/_si_ps39_S414`, exit 0): cleaner 7¢ (12/13 edits; the ambiguous 13th applied by hand before the bundle), macro $0.35, echoes $1.01, micro + bundle $1.33 (304K), SD $1.67, Argon writer $1.01 (essay 3,529 → 3,172 words after the edit), fact check $1.22 (34/270 contradicted, 12.6/100), revision $0.58 (34/34), copy editor $0.45. The essay argues the reading and names where Abraham does not fit. The checker caught one SI error (Gen 18:27 is not Abraham's opening plea) and four writer overreaches; all fixed. **One checker error reverted by hand**: Halevi's עֲצָמַי "corrected" to עַצְמִי from an unpointed witness; restored, DOCX re-rendered ($0). Brahms Requiem III (sets Ps 39:5–8; already in the Ps 49 guide) cut by the repeat rule: offered. Guide: `Documents/Psalm study guide/Psalm 39 - Abraham and David (SI 2026-11).docx` (+ PDF, 24 pp); `output/psalm_39/` and the March `Psalm 39.docx` untouched.

---

## Session 413 (2026-11-02): Ps 86 run and supervised; the S412 changes pass their first live run; qamats qatan restored to the concordance, Rashi re-pinned, the glued `---` and the stray `**` in lifted Hebrew fixed ($7.94)

**The ask.** The author: "please run and supervise psalm 86". Record: `archive/psalm_86_S413_run/README.md` (log `run.log` there, local only).

**Run.** `python scripts/run_enhanced_pipeline.py 86`, all defaults, exit 0, $7.94: cleaner pre-flight $0.105 (Sonnet alone, one pass, on the 30K check), macro $0.285, echoes $1.15 (41 entries, 0 dropped as used), micro + bundle $1.74 (reception 32 of 105 passages, 27K), SD $2.03, Argon writer $0.805 (essay $0.46, edit $0.11, verses $0.24), citation check $0.05 (8 candidates, 0 kept), echo repeat check $0.004, fact check $0.99, revision $0.33, copy editor $0.45. Bundle **303,740 chars** (Ps 85 361K); the essay call read 168K Gemini tokens (recent 184–205K). Essay 2,860 → 2,614 words after the edit turn (10% → 7% long); Argon's edit thinking guessed ~1,800. Verse-call cache HIT (181K read). Fact check 240 claims, **24 contradicted (10.0/100)**, 14 unverifiable: commentators given readings they don't hold (Radak ×3, Alshich, Minchat Shai, Rashi's second reading, Ibn Ezra/Radak on Ps 16), absolutes ("always *Ahavah Rabbah*", "all three rites", the name "replaced in every adaptation"), counts (v. 7, Exod 18:9, παράνομοι in Ps 119), R. Tanchum's wineskin given to R. Tanchuma (and so Siddur Rashi), a KTU column, FRE 801(d)(2) "binds". Revision 24/24 in 17 paragraphs; the block-quote guard fired on P14, P40, P48 and all 70 quotation lines are identical before and after (P14's prose fix kept). Copy editor 8 FIND/REPLACE edits (19 diff hunks; the report says 18), no citation mismatches. Guide copied to `Documents/Psalm study guide/Psalm 86.docx` (+ PDF, 20 pp).

**S412 checks (all passed).** Dossier opens with the "already been checked against what the guides to other psalms … used" line, no register block, 41 distinct entries. The writer's thinking has no verifying/permissible pass over the echoes. STEP 5a⅝: "23 works in the guide to Ps 86, 0 already used in another guide"; `psalm_086_echo_repeats.json` empty. 23 of 41 dossier entries reached the guide against 23 works counted, so ~0–1 additions from memory (Pss 81–84: 3–4; name-match count). Shimush Tehillim present. No Sound Patterns (expected).

**Fixed** (the author: "please fix the items you found"). (1) **Qamats qatan.** `hebrew_text_processor.CANTILLATION_RANGE` ran `׃-ׇ`; U+05C7 is qamats qatan, a vowel, so the voweled level stripped it and `concordance.word_voweled` held it in 0 of 312,479 tokens (the 130:2 אזְנֶיךָ in Ps 86's Shared Passages; `_span_words` innocent). The range now ends at U+05C6 and `VOWEL_RANGE` carries U+05C7 (the consonantal level, `֑-ׇ`, still drops it). `tanakh.db` is gitignored, so it was repaired in place: the 7,421 rows whose `word` has the mark recomputed with `normalize_for_search(word, 'voweled')`, each verified to differ from the old value only by the mark; backup `database/tanakh_pre_S413_qamats_qatan.db`. Voweled search (exact SQL match) behaves as before: a plain-qamats query for a qamats-qatan word matched nothing then and now; folding to plain qamats was rejected because Shared Passages is the column's one display use and should match the verse text the citation checker compares against. Sound Patterns reads `verses.hebrew` and already knew ׇ. `tests/test_hebrew_text_processor.py` (+3, one on the database). (2) **Rashi.** Sefaria lists three Hebrew versions (Vocalized Edition, On Your Way, Wikisource Mikraot Gedolot); "Sefaria vocalized edition" was renamed, not replaced: Pss 29 and 76, cached under the old title, are byte-identical to today's "Vocalized Edition". Re-pinned (`PINNED_VERSIONS`, the fetch test's title); a live fetch logs no fallback; cached files refetch on their own since the cache is keyed on the pinned titles. (3) **The glued `---`.** `CopyEditor._split_changes` rstrips the corrected text, so the verse body lost its closing newline and `_reassemble` glued the protected methods zone (`---
## Methodological…`) onto it, in many psalms' copy-edited markdown (the DOCX never showed it). `_reassemble` now gives each edited zone back its original trailing whitespace; test `test_reassemble_keeps_the_newline_before_the_methods_rule`. Ps 86's file patched; older ones left. (4) **Stray `**` in the DOCX** (the author, with a Ps 85 screenshot: "asterisks showing instead of bold text … come up twice recently"): the DOCX printed literal `**` in a lifted Hebrew line (the author's screenshot, Ps 85: `ה**וֹדוּ`; also Ps 83 `כֵּן**`): `document_generator._split_long_hebrew_block` counted a bare `**` INSIDE a word as a word break (`**י**וֹמָם` = 2 words), so a 4-word acrostic reached the 6-word lift threshold, and the match began after the opening `**`, leaving the block an odd number of markers. Now emphasis inside a word is part of it, a separator needs a real separator character, and a bold opening just before the match joins the block (the end-side case was already handled, S405). The S405 test of a bold ending used Ps 81:13 alone, five words that reached six only through the same miscount; it now quotes the end of v. 12 too. Old-vs-new sweep of every copy-edited guide through the splitter: 58 guides, 5,826 Hebrew lines, 3 changed: Ps 85 (the acrostic, now inline), Ps 83 (the bolded comparison `כְּ**אֵשׁ… כֵּן**` now inline; the lift moves to Radak's 7-word quotation, which the old code skipped), Ps 81 (a 3-word bold-suffix line now inline). No other rendered guide has a stray asterisk (one legitimate `ʿam-*` in Ps 83's reasoning appendix). Pss 81, 83, 85 re-rendered ($0); 83 and 85 copied to Documents (the old copies differed only in that paragraph); Documents' Ps 81 is a different version of the guide, never had the bug, and was left alone. **585 tests pass** (+5). The Ps 86 guide is unchanged by all four.

---

## Session 412 (2026-10-31): the writer no longer reads the used-works register (a check of the draft instead); Sound Patterns section (rhyme clusters) (0.7¢)

**The ask.** The author, after reading the Ps 84 guide ("really good"): (1) "reading the writer's reasoning section, it seemed to me like the writer itself was needing to apply a filter to remove echoes after it had already started reasoning about them. is there any way we could ensure the echoes that should be removed don't make it to the writer? what the best inexpensive way to do that?"; (2) 84:12's internal rhymes (ma-GEN, CHEN, yi-TEN; lahol-CHIM betam-IM): real or accident, and can such things reach the writer "without generating significantly more cost or distraction?" Then: "how can we tell the writer not to add a work that hasn't already been used if it does not have the list? … can we simply give it a link to the list"; "sounds good"; "I like the bundle plan"; "please close this session including documentation, commit and push". Record: `archive/S412_echoes_register_and_rhyme/README.md`.

**Found (echoes).** The writer's dossier ended with the whole used-works register: on Ps 84 **529 rows, 57,213 chars, 61% of the echoes section** (bundle 362,830), growing ~10 rows a guide. Every entry above it had already been filtered against it in code (`filter_used`, `repeated_quotation`), and the prompt told the writer the dossier was unfiltered and to check the list, so it re-checked cleared entries ("Verifying Source Material" in the Ps 84 verse thinking; texts are ruled out by PASSAGE, so Milton, Bialik, Dickinson and Bashō each sat in both dossier and register). The register's one remaining job, the writer's own additions: Pss 81–84 added 13 works from memory, none a repeat. The one apparent hit, **Sefer Shimush Tehillim**, is a per-psalm entry the register held "used as a whole" (likely why the Ps 83 writer dropped it, S409). The Ps 84 dossier also printed Bialik's "El ha-Tsippor" twice (two spellings, two loci); the two Dickinson entries were different stanzas. A "link" needs a tool; a mid-call lookup in the streamed Argon writer was judged not worth the risk.

**Built (echoes).**
- `echoes_v3.assemble_writer_dossier(psalm, entries)` (the `used` argument is gone): no register; the opening says entries are unranked and already checked against the other guides.
- `research_trimmer.strip_used_works_register`, run in `trim_bundle` after the framework strip: legacy bundles and saved dossiers lose it at load (Ps 84: 363K → 306K).
- `forest_writer.S412_ECHO_EDITS` (pinned like the others): "nobody has filtered them" → "nothing has been filtered out except what other guides … already used"; the writer adds only what it does not remember from another guide, and "everything you add is checked against the collection once the guide is written".
- **STEP 5a⅝** in both runners: `echoes_v3.run_repeat_check` reads the print-ready guide with `USED_WORKS_PROMPT` (gpt-6-luna, ~0.4¢), `guide_repeats` compares it with the register, writes `psalm_NNN_echo_repeats.json`, and returns a copy-editor instruction to cut each repeat (quotation and its framing), combined into `supplementary_prompt` with or without the fact check. The writer revision cannot do it (its guard rails never touch a quoted poem). The editors' report prints an "Echoes repeated from another guide" table when there are any. `guide_repeats` is stricter than `register_hit`: a text another guide only MENTIONED never counts (the one false alarm, Ps 80's Shabbat HaGadol piyyut vs Ps 49). Over the 54 guides on file (each vs earlier guides): 9 flags, all genuine pre-register repeats (Celan 44~41, Gilgamesh XI, Sappho 31, Donne's "Batter my heart" …), none in Pss 77–85. Live on Ps 84: 16 works, 0 repeats, 0.7¢.
- `REGISTER_EXEMPT` / `register_exempt`: Shimush Tehillim never enters the register (`used_works`) nor the repeat check.
- `merge_retrieved_twins` (in `run_for_writer`, after retrieval): same work in the same lane whose cut texts share a 6-word run → the longer text stays, the other's reason joins `also` (Ps 84: 31 → 30).

**Found (rhyme).** First count (grammar endings out) 9 Psalter verses vs a shuffle baseline of 5.0, told to the author as "about twice chance". With function words and paragogic -un also out (the 9 included refrains repeated word for word, 144:8 = 144:11, 130:7 ~ 131:3, and 104:29), **4 verses: 78:24, 84:12, 90:2, 147:16, against a shuffle mean of 3.9: chance level.** Corrected to the author before close. On 84:12 itself: חֵן … יִתֵּן is a stock idiom (Prov 3:34) and מָגֵן takes up v. 10's מָגִנֵּנוּ, so the sound need not have chosen the words; the -im pair is grammar.

**Built (rhyme).** `src/concordance/sound_patterns.py`: `## Sound Patterns (computed)`, $0, absent unless a verse has 3+ different words sharing a closed final syllable (vowel class + consonants, matres dropped; `MORPHOLOGICAL` endings and `FUNCTION_WORDS` out; אֶל by its segol so אֵל 'God' counts). One line per verse (Ps 84: `84:12: וּמָגֵן · חֵן · יִתֵּן (all end in -en)`, 565 chars with the note); the note says the count is at chance level, so the writer may say how the line sounds but not that the sound chose the words. Placed after Shared Passages by `ResearchAssembler` (`sound_patterns_markdown`); `refresh_bundle_sound_patterns` adds it to reused bundles in both runners. Adds ~560 chars on 4 psalms, against the author's less-to-the-writer bar (accepted: "I like the bundle plan"); the register strip takes ~57K off every bundle. CLI `python -m src.concordance.sound_patterns 84` / `--all`.

**Tests**: 580 pass (+9: dossier without register, twin merge, `guide_repeats` incl. the mention rule and Shimush, the copy-editor prompt, the legacy strip, the prompts, four for sound patterns; three existing tests updated for the new signature, wording and wiring).

**Session spend 0.7¢.** Next: Ps 86 is the first run on these changes (it has no sound pattern; Ps 90 is the next with one). See `NEXT_SESSION_PROMPT_session_413.md`.

---

## Session 411 (2026-10-29): Ps 85 run and supervised; no code changes ($7.96)

**The ask.** The author: "please run our pipeline for ps 85 and keep an eye on it"; then "pls do end of session documentation".

**Run** (`archive/psalm_85_S411_run/README.md`; `python scripts/run_enhanced_pipeline.py 85`, all defaults; exit 0). **$7.96**: deep-research cleanup $0.09 (pre-flight, Sonnet 5.5 alone, single pass; `deep_research_checked` recorded True), macro $0.26, echoes $1.02 (16 literature / 8 far / 12 beyond, none dropped as used), micro + bundle $1.75, SD $2.24, Argon writer $0.89 (essay $0.51, edit $0.11, verses $0.26), citation check $0.08, fact check $0.86, revision $0.36, copy editor $0.40. Guide: `Documents/Psalm study guide/Psalm 85.docx` (+ PDF, 20 pp).

**What the S410 watch items showed.**
- **Gemini's implicit cache on the verse call HIT**: 9,475 fresh + 197,005 cache read (Ps 84: read 0). The verse call cost $0.26 against Ps 84's $0.66. Ps 84's miss stays a one-off.
- **Rashi's pinned Hebrew version** still unavailable; fell back to "Vocalized Edition" with the designed WARNING (third psalm running: 83, 84, 85). `PINNED_VERSIONS` not changed; the re-pin is offered in the 412 prompt.
- **Shared Passages**: none for Ps 85 (as the 411 prompt expected), no Related Psalms. Bundle 360,951 chars after the reception section (23 of 138 passages, 22.5K); Sacks section 6 references (the guide names him once).
- **Cleaner pre-flight**: 9¢, Sonnet alone, single pass.

**Found on the run (nothing changed).**
- **OpenAI flex 429s** ("Flex processing is temporarily unavailable") on the echoes locator at 21:45; the S397 handling (429s are not billed; wait, then the third attempt on the standard tier) absorbed them. Echoes finished in ~12 minutes at $1.02.
- **Synthesis discovery**: 617 s, 61,626 output tokens (12.8K thinking), `end_turn`; not cache-shared with the writer (correct with Argon writing).
- **Essay**: draft 2,823 words (the pipeline's warning counter said 2,846) / 13% long sentences; after the edit turn **2,641 / 2%** (~2,470 true): a little over the 2,000–2,400 target, between Ps 84 (2,444) and Ps 83 (3,084). The edit turn read the essay call's 182K from Gemini's cache.
- **Verse call**: 22,553 output (9,874 thinking) of the 65,536 cap.
- **Citation checker**: 7 candidates, the GPT-5.1 filter kept 1: a whole midrash passage (Israel and God each saying "the returning is yours", quoting Mal 3:7 with נְאֻם ה' and Ps 85:5 שׁוּבֵנוּ) checked word for word against Mal 3:7 alone: the pairing defect again. 0 issues on the revised text; the copy editor introduced none.
- **Revision block-quote guard** fired on 4 of 21 paragraphs (P15, P42 with 15 lines, P54, P67); all 23 claims reported handled.
- **Practical Kabbalah present** (Shimush Tehillim: reconciling with a friend or enemy who bears a grudge).
- **Ps 86 preview** (for the handoff, $0): Shared Passages has three shared lines (86:14 ~ Ps 54:5; 86:15 ~ Exod 34:6 and four others; 86:6 ~ Ps 130:2); the 130:2 line prints `אזְנֶיךָ` without the aleph's qamats (not investigated).

**Fact check**: 191 claims, **23 contradicted (12.0/100**; Ps 84 12.8, Ps 83 13.8), 12 unverifiable, 4 web searches. Commentator readings misassigned or inverted (Radak's opening read as recollection, which he gives only as ויש מפרשים; Malbim's chesed/emet producing tzedek/shalom inverted; Ezekiel's dry bones credited to three commentators, only Rashi invokes Ezek 37; Hayyuj named by Radak, not Meiri; Rashi's earthly righteousness made heavenly; Radak and Meiri calling the מֵ־ prefix, not מחרון, an infinitive; Malbim given a crying-parent analogy he does not make; Meiri's simple-stem שובנו overlooked); absolutes (נשאת עון "only here and Ps 32:5", also Ezek 4:5; v. 8 "asks only for" חסדך; a blanket repeated-liturgy claim; God's other objects of רצה); slips (a "four-word" ending of three; the bearing/forgetting wordplay as a shin-dot alone, but נושא/נושה differ in their last letter; John's ἐσκήνωσεν called the LXX's exact word; Deut 26:15 given to the firstfruits basket; Bereshit Rabbah said to cite Prov 22:2; Ezekiel's departure vision dated to the fall; the Cyrus return put in Ezra–Nehemiah's days; Rav Idi credited with a rule he transmits; an "eastern-wall labors" sequence whose source puts ploughing in June, not spring; aftershock decay "proportional"). Revision 23/23 in 21 paragraphs, nothing outside prose. Copy editor 7 changes: two superlatives ("most famous self-description", "sharpest text-critical crux"), an "exact" Exod 33 correspondence scaled back, a manuscript siglum and a grammar label removed, a "because" split, a causal claim about Christmas lectionaries softened.

**Session spend $7.96.** No code or tests changed.

---

## Session 410 (2026-10-27): Ps 84 run and supervised; no code changes ($8.32)

**The ask.** The author: "please run and supervise ps 84"; then "awesome. please do all end of session stuff".

**Run** (`archive/psalm_84_S410_run/README.md`; `python scripts/run_enhanced_pipeline.py 84`, all defaults; exit 0). **$8.32**: deep-research cleanup $0.14 (the S409 pre-flight, Sonnet 5.5 alone, under the $0.20 cap; `deep_research_checked` recorded True), macro $0.28, echoes $0.88 (15 literature / 6 far / 10 beyond, none dropped as used), micro + bundle $1.61, SD $2.33, Argon writer $1.24 (essay $0.49, edit $0.09, verses $0.66), citation check $0.07, fact check $0.97, revision $0.37, copy editor $0.43. Guide: `Documents/Psalm study guide/Psalm 84.docx` (+ PDF, 20 pp).

**What the S409 watch items showed.**
- **Shared Passages**: none for Ps 84 (the standalone module agrees: nothing shared), and no Related Psalms section. Bundle 362,830 chars after the reception section (24 of 252 passages, 20.6K).
- **Essay length**: draft 2,548 words / 16% long sentences; the edit turn **2,444 / 6%** (~2,280 true, the counter reads ~7% high): inside the 2,000–2,400 target, where Ps 83 ended at 3,084.
- **Shimush Tehillim**: the `#### Practical Kabbalah` subsection is back (absent from Pss 81, 83), Hebrew + translation; the fact check caught it adding "bodily odor" to the prescription (revised).
- **Argon's verse call**: 24.5K output (10.1K thinking) of the 65,536 cap.

**Found on the run (nothing changed).**
- **Gemini's implicit cache missed on the verse call**: 205,092 input tokens, cache read 0 (Pss 29 and 83 read 180–200K there; the essay-edit turn just before DID read 184K). ≈ $0.38 extra. No code changed since S409; treated as Google's best-effort cache. Watch for a repeat.
- **Sacks: 9 aligned comments, 0 kept** — all on Ashrei (84:5 opens it), so about Ps 145; the S392 mosaic rule dropped them, correctly.
- **Rashi's pinned Hebrew version** ("Sefaria vocalized edition") is no longer served; the fetch fell back to "Vocalized Edition" with the designed WARNING (also on Ps 83). `PINNED_VERSIONS` not changed.
- **Sefaria 504** on Mesillat Yesharim 7:21 (reception), recovered on the third try; no passage lost.
- **Citation checker, both flags false**: before the revision, Prov 26:2 quoted in its ketiv לֹא (qere לוֹ) with a matching translation ("a causeless curse does not alight") — sound; the post-revision re-check dropped it, so the copy editor was never told to "correct" it. After the copy edit, the Shabbat 30a quotation (the copy editor had removed Makkot's spliced speaker formula, a fact-check item outside the prose) was checked against the neighbouring 1 Kings 3:4 and a word clipped at its prefix (ּנְךָ from בִּנְךָ); the text is intact. Two more examples of the pairing noise the 410 handoff offers to look at.

**Fact check**: 235 claims, **30 contradicted (12.8/100**; Ps 82 B 11.2, Ps 83 13.8), 7 unverifiable. Mostly source handling: composite Talmud quotations (Menachot 53a with Sifrei's בית; Shabbat 30a with Makkot's speaker), Ibn Balaam credited with Ibn Ezra's gloss, Rav and R. Levi merged, Radak's conditional pilgrim reading made plain, Rashi's מורה cut before his second reading, Rashi's weeping Jews moved from Gehenna to a return from baptism; text slips (84:5 quoted as בְּבֵיתֶךָ; v. 6's בָךְ overlooked, so "the ending first puts בְּ on You" was wrong; "the King" in vv. 8–10); absolutes (swifts' "only" Jerusalem resting place, sparrows "regularly" in stork nests, "all rites"); liturgy details (Yom Kippur Mincha, Abudraham's attribution, Numbers 28 called a Torah reading); a far association's fact (every OSPF router maps the whole network). Revision 28/28 in 17 paragraphs; the block-quote guard fired on 6 (prose fixes kept). The 2 outside prose went to the copy editor (11 changes: 6 superlatives/overclaims, the two quotations, others).

**Session spend $8.32.** No code or tests changed.

---

## Session 409 (2026-10-19): Related Psalms replaced by Shared Passages (doublets and shared lines over the whole Bible); the deep-research cleaner made reliable; Ps 83 run (~$7.53)

**The ask.** The author: "I'd love to hear your assessment of whether we should continue generating the similar psalms section in the research bundle"; then "once we're running it for doublets, are we confident that all doublets will be detected in psalms, 1 Chronicles and 2 Sam 22?"; then "I'm OK building this and incorporating if it will result in LESS content getting to the writer than today, not more"; then "please make sure this is now in the prod pipeline, committed, pushed, documented, etc. then run ps 83 end to end and keep an eye on it."

**Assessment (Pss 29, 73–82).** The Related Psalms Analysis section (`related_psalms_librarian`, the top 5 psalms of `top_550_connections_v6.json` with every shared root, 2-word phrase and skipgram) ran 5.9–23.4K chars a bundle (Ps 80 13,992 tokens, Ps 82 11,176; Hebrew is ~1 token a char). Ps 82's list: 50, 39, 74, 7, with "shared phrases" כִּי אַתָּה, עַד מָתַי and "roots" אני, הלך, ולא and an `עד` matching בַּעֲדַת; Ps 58, the guide's actual partner, absent. Of 48 listed psalms 22 were named in a guide, 19 of them also named elsewhere in the bundle; 3 reached a guide only through it (73→139, 75→73, 79→115). The writer's thinking never cites it; synthesis discovery cites it in 4 of 11 psalms, mostly to read a verse (leads that reached a guide: 74:10 in Ps 82, 90:14 and 55:18 in Ps 77). Cost ~$0.10/psalm (SD on Opus); the real cost was dilution and the trim (the first section cut, as on Ps 80). The shared-vocabulary radar (S384) already finds the psalm-to-psalm and Bible-wide parallels by lemma and rarity.

**The old doublet detector, measured** (its real thresholds, every psalm against every chapter of the Bible, a generous version of production, which only compared the 5 related psalms; `archive/S409_shared_passages/doublet_scan.py`): caught every long doublet (14~53, 40~70, 57/60~108, 18~2 Sam 22, 105~1 Chr 16, 115~135) but missed 31:2–4~71:1–3 (0.75 < its 0.8 single-verse bar), 135~136, 79:10~115:2, 6:2~38:2, 106:47–48~1 Chr 16:35–36, 132:8–10~2 Chr 6:41–42; understated 96~1 Chr 16 (96:2–8 of 2–13) and 115~135 (3 verses); and 8 of its 15 single-verse flags were matching headings (47~49~85, 54~55, 42~44, …). Cause: whole verses compared as word SETS: a short verse inside a long one scores low, a prefix makes a different word, and differently divided verses never align.

**BUILT: `src/concordance/shared_passages.py`** (deterministic, $0, ~25 s for all 150 including the index build). Each chapter is a stream of BHSA lemmas (bare consonants where none); matching lemmas between the psalm and another chapter are chained IN ORDER, at most `MAX_GAP` = 3 unmatched words between links on either side; candidate chapters share a lemma pair found in ≤ 40 chapters. A chain is a shared passage with ≥ `MIN_CONTENT` = 4 uncommon words (outside the 100 most frequent lemmas; dangling common words trimmed off its ends) or a near-contiguous stretch (gaps ≤ 1) of ≥ `TIGHT_MIN` = 5 words (how לָמָּה יֹאמְרוּ הַגּוֹיִם אַיֵּה אֱלֹהֵיהֶם is found). Heading formula words weigh nothing inside a psalm heading. A DOUBLET is ONE passage of ≥ 12 words (summing a refrain's repeats had labelled 22 psalms, 118 and 150 among them), printed with its word variants (≤ 30); otherwise shared lines, one per starting psalm verse, each other text listed once (a refrain is one line; Ps 136's six lines against Ps 118 became one), ≤ 6, quoted from the closest text. No section when nothing is shared. Calibration (from scholarship, 32 cases): **30 found**; the 2 misses are a loose echo (115:9–11~118:2–4) and a quotation split across distant verses (107:40 = Job 12:21a + 24b), both pinned as accepted misses. Doublet label on exactly 17 psalms: 14, 18, 31, 40, 53, 57, 60, 70, 71, 79 (Jer 10:25), 96, 105, 106, 108, 115, 135, 136. A read of all 159 shared lines: nearly all real (Judg 5:4–5 in Ps 68, Num 10:35 in 68:2, Exod 34:6 in 86/103/145, 54:5~86:14, 29:1–2~96:7–8, 1 Sam 21 in Ps 52's heading), a handful weak (145:20~Lev 20:22).

**Size (the author's condition).** Over all 150 psalms: old section 1,953,321 chars, new 53,422 (2.7%); new ≤ old for every psalm; 66 psalms get no section; largest new 1,692 (Ps 135) vs largest old 46,726 (Ps 96). On copies of the 86 production bundles the swap saves a median 18,251 chars (max 49,465), changes no other section, and grows none.

**Wiring.** `ResearchAssembler` builds it after the shared-vocabulary section (`ResearchBundle.shared_passages_markdown` / `shared_passages_refs`; the `related_psalms*` fields are gone); `refresh_bundle_shared_passages` removes a reused bundle's Related Psalms section and adds the new one (both runners' `--skip-micro` branch, beside `refresh_bundle_liturgy`); `parse_shared_passages_refs` feeds the stats; the methods page line comes from `pipeline_summary.intertext_methods_line` (both renderers): "Shared Passages (Doublets, Shared Lines)", and a pre-S409 run keeps "Similar Psalms Analyzed". Found on the way: `shared_vocabulary_count` was never written to the stats JSON, so no methods page ever showed the radar; it is saved now. `forest_writer.S409_ESSAY_EDITS`: the essay's inputs list says "passages it shares with other texts" for "related psalms" (pin test updated). `related_psalms_librarian.py` moved to `src/agents/archive/`; the research trimmer's Related Psalms steps remain for legacy bundles. Tests: `tests/test_shared_passages.py` (63); **566 pass**.

**The deep-research cleaner, made reliable** (the author, during the Ps 83 run: "how can we ensure that the deep research cleaner can be relied upon to work consistently on its own? should we raise the cap to 20 cents?"; then "let's do 1 and 2" and "to be clear - let's stop if it hits the cap"). Simulated with the free token counter on every report with a check: Pss 78–81 (18–21K input tokens) route to Sonnet at $0.10; **Pss 29, 82 and 83 (31–38K, the longer S393 format) leave Sonnet under `MIN_SINGLE_PASS_OUTPUT` = 4,000 and fall back to Haiku + sweep, whose pass 1 gets half the cap** (4.2–5.2K output room): Ps 29's was cut off and nothing was written (S407), Ps 82 cleaned on Haiku, Ps 83 would have gone there too (it was pre-cleaned this session at a $0.30 cap: Sonnet, $0.092, 14 of 15 edits applied; the Goldingay page range was not found). **BUILT**: `MAX_COST_USD` 0.10 → **0.20** (Sonnet gets its full 12K output on all three and keeps 4K of room up to ~80K input tokens; a clean costs what Sonnet writes, 5–11 cents so far); `ensure_clean()` raises `DeepResearchCleanupFailed` whenever the cleanup leaves no current clean file (refused, cut off, or an error), with the fix in its message; both runners call it as a pre-flight before STEP 1 (`--skip-micro` excepted), so a failure stops the run having spent only the clean (exit 3, cost JSON saved); the assembler lets the exception through as a backstop instead of its old silent fall-back to the unchecked report. Tests +4 (the long-report routing, a refused call, a cut-off list through both `ensure_clean` and `load_for_bundle`, the no-op cases); **570 pass**.

**Ps 83 run** (`archive/psalm_83_S409_run/README.md`; `python scripts/run_enhanced_pipeline.py 83`, all defaults; deep research pre-cleaned at $0.30, $0.092). **$7.44**: macro $0.25, echoes $1.10, micro + bundle $1.40, SD $1.65, Argon writer $0.87 (essay $0.49, edit $0.12, verses $0.27), fact check $1.07, revision $0.59, copy editor $0.49. Bundle 290,552 chars; **Shared Passages 474 chars, one line (83:19 ~ Ps 97:9; Deut 28:1), no Related Psalms section**; deep research loaded checked. Essay draft 3,499 words, edit 3,084 (15% to 9% long sentences; target 2,000-2,400, the first Argon edit to stay this far over); three argument headings; verse call 22.7K out of 65,536. Citation check before the revision: **16 flags** (previous guides 0-1), mostly the checker pairing a quote with a neighbouring citation where a sentence carries several, or checking a midrash or piyyut against the verse it comments on; after the revision 1 (Ps 40:15 without יַחַד), with no citation changed (60/60). Fact check 261 claims, **36 contradicted (13.8/100**; Ps 29 9.1, Ps 82 B 11.2, Ps 81 D 16.6): counting slips, absolutes (Pss 42-83 "fasted from the Name"), commentator overreads, liturgy details, Zemlinsky's cancelled 1904 premiere (his opera's). Revision 36/36, 27 paragraphs; the block-quote guard fired on 12 and every dropped line was an unchanged quotation. Copy editor 9 changes, post-copy-edit citations 0. Appendix: 32 + 19 streamed, headed thought summaries naming Gemini 4 Argon. Guide: `Documents/Psalm study guide/Psalm 83.docx` (+ PDF).

**Found on the run: full runs never recorded `deep_research_checked`.** `PipelineSummaryTracker.track_research_bundle` did not copy it (only the `--skip-micro` markdown parse set it), so the methods pages of Pss 29, 81, 82 and 83 said "Deep Web Research: Yes" for reports corrected against their checks. Fixed (+1 test, **571 pass**); Ps 83's stats patched and its DOCX/PDF re-rendered ($0). The older guides are not re-rendered (offered).

**Shimush Tehillim missing from Pss 81 and 83 (investigated; nothing changed, the author's choice).** The author: "the last few psalm outputs have not had a shimmush tehillim section. any idea why that is? are we no longer getting that info from our deep research and/or is it proving unreliable?" Not the research: every deep-research report since Ps 61 carries Shimush material, the clean files keep it, and the bundles carry it (Ps 83's 6 mentions). Not the prompt: `forest_writer.VERSE_INSTRUCTIONS` (liturgical section) still says "If the research contains Shimush Tehillim material, add `#### Practical Kabbalah` … omit the subsection if there is none"; every guide Pss 68–82 has it except 81. **The writer omitted it.** Ps 81 (defensible): the cleaned research marked the combined "Pss 80–81 against idolatry" assignment unconfirmed, and Argon's thinking says it will "omit the Shimush Tehillim subsection rather than include uncertain material." Ps 83 (a miss): the research has the neck amulet for soldiers in wartime, its content confirmed by the check from two sources (only the reconstructed Hebrew of one quotation `[unconfirmed]`); Argon weighed the subsection and dropped it by misapplying the "never repeat" rule for echoes, and the guide mentions Shimush nowhere. Reliability: the prescriptions are generally confirmed; the exact Hebrew of Shimush quotations is what the checks keep marking NOT CONFIRMED (Pss 79, 83: reconstructed from memory; the Ps 79 one reached a guide, hence the S396 guard). **Offered, not built:** (1) a writer-prompt edit making the subsection required whenever the research has the material, never "a repeat", stating the prescription as the research does and quoting Hebrew only where it is not `[unconfirmed]`; (2) a $0 post-writer warning (research has Shimush, guide has no Practical Kabbalah) into the log and the editors' report; (3) Ps 83 itself (writer onward ~$3, or a drafted subsection for the author to approve). The author: "I'm OK doing nothing right now."

**Session spend ~$7.53** (Ps 83 $7.44; its deep-research pre-clean $0.09; token counts free).

---

## Session 408 (2026-10-17): synthesis discovery on Gemini 4 Argon, tested and rejected; it stays on Opus 5.5 ($6.02)

**The ask.** The author: moving the writer to Argon "wipes out savings from the caching after the synthesis discovery step (opus). I'm wondering if I can get that back by switching to argon for synthesis. two questions … a) do the logistics work? b) is the output of an argon synthesis writer as good as that of opus 5.5 AND can it consistently fit within the output limit?" I proposed four stages, each gating the next (0: build + $0 measurement; 1: the cap on three frozen dossiers; 2: fact-check and compare the observation lists; 3: a writer-onward guide). The author: "let's do stages 0-2". After the results: "please remove the gemini test stuff, in the name of keeping our campground clean."

**Stage 0 (BUILT, then REMOVED).** A Gemini path in `SynthesisDiscoveryAgent` mirroring `MasterEditor._forest_gemini` (streamed through `gemini_stream`, thinking `high`, `max_output_tokens` 65,536, MAX_TOKENS raised and never retried, the dossier head as its own first Part so Gemini's implicit cache could carry it to the writer's essay call, no cache_control or keep-alive) plus 3 tests (506 passed). A trap found while building: the pipeline sets `share_cache_with_writer` whenever the SD model equals the writer model, so with both on Argon it would have switched on the Claude-only keep-alive. Measured for $0: the Opus observation lists are 8.4K–11.8K Gemini tokens on Pss 77–82, so Opus's 35K–67K total output there is mostly thinking.

**Stage 1: the cap** (`archive/S408_sd_argon_ab/README.md`; each Argon run on the exact dossier its Opus list was made on): Ps 29 (11 verses) 30.0K thinking + 14.4K answer = 68% of the cap, $0.79 (Opus $1.81); Ps 82 (8 verses) 46.3K + 13.3K = **91%**, $0.91 (Opus $2.60); Ps 78 (72 verses) 47.9K + 17.6K = **100%, MAX_TOKENS, nothing usable**, $1.22. Argon's answers run 1.3–1.8× Opus's length.

**Stage 2: quality.** Fact checker (flex) on each list with its trimmed bundle: **Ps 29 Opus 8/113 contradicted (7%), Argon 31/104 (30%); Ps 82 Opus 9/160 (6%), Argon 24/68 (35%)**. Opus's errors are precision slips (Athirat's wish read as Baal's act; "ends with" for the last verb; Meiri "dates" where he compares). Argon's include invented specifics that whole observations rest on: Greek verb forms absent from LXX Exod 32:20 / Deut 9:21 (the Golden-Calf reading of LXX Ps 28:6), a list of "five masculine forest plurals" that are mostly singulars and a place name, "Zevachim explicitly cites Gen 9:15", "four tractates" (three), Ibn Ezra's alternative given as his only reading, the MT of Deut 32:8 quoted with the Qumran variant's divine sons. Argon labelled 16 of 24 observations ESTABLISHED and none CONJECTURE (Opus 5 / 30 / 12 of 47); the writer is told to render CONJECTURE as conjecture, so that loss would reach the guide. Argon writes fewer, longer single arguments (13 vs 20; 11 vs 27); a few are good (Ps 82:5 as the council's silence; death-then-inheritance across vv. 6–8; b. RH 31a's "in His wisdom" via Prov 8:29); Opus is broader and flags "minor texture". Two text glitches in Argon's Ps 29 list ("endlich"; a Hebrew letter inside a Greek word).

**Decision.** Not adopted; Stage 3 not run. The code and its tests were reverted (the tree is as at `ebfcc06`); the record keeps both models' lists, Argon's full responses and streamed thinking, and all five fact checks. The SD → writer implicit-cache saving (~$0.34, later ~$0.68/psalm) stays unclaimed. **Session spend $6.02** (Argon SD $2.92; fact checks $3.10, of which Ps 78's Opus check, $0.78, went unused once Argon's run failed).

---

## Session 407 (2026-10-16/17): Ps 29 on Gemini 4 Argon with the new deep research; Argon's thinking captured whole (streaming); Argon becomes the default writer (~$4.70)

**The ask.** The author: "please run ps 29 through the pipeline using ARGON for all the writer functions. I believe you can skip all the functions before the writer since those have been run and have not been changed since the last run (please check to confirm). please label the final output with the word argon." Then: the Argon "thinking" in Pss 81 and 29 "might be cut off and/or capturing the wrong thing"; was the Gondor quote wrongly repeated; who was right about the essay's word count; "I actually really liked the final result, so whatever we do, I actually want it to ultimately do the kind of editing that it actually did"; "let's make argon the default for all master writer functions"; would Argon for synthesis discovery save money.

**The check before the run.** No upstream CODE had changed since the S401 Ps 29 run (S402–S405 touched only the writer, revision, DOCX and pricing). But `data/deep_research/psalm_029_deep_research.txt` and `_check.txt` were NEW (2026-10-16, S393 format), and the bundle still carried the old report, while `--skip-micro` never refreshes the bundle's deep-research section (echoes and liturgy have swaps; deep research has none). The author chose to splice the new research in and re-run synthesis discovery.

**Cleanup.** `clean_deep_research.py 29` failed at the $0.10 cap ("pass 1 edit list was cut off; nothing written": the check is 24K chars); re-run as `drc.clean(29, max_cost=0.30)`: Sonnet 5.5, $0.11, 21/21 applied, 2 checker quotations withheld (marked [unconfirmed]). Spliced into a copy of the bundle (24.7K → 51.8K chars; bundle 350K).

**Run** (`archive/psalm_29_S407_argon/README.md`): `PSALMS_OUTPUT_ROOT=archive/psalm_29_S407_argon … --master-editor-model gemini-4-argon --skip-macro --skip-micro --skip-lit-echoes --fact-check --writer-revision --delay 0`. SD $1.81 (Opus 5.5, no cache share); writer $0.90 (essay $0.56; edit $0.12: 2,802 words / 14% long → 2,516 / 9%; verses $0.22); fact check 219 claims, **20 contradicted (9.1/100)**, $0.91; Argon revision 20/20, 17 ¶, $0.28 (S405 block-quote guard fired on P35); copy editor 5 changes, $0.48. **$4.51** with the cleanup. Guide: `Documents/Psalm study guide/Psalm 29 - Argon.docx` (+ PDF); production `output/psalm_29/` untouched.

**The thinking (FOUND).** Non-streamed, Gemini returns ONE thought summary per call, ~1.5–3.3K chars for ~15K thinking tokens, cut off by Google at ~3,300 chars (Ps 29's ends mid-word, Ps 81 C's mid-sentence, both revisions mid-sentence), and when Argon drafts in its thinking, the summary IS the draft: Ps 29's essay "thinking" was the opening of an earlier essay draft (132 chars in common with the draft it returned). Our capture was not losing parts (one thought part per call in every saved Content). A probe: unstreamed, one 4,545-char block of draft prose cut mid-sentence; streamed, 14 summaries (6,200 chars) of real reasoning ("Evaluating Interpretations", "Defining the Thesis"). In a stream the signature arrives on an empty last text part; joining the answer's fragments gives the non-streamed shape, and a two-turn probe (with the JSON round trip) replayed fine.

**BUILT** (commit `fe0abb5`): `src/utils/gemini_stream.py` (`stream_generate`, `merge_parts`) used by `MasterEditor._forest_gemini` and `WriterRevision._call_gemini` (now with an injectable `_gemini_client`); the appendix note names the writer from `psalm_NNN_writer_calls.json` (`DocumentGenerator.appendix_note`, `writer_model`) — Argon guides had said "the writer (Claude)"; Claude guides keep the old note byte for byte. Tests: the Gemini fake now streams (thoughts per chunk, the answer in fragments, the signature on an empty last part), plus every-summary capture, a MAX_TOKENS stream not retried, the revision's streaming and billing, the appendix note. Live check through the real code $0.06 (8 summaries; call 2 built on call 1; the revision). Old Argon guides keep their truncated summaries.

**Gondor (Ps 81 D).** Printed once in the current D guide (v. 4 note; DOCX and PDF of 10-15 14:02). The doubling the author remembered was the S405 bug: the fact check contradicted the Tolkien sentence, Argon's revision returned the paragraph WITH its `> Great horns of the North wildly blowing.` line, and the original quote stayed; fixed in S405 (`apply_changes` drops `>` lines), D deduplicated by hand (`*.before_dedupe.md`).

**Word count.** Ps 81 D's edit thinking said the draft was "about 1,750 English words" against the pipeline's 3,021; English alphabetic words are ~2,820, so the pipeline was right and reads ~7% high (punctuation left when the Hebrew is stripped counts as words); Argon estimates, it cannot count (sub-word tokens, Hebrew mixed in, no tool). The author liked the resulting edit, so the counter is deliberately left alone (memory `essay-edit-turn-keep`).

**THE DEFAULT WRITER IS ARGON** (commit `f1b72eb`): `--master-editor-model` defaults to `gemini-4-argon` (argparse default None, resolved after parsing: `claude-opus-5-5` for `--writer-prompt v4`); the function default too; `run_enhanced_pipeline` raises on Gemini + the one-call writer and warns when Argon writes without the fact check and revision; `MasterEditor._perform_writer_synthesis` and `MasterEditorSI` never route a Gemini model into the GPT branch. Synthesis discovery, macro and the SI pipeline stay Opus 5.5 (SI's writer is the one-call V4 prompt). SD already skips its writer cache-share when the writer is not the same Claude model. **503 tests pass** (+7).

**Synthesis discovery on Argon (not built; next session).** SD on Opus 5.5 without the cache share: ~$1.8–2.0 per ~17-verse psalm (Ps 29 $1.81: 251K in, 40K out at $4/$20). Argon: ~$0.75–0.90 through 2026-11-30 (save ~$1.0–1.2), ~$1.5–1.8 after (Argon's durable $4/$20 = Opus 5.5's; ~$0.3 saved from Gemini's ~30% smaller token count). Possibly +$0.34/0.68 if SD's dossier prefix is implicitly cached for the essay call (unverified: cache lifetime vs SD's ~7 min). Risks: S383 credited SD for Ps 76's originality lift; Argon's 65,536 output cap vs Opus SD outputs up to 66.6K (Ps 82); no Gemini path in `synthesis_discovery.py` yet. The author: do it next session (plan in `NEXT_SESSION_PROMPT_session_408.md`).

**Also committed**: the uncommitted Session 406 docs and records (`42262d5`).

**Session spend ~$4.70** (Ps 29 run $4.51; probes and the live check ~$0.20).

---

## Session 406 (2026-10-16): Ps 82 head-to-head, Opus 5.5 (A, production) vs Gemini 4 Argon (B) as the writer; Argon's error rate at Opus's level ($9.78)

**The ask.** The author: "please run and keep and eye on psalm 82, as an A B test where A uses opus 5.5 for all the master writer functions, and B uses argon for the same (as we did in the last session)." No code changes this session.

**Inputs.** `data/deep_research/psalm_082_deep_research.txt` and `_check.txt` were in place (2026-10-14); the pipeline's cleanup ran inside the bundle step.

**Arm A** (production `output/psalm_82/`, log `archive/psalm_82_S406_opus_argon_ab/A_run.log`): `python scripts/run_enhanced_pipeline.py 82` (defaults: fact check, revision, reception, Targum ON). No errors. Bundle 316K trimmed (reception 13 passages, 12.9K chars); SD $2.60 (652 s, out 66.6K, cache write 216K, "cache shared with the writer: yes"); writer $0.90: essay read 216,009 from SD's cache and wrote only the 24K tail, verses read 240,045, wrote 0 (cache exact); essay edit NOT triggered; citation check 8 flags, all filtered; fact check 168 claims, 21 contradicted, 4 unverifiable, 2 web searches, $0.52 (flex); Opus revision 21/21, 14 ¶, $0.33, re-check clean; copy editor $0.31; one post-copy-edit citation flag, a false alarm: the copy editor removed the inner quotes from Rashi's עַל דֶּרֶךְ "כִּי הַשֹּׁחַד יְעַוֵּר", so the checker read Rashi's lead-in as part of Exod 23:8. **Total $7.22** (echoes $0.93).

**Arm B** (`archive/psalm_82_S406_opus_argon_ab/B/psalm_82/`, log `B/run.log`): A's macro, micro_v2, research_v2, synthesis_discovery, liturgy_catalogue, liturgy_set_aside and `echoes/` copied; started as soon as A's writer finished (in parallel with A's fact check): `PSALMS_OUTPUT_ROOT=archive/psalm_82_S406_opus_argon_ab/B … --master-editor-model gemini-4-argon --skip-macro --skip-micro --reuse-synthesis-discovery --skip-lit-echoes --fact-check --writer-revision --delay 0`. Writer $0.87: essay $0.47 (167.8K input, out 13.3K incl. 7.7K thinking; shape warning ~2,860 words), essay edit triggered (2,838 words, 16% long → 2,618, 3%; $0.15), verses $0.25 (out 20.9K incl. 10.8K thinking; far below the 65,536 cap). Citation check $0.10; fact check 205 claims, 23 contradicted, 11 unverifiable, $0.83; Argon revision 23/23, 19 ¶, $0.43, **one block quote dropped by the S405 guard** (P52: 11 `>` lines; the Aleinu-attribution fix kept); copy editor $0.32; citations clean. **Writer-onward $2.56** (A's equivalent $2.12).

**Measured** (`archive/psalm_82_S406_opus_argon_ab/measure.py`, run on Ps 81 B and D too for a like-for-like scale; its numbers differ from S405's table, which used another count):

| copy-edited guide | 81 B Opus | 81 D Argon | 82 A Opus | 82 B Argon |
|---|---|---|---|---|
| Essay words / mean sentence / 40+ | 1,859 / 17.5 / 4% | 2,375 / 23.2 / 6% | 1,855 / 17.5 / 5% | 2,241 / 24.2 / 9% |
| Notes words / mean sentence / 40+ | 5,463 / 18.5 / 7% | 6,061 / 32.3 / 33% | 3,024 / 17.6 / 4% | 3,457 / 30.7 / 26% |
| Hebrew words | 586 | 753 | 418 | 583 |
| "The introduction showed…" in notes | 0 | 5 | 2 | 1 |
| Absolutes / 1,000 words (raw writer output) | 8.0 | 8.4 | 8.2 | 9.1 |

Both PDFs 14 pp.

**Fact check: the finding.** Contradictions per 100 claims: A 12.5, B 11.2 (Ps 81: Opus 5.4, Argon 12.6–16.6). The few-absolutes line (S405, un-run until now) is not shown to be the cause: the crude count of absolutes rose slightly. About half the contradictions are in BOTH arms, so they come from the shared dossier: LXX Deut 32:8 read as "sons of God" (Brenton's Greek: "angels of God"), Avot 3's three as a court (a study group), Reish Lakish's no-children line taken as the Talmud's conclusion (the sugya revises it), Irenaeus as the first patristic user (Justin), "נִצָּב alone" marks the singular (יִשְׁפֹּט too), Radak's "perhaps" Jehoshaphat made definite. A only: the Wednesday psalm / Ps 94 sequence (three claims), baraita for mishnah, Alshich on Selah (twice), the Targum's two words, Malbim's verse. B only: the far associations (the Mozilla/Microsoft/Google certificate revocation, Yassib in the Keret epic), יַצֵּב from יצב not נצב, a צדק verb in Leviticus, commentator overreads (Rashi ×2, Meiri, Malbim), Levi read into Halevi/Radak, Numbers 18:20 to Aaron, Aleinu's date.

**Delivered**: `Documents/Psalm study guide/Psalm 82 - A test (Opus 5.5).docx` and `Psalm 82 - B test (Gemini 4 Argon).docx` (+ PDFs). Production `output/psalm_82/` is arm A.

**Session spend $9.78** (A $7.22, B $2.56).

---

## Session 405 (2026-10-14/15): Gemini 4 Argon as the writer (Ps 81 arms C, D); the engaging teacher, clear sentences, few absolutes (`S405_EDITS`); an essay editing turn; biblical quotations punctuated from their accents ($7.13)

**The ask.** The author: "is there a API avail of Gemini 4 argon? I have it as of today through its webpage. If so I'd love to test it as the writer agent for ps 81." Then, mid-run: "please run with all writer steps (including post fact check revisions) done by argon, and include the fact check, citation check, etc and final document generation."

**Argon on the API ($0).** `gemini-4-argon`, GA on the Gemini API 2026-10-13 (stable), visible to the project key. Pricing page (read 2026-10-14): $2 / $10 per MTok through 2026-11-30, then $4 / $20; cached input $0.10 → $0.20 (5% of input, implicit caching only); no tier above 200K tokens. Output cap 65,536 including thinking (the models API reports 32,768; 65,536 was accepted). A probe confirmed a two-turn call with the first reply's thought signature JSON-saved and replayed. (My first probe hung 20 minutes on a stray `cat >` waiting on stdin; it never ran.)

**Built for C.**
- `MasterEditor._forest_gemini`: the forest writer's turn-taker for a `gemini-*` model. The same Anthropic-shaped messages (cache_control dropped; Gemini caches implicitly, no keep-alive); an assistant turn is the saved Gemini `Content`, replayed with its thought signatures; usage billed as input − cached, cached, output + thoughts; a `MAX_TOKENS` finish is raised without retry. `_perform_writer_synthesis` routes `gemini-*` to the forest writer; telemetry records `thinking_level` as the effort.
- `WriterRevision._call_gemini`; the pipeline gives the revision the writer's model when the writer is Gemini (`RevisionResult.model`; the report and JSON name it).
- `--master-editor-model` accepts `gemini-4-argon`. `cost_tracker`: `gemini-4-argon` durable row ($4/$20, cache $0.20) + `INTRO_PRICING` through 2026-11-30; `CACHE_READ_MULTIPLIER_EXCEPTIONS` 0.05.

**Arm C** (record `archive/psalm_81_S405_argon_ab/README.md`; B's inputs copied, SD reused). Writer $0.90 (essay $0.52 at 183,547 input tokens vs Opus's 265K; verses $0.38, the cache read the whole dossier); raw essay ~3,350 words (shape warning), 3 argument headings; fact check 285 claims, **36 contradicted** (B 14/258), $1.54 (Flex 429s fell back to standard); Argon revision 35/35, 22 ¶, $0.44; copy editor $0.67; **$3.84**. The contradictions were mostly real: misattributions (Yannai/Abin, Rav Chanin, Malbim, Ibn Ezra ×4, Radak, Augustine, Meiri, Bowen for Lindley LJ), אֶשְׁמָע as "completed", הַרְנִינוּ "only in Deuteronomy" (also Ps 32:11), a Talmud folio, Poulenc in Paris (Noizay).

**The author on C** (beside B): "both argon and B are better than A, suggesting we should keep the prompt updates we made 1-2 sessions ago. Overall I preferred Argon (to my surprise). I thought it included more interesting information and its explanations were a lot clearer. However: its opening essay was too long and some of its sentences are quite ponderous and awkward; there was a fair bit of repetition from the essay into the commentaries; the inline hebrew quotations are missing punctuation (this was true with the Claude output as well)."

**Measured ($0).** Essay 3,383 words, mean sentence 31 words (B 16.6), 29% of essay sentences 40+ words, 40% of the notes'. Repetition lives in evidence, not wording (6-gram overlap < 3% in both arms): the essay names a source in a clause and the note retells it (Abbahu's covered moon, the Akkadian kusē'u, Sotah's Jehoseph). Punctuation: the DOCX keeps every mark; the writers strip the accents from biblical quotations, and with them the verse's only punctuation (v. 8's Hebrew runs through the semicolon of its English); some rabbinic sources arrive punctuated (RH 8b) and lose it, some never had any (Sotah).

**The author's decisions**: the edits fine, but "a 2000 word limit might prove a little draconian; we can soften the editing instructions"; "remind the writer that it's an engaging educator with an elegant and clear style"; on repetition, not a ban on reused quotations: "emphasize that it should not repeat ideas/explanations (though of course it can REFER to things its already said, since the reader is reading the essay and verse commentary as a unit)"; "modern punctuation for biblical quotations"; re-run Argon on Ps 81 and review clarity and richness.

**Built for D.**
- `forest_writer.S405_EDITS`. Essay: "You are also a teacher, and an engaging one. You write with elegance and clarity…"; WRITING **Clear sentences** (most under ~25 words, one idea to a sentence, a source + its words + the point as two or three sentences) and **Punctuate the Hebrew as the English is punctuated**. Verse: "clear sentences" named in the carry-over; "The essay's evidence is spent … re-quote its evidence" → "The essay's explanations are spent … Never explain again what the essay explained, even where it did so in a clause … may refer back … may quote the same words where the note needs them"; step 1 likewise.
- `forest_writer.essay_measures` / `essay_edit_request` and the editing turn in `_call_forest_writer` (both vendors): > 2,400 English words or > 10% sentences of 40+ words → one more user turn ("the kind a good editor makes on an essay they admire"; length to roughly 2,000–2,400, whole passages cut, leftovers to the notes; sentences; add nothing new); the verse call's history carries the draft, the request and the edit; a broken edit falls back to the draft; the draft is saved as `psalm_NNN_essay_draft_before_edit.md`; the thinking files join both; resumable. B (1,879 words, 1.8%) would not trigger it.
- `src/utils/hebrew_punctuation.py`: find a quotation in tanakh.db (≥ 4 words, consonants, divine-name forms, ketiv dropped, the rarest word as anchor; every match must agree) and add a comma at the etnachta (and ole ve-yored in Psalms/Proverbs/Job) and a full stop at a verse end inside the quotation, nothing at its end. Skips spans with cantillation (the first sweep put commas into the guides' full-psalm text) and spans holding any punctuation. Applied in `document_generator.generate` to the intro and verse text before the divine-name converter; the markdown is untouched. Sweep: 84 canonical guides, 305 marks (302 commas, 3 stops) in 69, 25 sampled all correct (Ps 11:5 checked against its accents).
- Tests: 7 punctuation tests, Gemini forest end-to-end + essay-edit end-to-end, S405 prompt and edit-request tests.

**Arm D** (writer only, then finished like C). Essay draft 3,048 words, 8% long → edit ($0.12, 74 s) → 2,615 (its count), 4%; verses $0.23 (3.7K thinking vs C's 15.5K). Writer $0.86. Finished: essay 2,565 words, mean 18.2, 6% long (C 13%); notes 7,069 words, mean 28.1, 25% long (C 36%; Opus 3%); the writer punctuated 83% of 6+-word Hebrew quotations (C 33%). Richness: all but three of C's essay items reappear, nearly all moved to the notes (Moray, Rekhmire, the LXX's "served", the calf slogan, Jehoseph, the kese debate); lost: Malbim's "the shofar is always a sign of trembling", Jer 11, the Levites' Thursday split; new: Herbert's *The Collar*, Qur'an 2:93, *Babette's Feast*, Hos 13:2, the Aten hymn, Dreikurs. The notes refer back ("The introduction showed/traced …" ×6 — watch). Fact check 247 claims, **41 contradicted** (9 essay vs ~13 in C; 32 notes vs ~23), $1.10; revision 40/40, 26 ¶, $0.48; copy editor $0.68; **$3.28**. The contradictions: absolutes ("every other", "only twice", "word for word", "verbatim"), misattributions, errors inside new far associations (Gondor, CFR regret, Byrd, Gudea), repeats of C's.

**Then** the author: "let's keep the updated code/prompts. let's go with the prompt line telling it to avoid superlatives and phrases like 'only' unless truly important." Added to `S405_EDITS`: WRITING **Few superlatives and absolutes** (before *Paragraphs, not lists*), named in the verse carry-over ("matters most in the notes, where most of the counts and comparisons are"). Un-run. **489 tests pass** (+11).

Delivered: `Documents/Psalm study guide/Psalm 81 - C test (Gemini 4 Argon writer).docx` and `Psalm 81 - D test (Argon, S405 edits).docx` (+ PDFs). Production `output/psalm_81/` is still arm A. Next (the author): read D; "very likely the next step will be to run ps 82 with opus 5.5 vs argon."

**Session spend $7.13** (C $3.84, D $3.28, probe ~$0.01).

**After the commit: the author's read of D's essay** ("it's great. a few small things"): (1) inline Hebrew quotations still had no end mark; (2) "a set of three quotes that are shown and immediately repeated"; (3) "those quotes all show periods at the RIGHT side of the hebrew". Found: (2) Argon's revision returned five paragraphs WITH the block quote under them (P6, P33, P59, P65, P71), which `apply_changes` added beside the original; three survived into D's final (the v. 9/12/14 block, the Gondor horns, Bartleby), C's Rilke duplicate was removed by its copy editor; no Opus revision has done this. (3) `…תִּשְׁמַע־**לִי**. (v. 9)`: `(v. 9)` makes the line mixed and the bold לִי puts the period in its own fragment, so it rendered as the English sentence's, at the island's right edge (PDF x=244 vs שְׁמַע at 237). (1) The writers end a quotation with the English separator comma, `X, "Translation."`. Fixed: `writer_revision.apply_changes` drops `>` lines from a replacement (logged as rejected); `hebrew_punctuation.end_hebrew_quotations` (3+ Hebrew words followed by a translation that closes a sentence → the Hebrew takes its `.?!`; terms and run-on quotations untouched; sweep: 1,698 edits in 58 of 84 guides, 1,593 `,`→`.`, 20 sampled correct); `DocumentGenerator._attach_hebrew_end_marks` (after `_join_rtl_runs_across_whitespace`: a `.?!` after 3+ Hebrew words in consecutive RTL runs, followed by `(`, a quotation mark or the paragraph end, moves into its own RTL run). Word's PDF after: the v. 9/12 periods at x=79, left of לִי (82); `תִּקְעוּ בַחֹדֶשׁ שׁוֹפָר. "Blow…"` period left of שׁוֹפָר. D's duplicated blocks removed by hand from `edited_intro/verses` and `copy_edited` (originals kept as `*.before_dedupe.md`); C and D re-rendered ($0). **494 tests pass** (+5).

Then the author (screenshot): "it would be better if the periods came inline with the hebrew rather than on the NEXT line". A 6+-word Hebrew quotation is lifted into its own RTL paragraph by `_split_long_hebrew_block`, whose match stopped at the last Hebrew letter, so the new end mark opened the English paragraph after it (the old comma there was stripped). The block now takes a following `.?!` (and first a closing `**` the span opened); `_add_hebrew_block_paragraph` already adds an RLM after a final mark. C and D re-rendered: no paragraph opens with a stray mark except one pre-existing case in the writer's-reasoning appendix (`(*…*)` parenthesised italic Hebrew leaves `*), celebrating…`), fixed in the same session at the author's word: `_split_long_hebrew_block` drops an emphasis pair wrapping the lifted Hebrew and keeps a matching pair of parentheses with it, and an opening `(` whose `)` closes after the translation moves to open the translation (C had two such, D one; all three printed a dangling `(` at a line end). C and D re-rendered: no paragraph opens or closes on a stray mark. **496 tests pass**.

---

## Session 404 (2026-10-13/14): the essay is an argument, not a tour (`S404_ESSAY_EDITS`); Ps 81 A/B, arm B adopted ($3.99)

**The ask.** The author, after reading the Ps 81 essay: "I thought it gestured in a couple places at a great overall point about WHAT the poem is doing (the people are at festival but they should be doing is stopping and listening to God) but this point was kind of buried, and the essay wandered around a fair bit … thoughts on HOW we could make it clearer, more coherent, tracing one or more clear arguments?" Then: "I'm not averse to the essay making more than one argument, but it needs to be clearly argued and insightful. it's unlikely that more than 2-3 arguments would make for a coherent essay. Basically the essay should serve the purpose of helping a reader understand what the poem is ABOUT (often non-obvious from a superficial reading) and HOW it goes about executing its purpose." And: re-run the essay and verse commentary for 81 as 'B' of an A/B test.

**Diagnosis ($0).**
- The essay stated its thesis at the end of ¶1 and in the last ¶; the middle was a walk through the psalm in verse order, six headings each naming a stretch of verses (prompt: "at most two or three"). The best evidence for the thesis was buried mid-paragraph (הָרִיעוּ / רַעַם; "from producing sound to making room"; the שמע tally), between detours (Joseph's extra ה, Rekhmire, Meribah and Levi, the evil inclination, Hodu, Jer 11, Deut 32 as a second thesis, Carlill). The opening hook (Temple vs synagogue extent) led nowhere ("a poem about that gap") and was the claim the fact check had to correct.
- The essay thinking found the governing idea early, then "pulling together connections to weave in", then "mapping the shape further", hanging finds on the psalm's sections. No argument outline.
- The prompt: question 1's "Follow it as an experience, moment by moment" (meant for reasoning) invited the tour; "Choose" was one line; the essay call did not know verse notes follow, so it kept everything; every essay edit since Ps 76 (S388, S401) added kinds of material, none argument. Pss 29, 77–81: 2,083–2,213 words (cap 2,000), 4–6 headings in five of six (Ps 76, approved: 1,164 words, none).

**Built.**
- `forest_writer.S404_ESSAY_EDITS` (applied last to the essay; the P1 pin test applies it): a new section **THE ESSAY IS AN ARGUMENT** before HOW TO WORK ("help the reader understand what this poem is about, which a quick reading often misses, and how the poem goes about it … one argument, or two or three that belong together; more than three and it stops being one essay"; "The essay is not a tour of the psalm"; "You write the verse-by-verse notes next … A find that is true and interesting but advances no argument … belongs in the note on its verse"); question 1 "In your reasoning, follow it …"; step 4 **Build the argument** (the poem's about-and-how in 2–3 sentences, the arguments, steps as claims not verse ranges, leftovers set aside by verse for the notes; "Spend most of your reasoning on steps 1–4"); a third connection test **Does it serve the argument?**; after THE INSIGHT TEST the first-sentence test (the paragraphs' first sentences, read in order, make the argument); headings "At most three … names a step of the argument, never a stretch of the psalm"; the opening "leads into your argument; an opening the essay then leaves behind is a detour. By the end of the opening the reader should know what you will argue."
- `forest_writer.essay_shape_warnings` (logged WARNING by `_call_forest_writer`, never a retry): > 3 headings, > 2,000 English words. A's raw essay trips both (6; ~2,150).
- `forest_writer.essay_subheadings_level3`, applied in `assemble`: B wrote `##` subheadings, which the DOCX set at Heading 2 beside "Introduction"; essay headings are now demoted to `###`.
- `run_docx_only.py` resolves its folder through `debug_paths.psalm_output_dir`, so `PSALMS_OUTPUT_ROOT` re-renders an A/B arm.
- Tests: +3 (`test_s404_*`); **478 pass**.

**The A/B** (record `archive/psalm_81_S404_essay_ab/README.md`). A = production Ps 81 (S402). B = writer only on the same inputs (415,722 chars; SD reused at $0; `PSALMS_OUTPUT_ROOT` arm folder), then `--skip-writer --fact-check --writer-revision`. B also carries S403 (Greek transliterated), which postdates A.
- B essay: ~1,900 words, 3 headings naming argument steps (*The noise was a summons, and something answered*; *Everyone hears except the people*; *The punishment is release, and then the wish*); thesis in ¶1 (the festival's noise clears space for a voice; the voice is longing, its offer never withdrawn), carried to the end. Weak spots I noted: the first section sprawls (a hiddenness sub-thread), the Rekhmire / 1 Kgs 11:28 paragraph is still a detour, Ives and Luke back to back. The notes took material the essay left (v. 6: Joseph's ה from Sotah 10b, Exodus Rabbah's seventy languages) and point back to "the hinge the introduction discussed".
- Fact check 258 claims, 14 contradicted (A 276 / 14), all 14 handled by the revision, incl. the two I flagged (the Thursday Rosh Hashanah start; the divine name again in v. 16).
- Cost: writer $2.20 (essay $1.49: full 265K cache write, no SD warm-up; verses $0.71), citations $0.12, fact check $1.00, revision $0.33, copy editor $0.35 = **$3.99**.
- Delivered as `Documents/Psalm study guide/Psalm 81 - B test (S404 essay prompt).docx` + PDF, title and a one-line A/B note added.
- **The author: "new essay is much better"**; changes kept. Production `output/psalm_81/` is still A.

**Session spend $3.99.**

---

## Session 403 (2026-10-12): other languages in English only; single Greek words transliterated (`S403_LANGUAGE_EDITS`) ($0)

**The ask.** The author: "since I don't read greek, it's helpful for the writer to show a transliteration into roman letters any single greek words (e.g from the LXX). For greek poetry, no need to reproduce the greek since I can't read it anyway. this is true for poetry in all languages except hebrew (e.g. if providing chinese poetry, just show the translation)."

**Found.** Every prompt asked for the original of every source: the forest essay's echo paragraph ("in the original language with English translation"), its poem-setting line ("the original first, then a bare `>`, then the translation"), and S398's Hebrew rule ("A source written in another language follows the echo rule: the original, then the translation"); V4 the same in RULE 1's examples (θεὸς θεῶν κύριος), essay item 7, RULE 12 and its Lorca example. Nothing asked for a transliteration of Greek; "Transliteration only when a sound pattern matters" (meant for Hebrew) argued against one.

**Built.**
- `forest_writer.S403_LANGUAGE_EDITS` (applied last; both pin tests apply it). Essay: a new WRITING item **Other languages** ("The reader reads Hebrew and English, and no other language. A single word or short phrase in another script (the Septuagint's Greek, Syriac, Arabic) is given in its script, then in Roman letters, then in English: σάρξ (*sarx*), "flesh." A longer passage in any language but Hebrew or Aramaic, poetry or prose, is quoted in English translation only, with no original. Where your point rests on the original's own words or sounds, give just those words, in Roman letters."); "Transliteration" → "Transliteration of Hebrew"; the echo paragraph and the poem-setting line split Hebrew/Aramaic (original + translation) from everything else (English only, lineated); S398's parenthesis now points at the new item. Verse: the Greek menu item adds "Give each Greek word in Roman letters too".
- `master_editor.py` V4 (SI pipeline and `--writer-prompt v4`): the same rule after RULE 1's quotation-mark rule; the Greek examples carry (*theos theōn kyrios*); item 7 and RULE 12 split the same way; the Lorca example is now the English lines alone.
- Judgment calls, reported to the author: prose included with poetry; Aramaic kept with Hebrew (Targum, Talmud); Yiddish/Ladino count as other languages.

**Not changed.** Echoes v3 still locates and cuts original-language pages (the dossier carries them; the writer no longer prints them; a few tokens). `document_generator` renders a translation-only poem as an ordinary italic English block quote (no original → nothing is tagged translation), not upright.

**Code**: **475 tests pass** (no new tests; the two forest pin tests apply the new edits). Un-run: the next full run is the first on it. **Session spend $0**.

---

## Session 402 (2026-10-12): the verse notes use the essay's argument and think about each verse's place in the whole (`S402_VERSE_EDITS`); Ps 81's first full run ($8.14, no errors)

**The ask.** The author: "do we have anything in the instructions to the writer to 'think about the forest and not just the trees' as it writes the verse by verse commentary (i.e. how does this verse fit into the whole, advance the plot/argument, add to the effect, grow the impact, etc etc)?" Then: "is there a way to GENTLY add something about a verse's job in the arc without leading to formulaic writing? … think and reflect on where this 'tree' fits into the 'forest', what the poet is doing here, etc and raise it if illuminating (i.e. if it reveals non-obvious)?" and "I worry a little about keeping the verse commentary too far from the essay. the whole document SHOULD read as a cohesive whole … I don't want it repeating points already made, but I do want it to be conscious of the overall arguments being made - and use them." Then "incorporate all your suggestions now, commit and push. THEN, let's run new psalm 81".

**Diagnosis ($0; the verse instructions as sent, all edits applied).** Partial coverage only: S394's "How to work" step 2 asked "What does it hand on to the verses after it, and where does the poem move in units larger than a verse?" (reasoning only) and THE THREAD BETWEEN THE NOTES is set-up/pay-off between neighbours, not a verse's place in the arc. Pulling the other way: "What the essay said is spent. Do not re-argue it, re-quote its evidence, or reach its conclusions by a second route", "That material is spent", and a menu of nine items every one of which is local to the line.

**Built: `forest_writer.S402_VERSE_EDITS`** (applied last; the S386 pin test applies it; +1 test):
- "What the essay said is spent …" → "The essay's evidence is spent; its argument is not. … Do not restate its points or re-quote its evidence. Build on it instead. A note can show the argument at work in a line the essay never reached, or test it against a verse that resists it …". The crux deferral (S382) kept: "Where a verse carried the essay's argument, point back to it in a sentence" ("one sentence at most" dropped).
- Step 1 now ends "The quotations and evidence are spent; the argument is the frame the notes stand in."
- Step 2 adds, after the S394 question: "Then step back. What is the poet doing at this point and not another? What does this line advance or hold back? Does it reverse something, or bring something to a head? What would the poem lose without it? Most of this stays in your reasoning, where it shapes how you read the line."
- A menu item before *A strange or rare word*: **Its place in the whole**, "when where the verse stands reveals something a reader would not see alone", three examples of kinds, and a self-test in place of a model sentence: "If the sentence would be true of almost any verse in the middle of almost any psalm, it is not worth writing." (S401's lesson: the echo formula was copied from phrasing the prompt prescribed.)
- Commit `77152b6`, pushed before the run.

**The run** (`run_enhanced_pipeline.py 81 --fact-check`, 17:45–18:55, 17 verses), **$8.14, no ERROR lines, exit 0**:

| Stage | Cost | Notes |
|---|---|---|
| macro | $0.27 | |
| echoes v3 | $1.01 | 40 (19 literary / 13 beyond / 8 far), 1 dropped as used; 19 min |
| micro + bundle | $1.89 | reception 26 passages of 248 (26.7K); bundle 345,539 (under 400K, no trim) |
| synthesis discovery | $2.25 | 439 s, `end_turn`; keep-alives read 244,478 / wrote 0 |
| writer (forest) | $1.02 | essay: read 244,478, wrote 19,355; verses: read 263,833, wrote 0 |
| citations | $0.07 | 0 mismatches |
| fact check | $0.90 | 276 claims: 254 / 14 / 8; 3 web searches |
| writer revision | $0.34 | 14/14 handled, 12 paragraphs, 0 rejected |
| copy editor | $0.38 | 8 changes, 0 [FACT-CHECK] (all plain-language / jargon); 3 UNVERIFIED notes |

**The S402 changes, read before the copy edit (one run; unscored against a baseline).**
- *The essay used, not repeated*: 4 pointers in the notes, each building (v. 6 "The introduction argued that this is the psalm's only plain act of hearing. Here are the other readers who had to decide whose ear it is"; v. 6 Sotah 10b's reason for the extra ה, tied to בְּסֵתֶר רַעַם in v. 8; v. 11 "The introduction followed the mouth … Two more ways of reading this line are worth adding"). None of the essay's echoes or proof-texts reused (Augustine, Kafka, Rekhmire, Carlill, Jer 11, AZ 5a). One small restatement (v. 13, שִׁלַּח the exodus verb); v. 9's "As the introduction showed, even this fails" is a throwaway.
- *The whole*: cross-verse references in the notes 10 (Ps 80 2, Ps 79 7, Ps 29 13). Revealing ones: v. 5 (חֹק / מִשְׁפָּט: "the oracle will spend the rest of the psalm in that gap"), v. 13 (him → their heart: "at this point in the poem the breakup is the meaning"), v. 15 (God's יָדִי answering Israel's freed כַּפָּיו of v. 7), v. 16 (the enemies would at least pretend). **Watch**: the arc point tends to be the note's LAST sentence (vv. 3, 8, 9, 10, 13) and "keep that … in mind" occurs twice (vv. 1, 11).
- *The verse-call thinking summary* (2,696 words) is dominated by echo bookkeeping ("tallying far associations", "the count is already full"); no visible verse-by-verse arc question. A summary, so not proof of absence.
- *Echoes (the S401 watch item)*: "same move, but…" persists (Douglass "The difference matters"; CFR "The difference is telling"; Zeus "But Zeus…"; Herbert ×2; Rilke "It is the same turn"). Far associations used: Carlill (essay), spring tides (v. 4), lost-wax (v. 11), CFR (vv. 14–15); Chaos Monkey (beyond, v. 8) the weakest item in the guide.

**The fact check caught what mattered.** The essay's OPENING rested on "the Levites sang from verse 7 on Rosh Hashanah" (the v. 7 start is the Thursday-morning case; Musaf began at v. 2); the revision kept the idea and made it true. "הַרְנִינוּ occurs elsewhere only at Deut 32:43" (Ps 32:11 too; confirmed in tanakh.db) fixed. The machzor's whole-psalm placements undercounted (Hodu).

**Echoes' far-lane fields, explained to the author.** Each proposer gets 15 of `echoes_v3.FAR_DOMAINS` (203) drawn by `random.Random(f"{psalm}-{model}")`, so the draw is deterministic per psalm+model (a re-run does not widen the search). Ps 81: 6 of 8 far items from the draw; Opus went outside it for contract law (Carlill), Gemini for metallurgy (lost-wax), both at 81:11. Opus's four were text-anchored; Gemini's mostly generic "both describe…".

**Code**: **475 tests pass** (+1). Memory `author-guide-priorities` gained the S402 preference. **Session spend $8.14.**

## Session 401 (2026-10-10): the writer fixes the fact check's contradictions itself; echoes, humour, other readers and the writer's own judgment in the forest prompts; Ps 29 run twice ($7.71)

**The ask.** The author ran Ps 29 (its first run since January) and had a model read it beside the January version. Of that reader's suggestions the author rejected most (fewer echoes, fewer far echoes, restoring reader questions) and took three: "the echoes are introduced in a VERY predictable, formulaic way"; the fact-check "seams" ("is there an inexpensive way to have the writer see the checker issues and then do the rewrite itself?"); and "what happened to modern scholarship? … a massive parade of traditional Jewish commentary". Then: humour ("do we still tell the model not to be funny? … remove that instruction"), the writer's own opinions ("I like it when it does that, but I also don't want it doing that mechanically at predictable intervals"), other voices ("not so interested in the names of the scholars or debates … I do like … 'Count other receptions (Christian, Qumran, the Greek) as voices too'"), the LXX ("only … if it sheds light, esp on an INTERESTING different understanding, vorlage or polemic"), the fixer ("writer-fixes-itself-after-checkers using opus 5.5 … in the least expensive way possible"). After run 1: "OK to your suggestions re the cheap fixes, and the re-run"; echoes and humour "leave them as you have edited them and see how things play out over the next few runs".

**Diagnosis ($0).**
- *Echoes*: the forest prompts prescribed the formula. Essay: "Frame the source … after quoting, unfold the resonance: what is genuinely parallel, what differs, and what the difference reveals"; verses: "the same event told by another voice, the same image turned to the opposite use …". The Ps 29 guide used that vocabulary ("made the same turn", "the same story about another thunder", "the same convulsion and drew the opposite conclusion").
- *Seams*: 13 of the baseline's 14 copy-edit changes were [FACT-CHECK] patches; the copy editor's licence is "the smallest change that makes the sentence true". Two of the reader's three seams were copy-editor patches (change #2, the singular-voices paragraph; #4, the Radak aside); the third ("No rabbi says this is because of rain. But …") was in the writer's own draft.
- *Modern scholarship*: guides 76–80 and 29 cite 42–114 traditional voices and ~0–1 modern ones. The Ps 29 bundle carries ~89K chars of Jewish tradition; its only modern scholarship is the Gemini deep research (24.7K, January), which names Ginsberg, Cross, Craigie, van Wolde, Basil, Augustine and the Baptism of the Lord; the guide wrote "for a century scholars have argued". The insight test ("If a sentence could appear in any standard commentary … it is context") pushed it out; COMMENTATORS gives only the eleven traditional commentators standing.
- *Humour*: "Don't try to be funny" (from the S384 draft) still in WRITING; S371 had measured wit 3 → 6 when the wit checklist was DELETED.
- *Cache*: writer end → fact-check end was 9 / 7 / 12 / 8 min on Pss 78/79/80/29. A 1-hour cache would cost ~$0.70 more per psalm; keep-alives ~$0.05 each. The cheapest fixer sends no dossier at all.

**Built.**
- `forest_writer.S401_EDITS` (essay + verse, applied last; pin tests updated): echoes are "to give an insight into the line, to let them feel what the line feels, or to make them laugh", brought in "in whatever way does that best", quoted "as much as the item's purpose needs, and do not skimp" (the 3–8-lines guide removed); "Don't try to be funny" deleted; "One plain place … once" replaced by **Your own judgment** ("Say these things when you hold them, not to fill a place"); a BRING THE WHOLE LIBRARY bullet **Other readers** (ancient translations, Qumran, Christian readings and liturgy, modern scholarship, "not for coverage"; the Greek only for a different understanding, a different Hebrew text, or a theological choice or polemic); the insight test now aims at restatement ("A finding from scholarship, ancient or modern, that moves your argument forward is not context but evidence"); the verse menu's **The Greek** tightened the same way (the two-in-five ration kept) plus **Another reader**. V4 (SI pipeline, `--writer-prompt v4`) not changed.
- `src/agents/writer_revision.py` + pipeline **STEP 5a⅞** (`--writer-revision`, default ON): Opus 5.5 at effort **high** (first run `medium`), no dossier: the guide with numbered prose paragraphs + each contradicted claim with its evidence; returns whole replacement paragraphs and a log (fixed / kept + why). Code accepts only paragraphs holding a claim or their prose neighbour in the same section, never headings / verse headers / Hebrew / translation / quote lines; unhandled claims go to the copy editor as before (`remaining_records`). Writes `_revised.md` (the copy editor's input; `print_ready.md` is never overwritten, or the editors' report would call the fact check stale), `_writer_revision.{json,md}`, the thinking. Then STEP 5a½ re-runs on the revised text (citation check + GPT-5.1 filter), its report replacing `_citation_verification.md` (the writer's original kept as `_pre_revision.md`); STEP 5b½ now compares the copy edit with its own input.
- Editors' report: writer rewrote / kept / left rows, each contradicted claim says what the writer did, a "writer, revising" line; methods page "Revision after the Fact Check (the writer)".

**Ps 29, twice** (writer onward; record `archive/psalm_29_S401_writer_revision/README.md`): run 1 (`medium`) $3.91, run 2 (`high`) $3.80, no errors. Revision $0.33 / $0.29; 25/25 and 19/19 claims handled, 0 rejected, 0 kept; copy editor $0.52 → $0.36, so net ≈ +$0.17/psalm. At `medium` some fixes still read patched and one inserted Rashi's loose Ps 18:14 quotation as the verse (caught after the copy edit, which is why the citation re-check was added); at `high` the rewrites rebuild the argument. Prompt edits: echo lead-ins vary more but the "same/opposite" move persists, partly FED by the echoes dossier (12 of 32 *Why it might belong* notes are compare-and-contrast; the Shijing came out "same convulsion, opposite conclusion" in all three guides); other voices light (Ginsberg used in the argument, Rev 4:6, a Swedish hymn); the Greek in 5 verse notes every time; own judgments appear unscheduled.

**Code**: **474 tests pass** (+6 `tests/test_writer_revision.py`, +1 forest). **Session spend $7.71.**

## Session 400 (2026-10-09): Ps 80's full run, supervised ($8.11, no errors); the S398/S399 changes hold; the writer-side trim ceiling 350K → 400K; echoes' locator billed by its real tier

**The ask.** The author: "please run psalm 80 and supervise it (i.e. see if the pipeline all works). I'm asking you to do this because we've made lots of changes lately." After the report: "1. pls increase to 400K 2. I don't mind waiting 3. pls fix the costing. Did synthesis discovery work?" Then "please document, commit and push".

**Inputs.** `psalm_080_deep_research.txt` and `_check.txt` (put in by the author on 2026-10-09) are genuine Ps 80 files, not copies of Ps 79 (the S396 trap).

**The run** (`run_enhanced_pipeline.py 80 --fact-check`, 08:58–10:28, 20 verses), **$8.11, no ERROR lines, exit 0**:

| Stage | Cost | Notes |
|---|---|---|
| macro | $0.26 | |
| echoes v3 | $1.23 | 49 candidates, 0 dropped by the register (435 works); 24 literary / 15 beyond / 10 far. **33 min**, slowed by flex (below) |
| micro + bundle | $1.88 | cleaner 5/5 edits, 4.6¢, no guard withholds; liturgy librarian set aside 3 stock phrases correctly; reception 34 passages of 101 (32K chars); Sacks 0 (Ps 80 is not in the Koren siddur) |
| synthesis discovery | $2.24 | 453 s, `end_turn`, 18 observations; keep-alives read 235,694 / wrote 0 |
| writer (forest) | $1.14 | essay: cache read 235,694, wrote 19,473; verses: read 255,167, wrote 0 |
| citations | $0.07 | 0 mismatches before or after the copy edit |
| fact check | **$0.82** | 281 claims: 248 / 25 / 8; all on `@flex` rows; 2 web searches. Lowest yet (Ps 79 on flex $1.22) |
| copy editor | $0.47 | 25 of 25 contradicted claims changed, all matched to [FACT-CHECK] entries; 27 changes |

**The S398/S399 checks (the 399/400 handoffs) all pass.** Liturgy in the notes: vv. 10, 17, 19, 20 each use ONE setting to make a point (Shabbat HaGadol piyyut, the Ten Martyrs kinah, *Shomer Yisrael*, the Yom Kippur piyyut that picks up the psalm's last word); no lists. The section ~538 words (rough count, transliterations included; Ps 79 599), a survey grouping the small uses by kind. The verse-call thinking plans no catalogue (it even weighed saving the v. 20 piyyut for the section). Only 3 of 25 contradictions are liturgical (Ps 79: 12 of 78), none a scope claim. Hebrew coverage: essay sentences with a 3+-word quotation and no Hebrew 5/35 (Ps 79 20/52), notes 15/96, every one an English/Latin/Chinese source or a short re-mention of a psalm phrase already given in Hebrew. No divine-name planning in the thinking (it discusses the names only as text, e.g. Ibn Ezra on the Tetragrammaton's return in v. 20). The DOCX (403 paragraphs + tables, appendix included) has no unconverted name.

**Synthesis discovery worked.** Of 18 observations ~13 shaped the guide: the ten-verse disappearance of "we" in the allegory (the essay section "Where 'we' goes"), the vine that never bears fruit (how the psalm keeps Isaiah 5's vineyard without its verdict), God's harm narrowing to "You breached", "cut" never "uprooted" (only God uproots), זִיז שָׂדַי shared only with Ps 50, the Genesis 48 frame, Shimmush Tehillim explained by v. 19's סוג, the midrash's מִיְאוֹר, R. Abbahu on v. 3. Unused: Hosea 2:10/14, Isaiah 44:14.

**Found 1: the writer lost Related Psalms.** The bundle was 356,088 chars against the flat 350K writer-side ceiling (≤ 30 verses); stripping the related psalms' full texts was not enough, so the trimmer removed the whole 14K **Related Psalms Analysis** for both synthesis discovery and the writer (same ceiling, so the cache still matched). Nothing unusual about Ps 80: commentaries 71K (Ps 79 39K), echoes 101K; since the S394 reception section mid-length psalms sit at 327–356K. **Fixed (the author): `research_trimmer.BASE_MAX_CHARS` 350K → 400K**; the per-verse scaling above 30 verses is unchanged and now starts from 400K (Ps 78 610K, Ps 119 1.13M). The Ps 80 guide was NOT re-run on it (from synthesis discovery on ≈ $5). The S380 note "no bundle crosses the 350k trim ceiling" is no longer true.

**Found 2: the echoes locator runs on flex.** `echoes_v3._retrieve` builds a `FactChecker` and calls its `_loop`, which has defaulted to flex since S397, so the gpt-6-luna locator inherited it (not noticed in S397). Flex was busy all morning: 429 `flex_unavailable` on several batches; the S397 fallback fired twice ("flex unavailable twice; this call goes to the standard tier") and every call completed. The fallback holds for ONE call: `_create` changes its local `kw`, so the next round of the same loop starts on flex again and re-waits ~1.5 min. **The author: "I don't mind waiting" — left as it is.**

**Found 3, fixed: echoes billed the locator at standard price.** `_retrieve` billed `res["usage"]` under `self.retrieve_model`, ignoring the `billed` rows `_loop` returns per reported tier; flex calls were over-stated ~2× (≈ 4¢ on Ps 80; the safe direction). Now each `billed` row is billed under its own price row (`gpt-6-luna@flex` or `gpt-6-luna`), web-search fees once (with the first row). The direct `_call_openai` path (used-works filter) never requests flex, so its standard billing is right.

**Code**: `src/utils/research_trimmer.py`, `src/agents/echoes_v3.py`; `tests/test_trim_ceiling.py` (the new ceilings), `tests/test_echoes_v3.py` (+1 `test_retrieval_is_billed_per_reported_tier`, fails on the old code). **467 tests pass** (+1). Guide: `output/psalm_80/psalm_080_commentary.docx` / `.pdf` (not copied to Documents or Drive). **Session spend $8.11.**

---

## Session 399 (2026-10-08): the liturgy is surveyed once, in its section; a verse note uses a liturgical setting only to make a point

**The ask.** The author, reading Ps 79: "the capture of liturgical uses is much better, but the writer seems maniacally intent on mentioning every usage. it doesn't need to do that. it could say 'various selichot services...' etc. the modern jewish liturgical section is the place to list liturgical uses. IF it's discussing liturgical uses in the verse by verse commentary it should be doing that to make a specific point about reception, interpretation, emotional resonance, etc - NOT to provide a complete catelogue of uses. right now the detailed listing (esp in the verse commentary) simply interrupts the flow." Then "document, commit and push".

**Diagnosis ($0).** The cause was Session 395's own rule (`forest_writer.S395_LITURGY_EDITS`): "Every placement the research's liturgy section gives under a verse heading should appear somewhere in the guide, here or in a verse note", plus a ban on "certain or some services" that also ruled out a summary like "various selichot". The Ps 79 verse-call thinking: "I'm mapping out every liturgical placement I need to cover … I need to fit all of this into a tight 200-500 word range", then "distributing the remaining liturgical cross-references into their verse-specific notes". The section came out at 599 English words (cap 500) and the overflow went into the notes as lists: v. 1 (selichot for the Tenth of Tevet in Ashkenaz, Asara B'Tevet and 20 Sivan in Sefard, the Lithuanian fourth of the Ten Days), v. 6 (the EH alphabetical petition in the weekday Vidui, four fasts, the selichot and Yom Kippur), v. 11 and v. 12 (Polish selichot days, an Ashkenazi kinah). The notes that worked used one setting for a point: v. 8's *Vehu Rachum* read against Ps 44, v. 3's kinah strophe. The V4 prompt (SI pipeline) said the same, louder: "You MUST incorporate EVERY placement" under "CRITICAL - DO NOT SKIP MATERIAL".

**Built.** `forest_writer.S399_LITURGY_EDITS`, applied after S395 (the pin test applies it to the approved S386 text): (1) the liturgical section is "the guide's one survey of where the psalm is said; the verse notes do not repeat it or continue it. Survey, do not catalogue": main placements named, the many smaller ones gathered by kind ("in various selichot", "in kinnot for Tisha B'Av", "through the Yom Kippur services"), a placement that adds nothing left out; "a summary by kind is not a narrowing"; the S395 ban on "only" / "certain" without a quoted rubric kept. (2) The menu item **The psalm in use**: a prayer that quotes the line, "when the setting says something about the line" (how the prayer rereads it, what its placement shows about how the words were heard, what it does to their weight); quote that prayer; "Bring in only the setting that makes the point, never the places the line is said: the liturgical section surveys those, and a note that lists services stops the reader." V4 RULE 5 rewritten the same way (the "CRITICAL - DO NOT SKIP MATERIAL" / "MUST incorporate EVERY placement" lines gone). The fact checker needs no change: it flags only claims that RESTRICT a use (`fact_checker.py` ~741), and a summary by kind restricts nothing. The 200–500-word section length is unchanged.

**Code.** **466 tests pass** (+1 `test_s399_liturgy_is_surveyed_once_and_notes_do_not_catalogue`: the coverage clause gone from both prompts, the survey and note rules present, the no-restriction rule kept). Un-A/B'd; no guide generated on it; Ps 79 not re-run (offered: writer + fact check + copy edit ≈ $4). **Session spend $0.**

---

## Session 398 (2026-10-07): divine names left to code, not the models; Hebrew with every quotation of a Hebrew source; the writer's repetitive thinking on long psalms diagnosed (left for later)

**The asks.** The author, after reading Pss 78–79: (1) "I think I noticed in the Psalm 78 thinking that the model intentionally limited its quotations in Hebrew to avoid using the divine name … It would be better, I think, to have none of the models worry at all about divine names and then have something programmatic convert everything in the final output, including the thinking output, which I do print up, into geniza safe forms. What do you think?"; (2) "there were some situations where there were quotations in English without the accompanying Hebrew. My strong preference would be to always include the Hebrew quotations as well. It is OK if that puts us a little over a word limit"; (3) "it seemed to me like the model thought about certain things over and over again … whether or not that is contributing to the best possible output". Then: "let's implement the changes you suggested for items one and two and leave number three for now".

**Diagnosis, divine names ($0).** Confirmed: the Ps 78 essay thinking says it is "deciding to avoid quoting them directly in Hebrew where I can", and quoted 78:65 as וַיִּקַץ כְּיָשֵׁן without אֲדֹנָי (also Ps 44:24); the Ps 79 writer converted names itself, "following the convention shown in the prompt's own examples" (`forest_writer` line 140 modelled יֵשַׁע אֱלֹקִים; V4 had ה׳ and אֱלֹקִים examples). The inputs are mixed (Ps 78 bundle: 120 full Tetragrammatons, 161 ה'/ה׳ from Sefaria commentators). The programmatic layer already existed: `divine_names_modifier` runs on every DOCX paragraph, the writer's-reasoning appendix included (`_add_paragraph_with_markdown`), and the PDF/editors' report inherit it; no full Tetragrammaton or Elohim reached either printed guide. **Gaps**: אֲדֹנָי never converted (4 printed in Ps 78 incl. the verse-65 line and the appendix, 2 in Ps 79), יָהּ never (1 each), אֶהְיֶה not handled.

**Built — the converter.** `_modify_adonai` (pointed only with qamats under the nun: אֲדֹנִי 'my lord' and אֲדֹנַי 'my lords' stay; prefixed לַאדֹנָי/וַאדֹנָי; bare unpointed אדני — every corpus instance is the name — but not prefixed unpointed), `_modify_yah` (yod-he with mappiq on a word boundary, bare or prefixed; Halleluyah joined or with maqaf, pointed or not; unpointed bare יה left alone), `_modify_ehyeh` (only the full Exod 3:14 phrase; the lone verb stays). Split forms אד‑ני / י‑ה / א‑היה with **U+2011, the NON-BREAKING hyphen** (`SPLIT`): the first version used an ASCII hyphen and Word broke Ps 79:12 across two lines of the psalm table at אֲדֹ- / נָי (seen in a rendered PDF); `document_generator._segment_by_script` now glues U+2011 into the Hebrew run, and the re-render keeps the name whole and in place. A $0 sweep of all 171 finished essays, verse notes and thinking files found two more gaps, both fixed: **curly quotes were not boundaries** (“אֲדֹנָי…” Ps 16, “אֵל” Ps 17, “הָאֵל…” Ps 18 printed unconverted; `_BOUNDARY` gained “”‘’„«»…—–/| and U+2011), and **an alef cut from its prefix** (the writer bolds the prefix: **וֵ**אלֹהִים, Ps 74; and a bare אלֹהִים in its thinking: Elohim pattern 5). Old-vs-new converter over the 171 files: every changed word is a divine name. Left deliberately: Aramaic אֱלָהִי (Dan 6:23) and the adjective האלהי.

**Built — the prompts.** `forest_writer.S398_HEBREW_EDITS` (applied after the S388/S394/S395 edits; the pin tests apply them to the approved texts): the WRITING bullet "Hebrew and English always together" now covers every Hebrew or Aramaic source (other biblical verses, Mishnah, Talmud, midrash, commentators, liturgy, later Hebrew poetry; Hebrew taken from the text in front of the writer; other languages follow the echo rule), its example is a phrase with no divine name (נוֹרָא לְמַלְכֵי־אָרֶץ); a new bullet **"Divine names as written"** (spell as the source does; never shorten or swap a quotation to avoid one; the printed guide converts names everywhere, the reasoning included); the essay is "1,200–2,000 words **of English**", Hebrew not counting; the verse call's carry-over sentence names both rules and says length is English words only; the liturgy section is "200–500 words of English, not counting the Hebrew". The **V4 prompt** (the SI pipeline and `--writer-prompt v4`) got the same two rules and its examples now spell names in full. The **copy editor** must not abbreviate names written in full (the `SYSTEM_PROMPT_SHA256` pin in `tests/test_fact_checker.py` updated deliberately); the **fact checker**'s `DIVINE_NAMES_NOTE` says the guide may mix full and reverential spellings, neither an error.

**Measured, not yet fixed by a run — Hebrew coverage.** Quotations of 3+ words in a sentence with no Hebrew: Ps 79 essay 20 of 52, Ps 78 essay 17 of 45, Ps 79 notes 55 of 137, Ps 78 notes 120 of 287 (~40%; some rightly English — Goya, Owen, Du Fu — but many Hebrew sources: Ps 74 "You split the sea", Ps 89 "Remember, O Lord", Ezek 24:7, Exod 5:2, Jer 26:19, Isa 1:8, Avot 3:17). Both essays sat at the cap (~2,090 / ~2,115 English words) and the Ps 78 thinking cited a "tight word budget". The rule existed (line 140) and lost to the limit. The script used is a rough sentence-level detector; re-run it on the next guide.

**Diagnosed, deferred by the author — repetition in the writer's thinking (item 3).** The Ps 78 verse call (72,608 output tokens, ~40K of them thinking; the capture is a SUMMARY) planned all 72 verses twice, the liturgy section three times, re-checked its memory quotations twice, and handled each far association 7–10 times (Liberty Bell 8, coturnism 9, Macbeth 10); Ps 79 (13 verses) and both essay calls show little of it. Some passes were real revisions (Bialik moved to v. 33, a Lewis line dropped as unverifiable, the Kallir attribution hedged); most were bookkeeping (echo quotas, the used-works list, retyping the psalm, recalling quotations) while meaning got about a clause per verse group. Proposal, not built: chunk the verse call for psalms over ~30 verses (~20–25 verses a call, each continuing from the essay and earlier chunks on the shared cache), echo targets split per chunk in code; test as a Ps 78 verse-call-only A/B (~$3–5).

**Code**: `src/utils/divine_names_modifier.py`, `src/utils/document_generator.py`, `src/agents/forest_writer.py`, `src/agents/master_editor.py`, `src/agents/copy_editor.py`, `src/agents/fact_checker.py`; **465 tests pass** (+36 in the new `tests/test_divine_names_modifier.py` — the first tests this module has had — and +1 in `tests/test_forest_writer.py`; the two pin tests extended). The Ps 78/79 guides on disk, in `Documents/` and in Drive were NOT re-rendered (a `run_docx_only.py N --pdf` at $0 would convert their אֲדֹנָי/יָהּ). **Session spend $0.**

---

## Session 397 (2026-10-04): the fact check halved — OpenAI Flex + compacted lookups; Ps 79 $2.76 → $1.22 with recall level

**The ask.** The author: "for this session - can you find a way to keep the fact checks accuracy but substantially reduce its cost? note we've done some work on this ina recent session so there should be documentation"; then "yes" to committing and the end-of-session documentation.

**Diagnosis ($0).** Read `docs/plans/S386_FACT_CHECK_COST.md` (v5 design, the levers already tried: Luna as main checker, effort `medium`, Gemini web — all lost catches) and the Pss 77–79 telemetry. Ps 79's $2.76: stage 1 (gpt-6-sol `high`, 6 chunks) $2.60 = cache **writes** 511K × $2.50 ($1.28) + cached reads 3.20M × $0.20 ($0.64) + output 47K / reasoning 21K ($0.68); web stage $0.16. The cache was working: writes ≈ the unique context (no misses to chase). **Replaying every logged stage-1 lookup at $0** (`archive/psalm_79_S397_fact_check_cost/remeasure.py`, tiktoken `o200k_base`): the 367 lookups returned **406K tokens = 79% of the writes**; `search_liturgy` (95 calls, up to 11K chars, half of it the S395 `every_ref` list with the book name on every line) 221K and `get_text` (75) 125K; most of their Hebrew is fully pointed. Up-front evidence was small (77K tokens over 6 chunks). Rounds already batched (~8 lookups a round, 6–11 rounds a chunk). No priced model between gpt-6-luna and gpt-6-sol. Output: 293 supported records ≈ 23K tokens (left alone: the enumeration is plausibly where recall comes from).

**Lever 1 — OpenAI Flex.** OpenAI's pricing page (read 2026-10-04) lists gpt-6-sol on Flex = Batch = **half of standard on every token class** ($1 / $0.10 cached / $1.25 cache write / $5) and gpt-6-luna likewise; the flex guide: slower, occasional `429 Resource Unavailable`, "You will not be charged when this occurs". A probe call ($0.0001) came back `service_tier: flex` in 2.7 s. Built: `fact_checker.DEFAULT_SERVICE_TIER = "flex"`, `FactChecker(service_tier=…)` (None = standard), sent on every Responses call of the loop; `_create` treats a flex 429 (`is_flex_unavailable`) with a 30/60 s wait and asks for the standard tier on the third try. **Billing reads the tier off each RESPONSE** (`billing_model`): usage goes to the `gpt-6-sol@flex` / `gpt-6-luna@flex` rows (new in `cost_tracker.PRICING`, satisfying the 1.25× write and 0.1× read tests), a fallback is billed standard; each run carries `billed` (usage per price row) and the telemetry `billed_as`; per-run and per-stage costs sum over rows (`_cost_of`, `_billed`). The cost file and editors' report show the `@flex` row as its own model.

**Lever 2 — lookups compacted, nothing a check needs removed.** `unpoint()` (niqqud + cantillation out; maqaf, paseq, sof pasuq, nun hafukha kept) on `search_liturgy` windows/openings and on `get_text` Hebrew (cut at 2,500 chars FIRST, so the same span; the result says `hebrew_pointing: removed; … use get_verse`); a verse's pointing stays in `get_verse` and the evidence block. `every_ref` grouped by book (`group_refs`, places shortened by `short_ref`, which drops Sefaria's repeated last segment 'Amidah, Amidah'), with `every_ref_note`; `lookup_text` accepts the shortened 'book, place'. A passage reprinted word for word **between the same neighbouring prayers** is shown once, its other places under `also_in`; the freed slots go to passages that differ. First draft keyed on the words only — changed before any run, because a reprint in another service has other neighbours and order was most of Ps 79's liturgical errors. Replayed: **Ps 79 406K → 225K tokens (−45%), Ps 78 390K → 265K (−32%)**, the same failed refs as before.

**Validation ($1.22).** Input: Ps 79's pre-copy-edit guide rebuilt at $0 with `commentary_formatter.py` from `psalm_079_edited_*_pre_copy_edit.md` (all 42 sentences the production run flagged are in it), the production bundle, the same 6 chunks. Result: **$1.22** (stage 1 $1.16; 469 lookups; writes 371K, reads 3.16M), all calls flex, no 429s, chunks 79–168 s (production 95–156 s). 316 claims: 283 / 25 contradicted / 8 unverifiable (production 335: 293 / 29 / 13). **Every disagreement read** (`disagreements.txt`): ~13 caught by both (the Tachanun v. 8/v. 9 adjacency on different sentences); production alone ~11 real (Lam. Rabbah 4:16 pairs Lev 17:13 with Ezekiel, the "defiled altar", El Maleh's "on the ground", נָוֵהוּ penultimate, לְעִיִּים also in Jer 26:18, three Alshich alternatives presented as his only reading, Sanhedrin 98a's Messiah not "bound", Malbim) + one likely false alarm (Ashkenaz *Avinu Malkeinu* does read נְקוֹם לְעֵינֵינוּ); the new run alone ~11 real (1 Macc 7:17 quotes through v. 3, the Lam. Rabbah question is about the heading, the YK run has v. 8 without v. 9, the kinah's refrain and doubled סביבות, the Lithuanian selichot continue past 79:7, Ibn Ezra's "many", Orestes alone, one Lag BaOmer line, Yerushalayim) + one false alarm (79:13 IS the last verse of the Maariv sequence). Level — the run-to-run spread S386 already recorded; liturgy held up (more liturgical catches than production). N = 1.

**Found on the way.** `scripts/run_fact_checker.py` crashed on `a.review_model.lower()` since S386 made `DEFAULT_REVIEW_MODEL = None` (the standalone runner only worked with `--review-model`): fixed. New `--service-tier` (default `flex`; `default` for standard). Not done, recorded in the S386 doc: compacting supported records (≈ $0.08 at flex prices, a schema change); the per-verse liturgy catalogue as a lookup (needs its own A/B); two merged flex passes (~$2.4) if recall ever outranks cost.

**Code**: `src/agents/fact_checker.py`, `src/utils/cost_tracker.py`, `scripts/run_fact_checker.py`; **428 tests pass** (+4 in `tests/test_fact_checker.py`: reprint merge keyed on neighbours, `unpoint`/`short_ref`, flex billing rows, flex→standard fallback; 3 liturgy tests updated to the unpointed/grouped contract). Record: `archive/psalm_79_S397_fact_check_cost/README.md` + the S397 section of `docs/plans/S386_FACT_CHECK_COST.md`. **Session spend $1.22.**

---

## Session 396 (2026-10-04): Ps 79's first full run ($10.02), the first on the S395 liturgy section; deep research loaded from Google Docs; the used-works register's blind spots found (left alone, the author's call); the deep-research cleaner guarded in code

**The asks.** The author, working remotely: "I'd like to run ps 79 through our pipeline … first id like to input into the chat the output of the deep research and then the deep research checker"; mid-run, "can you 1. tell me how we have the echoes finder located far echoes? is it from the same fields each time. 2. investigate why for psalm 78 the writer used two poems that I think had already been used for another psalm (eg Bialik, Amichai)"; after the explanation, "no need to change anything"; at the end, "pls place the final pdf in my Google Drive … then pls commit push and do end of session documentation".

**Deep research in.** `data/deep_research/psalm_079_deep_research{,_check}.txt` held byte-copies of Ps 78's files (templates). A long paste through the remote client arrived scrambled after ~18 items, so both Gemini outputs came in as **Google Docs read through the Drive connector** (whole, links intact; the export's `<!-- end list -->` and `\[` escapes stripped). The check was written second so the cleaner's "check newer than research" rule fires. Recommended route for remote sessions: share the Gemini chats as Google Docs, never paste.

**The run** (`python scripts/run_enhanced_pipeline.py 79`, 22:01–23:00, no errors, **$10.02**): macro $0.30; echoes v3 $0.91 (32 candidates: 16 literature / 10 beyond / 6 far; 415 works in the register); micro + bundle $2.11 (includes the deep-research cleanup, Sonnet 5.5 8.6¢, 25 of 26 edits, and the **S395 liturgy section: 19,528 chars, 8 set aside**); synthesis discovery $2.36 (522 s, `end_turn`, cache write 241K); writer $1.11 — **the SD→writer cache held: essay read 241,282 + wrote 17,974; verses read 259,256, wrote 0**; citations $0.04; fact check $2.76 (335 claims: 293 / 29 contradicted / 13 unverifiable; above the ~$1.80 budget on a 13-verse psalm, one data point); copy editor $0.43 (28 of 29 contradicted claims changed; the 29th — Alshich v. 9 — WAS fixed in the preceding sentence, so the editors' report's "word for word" is a false alarm of its sentence-matching).

**The S395 liturgy section, first full run (the 396 handoff §2).** No restricting "only"/"certain" in the guide's liturgy prose. 78 of 335 claims were `rabbinic_or_liturgical`: 64 supported, 12 contradicted, 2 unverifiable; the contradictions are precision slips in sequence and quotation (v. 9 "immediately follows" v. 8 in Tachanun; the pair "ends" EH selichot; the Lithuanian fourth-day sequence; a kinah strophe; a Polish third-day label), all handed to the copy editor. `every_ref` does not appear in the fact-check telemetry: whether the checker used it is unconfirmed.

**The deep-research cleaner, two habits — then guarded in code.** (1) It wrote literal `</DEL>` and `</UNCERTAIN_PLACEHOLDER>` lines where it meant deletions. (2) It copied the CHECK's "actual text" quotations into the research (Hossfeld–Zenger "p. 305", Calvin, Soferim, Esarhaddon, Shimush Tehillim) — the S393 trap (the checker's quotations are not trustworthy). The prompt already forbade both. The guide used two: Esarhaddon's Ninurta curse (matches Parpola's standard rendering) and *Shimush Tehillim* "for casting down or subduing one's enemies" (the pipeline's fact checker: unverifiable; its retrieved page was about evil spirits). **Hand-edited after the run** in `psalm_079_edited_intro.md`, `_copy_edited.md`, `_print_ready.md` to "assigns this psalm a practical use, and the popular Hebrew versions circulating today present it as a weapon against one's enemies" (both Gemini chats agree on the modern popular phrasing); DOCX + PDF re-rendered ($0). Note: `run_docx_only.py` reads `edited_intro.md` / `edited_verses.md` (copy-edited in place), NOT `copy_edited.md` — a hand fix must go there.

At first the author said to leave the cleaner alone; at the close, asked again ("was there som deep research cleanup item to fix in the pipeline?") and then "yes. pls fix". **Built: `deep_research_cleaner.guard_edit_list`** ($0, pure, runs on pass 1 and the sweep, before `apply_edit_list`): a replacement that is only a placeholder tag (`</X>`, `<X/>`, `[DELETE]`…) becomes a deletion; a replacement containing a quoted span ("…", “…”, «…», „…“; gershayim inside Hebrew words are not quotation marks) of ≥ 5 words that shares a 5-word run with the CHECK the ORIGINAL report lacks is withheld, and the original FIND is kept with ` [unconfirmed]` (the tag the bundle label already explains). Each guarded edit gets a note in its change line; the log's stats line counts both. **Replayed on Ps 79's actual edits**: all five copied quotations caught, both placeholders read as deletions, the plain corrections (Seligman, 4Q176, Mahzor Vitry §97, Av HaRachamim, BCP Day 16, Kerman pp. 68–74, Purcell) untouched; **one false positive**: the 1 Maccabees correction quoted the psalm in the checker's words ("to the beasts of the earth"), so that WRONG "verbatim" claim would have stayed as `[unconfirmed]` instead of corrected. +4 tests.

**Far echoes (answer to the author).** Each proposer (Opus 5.5, Gemini 3.1 Pro) gets Step 4 of the proposal prompt: strip a move of the psalm to a bare pattern, then find it in a distant field. It is offered **15 fields drawn from a fixed list of 203** (`echoes_v3.FAR_DOMAINS`), seeded `random.Random(f"{psalm}-{model}")`: different per psalm and per proposer, identical on a re-run; told to use them only "where a real bridge exists", any field welcome. Fixed every time: the four example patterns (Pss 137, 121, 139, 1). Budget: `clamp(round(0.25·verses), 3, 6)` per proposer (3 each for Ps 79). Ps 77/78's far echoes ranged widely (Laetoli footprints, catastrophic interference, hydrogen embrittlement, ASRS) and only some came from the drawn fields.

**Repeated poems (answer to the author).** Ps 78's Bialik *Metei Midbar* had already appeared in the **printed Ps 76 guide**: `Documents/…/Psalm 76.docx` (Sep 30) is an S392 A/B arm (both arms quote it), while the register reads only `output/psalm_76/psalm_076_copy_edited.md` (the Sep 17 production guide, no Bialik). Ps 78's Amichai ("An Arab shepherd is searching for his goat on Mount Zion") is new to the collection; Amichai recurs with different poems (Pss 22/49/61, 48, 54, 74, 75), which the rule allows. Genuine repeats, all before the register (S388): Amichai "God Has Pity on Kindergarten Children" (22, 49, 61, same opening) and Bialik "Al HaShechita" (50, 53, 72; 50 and 72 the same lines). The register's blind spots: ~35 printed guides with no `copy_edited.md` (mostly Pss 1–60, plus 97, 100, 121, 145) and ~8 whose printed docx differs from the canonical md (Pss 19, 27, 36, 38, 39, 57, 67, 76; Ps 76 confirmed, the rest by a 12-sentence sample). Proposed fix (read the `Documents` docx when present, ≈ $0.20 once): **declined** — "no need to change anything".

**Delivery.** PDF copied to `G:\My Drive\Psalm 79.pdf` (Google Drive for desktop; the Drive connector would need ~900K chars of base64). Not copied to `Documents/Psalm study guide/`.

**Code.** `deep_research_cleaner.py` (the guards); **424 tests pass** (+4 `tests/test_deep_research_cleaner.py`). Docs: CLAUDE.md, this log, `NEXT_SESSION_PROMPT_session_397.md`. **Session spend $10.02** (the Ps 79 run; the cleanup's 8.6¢ is inside it).

---

## Session 395 (2026-10-04): the liturgy section rebuilt — a complete per-verse catalogue, 19 more Sefaria books, one grounded Opus call

**The asks.** "we haven't looked at our liturgy curation pipeline in a while. it definitely gets things subtly wrong. e.g. 'vehu rachum' as being present in only certain liturgical variants on monday and thursday, or an element being in CERTAIN selichot when it's in more than those specific ones … it will find a passage in place A and not intelligently realize its also in similar place A' or A'' etc. Can we investigate?"; then "yes. Use this session to maximally optimize our liturgical output". Record: `docs/plans/S395_LITURGY.md`.

**Diagnosis ($0).** The data was mostly in `liturgy.db`; the librarian hid it. (1) `_generate_phrase_llm_summary` showed GPT-5.1 `prioritized_matches[:5]` per phrase (ties alphabetical) and a bare COUNT of contexts: over 150 psalms 3,779 of 8,024 matches (47%) never reached a model, a whole rite was hidden in 118 summaries, an occasion in 264. Ps 78:38 had 39 whole-verse rows in every rite; the five shown were EH/Sefard, hence guide line 44 ("in the Nusach Sefard and Edot HaMizrach forms of Uva le-Tziyon") and line 45 ("the Shabbat and festival Pesukei Dezimra"). (2) Groups keyed by exact phrase: 78:38 got 5 calls and 5 contradicting paragraphs (corpus: 407 verses split, 1,112 calls); the "Monday and Thursday" paragraph saw only Avinu Malkeinu's rubric and three Sefard selichot. (3) No statement of which books were searched (no daily selichot, no festival machzorim) → "certain selichot". (4) Substring matching without word boundaries ("ציון אשר" in the header "ובא לציון אשרי"; "אל וקדוש" in "וקדושתו") and a surviving ZWJ in עָו‍ֹן (111 of 1,123 texts). (5) Sefaria section titles are containers. (6) The fact checker verified presence, not scope ("Sefard and EH forms of Uva le-Tziyon" → supported). Ps 78's guide carried five such errors (lines 44, 45, 275, 285, 681).

**Built.** `src/liturgy/sefaria_book_harvester.py`: 19 books (full Ashkenaz Lita/Polin and EH selichot, Sefard RH/YK machzorim, Ashkenaz kinnot, EH Tisha B'Av, EH Haggadah, Chabad weekday siddur, Ma'avar Yabbok, Seder Ma'amadot, Tikkun HaKlali, Perek Shirah, Yizkor, Akdamut, Keter Malkhut, Azharot, Ma'aneh Lashon); 1,123 → 1,408 texts, 5.4M → 10.2M chars (backup `data/liturgy.pre_S395.db`; the Yom Ha'atzmaut machzor's index 404s). `src/liturgy/verse_matcher.py`: word tokens on a spelling-tolerant skeleton (ZWJ/RLM/presentation forms stripped, plene/defective folded, ה'/יי/אלקים unified), maximal runs merged across ≤ 2 variant words, refrains kept under both verses, every run tested against the whole Tanakh (a fragment the prayer quotes from another verse, or ≤ 3 words another verse shares, is dropped; a whole verse keeps the parallel's name). `src/liturgy/liturgy_catalogue.py`: units → places named by `LANDMARKS` (reach per landmark; "just before Barchu"; siddur/machzor/Haggadah only) else section title; hits are one place when the words on both sides match (a day's selichot; a machzor's Hodu) or the same landmark with both sides nearly matching (another rite); one line per rite × book, one excerpt per place. `src/agents/liturgy_librarian_v2.py`: one Opus 5.5 call (medium, 64K) over the whole catalogue (parts above 80K chars, merged: Ps 119 three, Ps 103 two); code-written statement of the texts searched; rules against restriction-from-absence; kinds of use; quotation only from excerpts; SET ASIDE saved to `psalm_NNN_liturgy_set_aside.json` with the catalogue (`_liturgy_catalogue.md`). Wired into `ResearchAssembler` (env `PSALMS_LITURGY`; pipelines' `--liturgy legacy`). Writer: `forest_writer.S395_LITURGY_EDITS` (pin test applies it) and V4 RULE 5: every placement under a verse heading must appear, echoes optional, never "only"/"certain" without a quoted rubric. Fact checker: `search_liturgy` returns `every_ref` beyond the six shown; a restricting claim is checked against the whole list. `scripts/run_liturgy_librarian.py N [--no-llm]`.

**Measured.** Recall vs the old index: 2,883 of 2,886 verse-level (verse, prayer) pairs (the first version lost 118, nearly all refrains, now kept). All 150 psalms have catalogue entries (median 41K chars; Ps 119 184K). Model (Ps 78): Opus 5.5 `high` cut off at 32K ($0.88); Sonnet 5.5 `high` cut off ($0.44), copied the ⟦⟧ marks and put Ne'ilah in the RH machzor; Opus 5.5 `medium` 64K complete ($0.72, $0.55 after compaction). Runs: Ps 78 $0.55, Ps 27 $0.63, Ps 130 $0.60, Ps 103 $0.99; old librarian $0.17–0.52 (Pss 74–77). Ps 78's five guide errors are all gone; new finds include the malkot (the Sefard rubric: 13 words × 3 = 39 lashes), the EH house of mourning, Shir HaYichud, kinnot and selichot. Ps 27: the Elul rubrics quoted per book (Ashkenaz to Shemini Atzeret; Sefard/Chabad to Hoshana Rabbah).

**Re-runs overwrite (the author: "make sure that if I run the whole pipeline on a psalm that's already run, it overwrites the old liturgical section").** A plain run already did (micro rebuilds the bundle through the new librarian). The gap was a REUSED bundle (`--resume` past micro, `--skip-micro`): `liturgy_librarian_v2.refresh_bundle_liturgy` now runs in both pipelines' reuse branch, replaces a pre-S395 section in place (`replace_liturgy_section`: to the next `## `; inserted before Reception/Summary if absent), fixes the bundle summary's librarian/count lines (the methods page reads them), bills a separate cost stage; `V2_MARKER` (the opening of `CORPUS_NOTE`) marks a current section, left alone at $0; `--liturgy legacy` leaves bundles alone. Checked on Ps 78's real bundle ($0, in memory): same `##` structure, old section gone, new one between Traditional Commentaries and Reception.

**Code.** **420 tests pass** (+23 `tests/test_liturgy_catalogue.py`, +1 fact checker; the forest pin test applies S395). Committed and pushed at the author's request. **Session spend ≈ $4.82** (liturgy test calls only). Not done: a full pipeline run on the new section; Ps 119's three-part write.

---

## Session 394 (2026-10-02): the micro agent moves to Sonnet 5.5; fact check, reception and Targum become defaults; Ps 78's first full run; reader questions removed

**The asks.** "in this session I'd like to work on the question of whether we should swap sonnet 4.6 for sonnet 5.5 in the micro agent. (not sure what config to use) could that provide better content? save $? … ps 76 as a test"; "let's do another xhigh run for ps 77"; "let's adopt now. then let's run the full psalm 78 … see if all the improvements we made over the last few sessions … all work together. I'll be interested to see the total cost too. before you run please commit and push"; mid-turn: "I like it when in the verse commentary, the commentary for verse a is aware that verse b is coming and sometimes prepares the reader for it … the writer should know that (esp in long psalms) it can group together small numbers of verses … default fact check on and wire in the targum + extra rabbinic materials into the prod pipeline"; on the trim ceiling, reception and fact check (asked before the run): scale with verses, both on, yes; "why did synthesis discovery fail the first time?"; "we never use the 'questions for the reader' anymore. maybe we should remove all refs to it"; "please proceed with both fixes" (that and the methods-page reception/Targum line); "let's wrap up".

**The micro A/B ($2.60; `archive/psalm_76_S394_micro_sonnet55_ab/`).** Runner `ab_micro_sonnet55.py` (S382's shim approach: production untouched; Stage 1 `budget_tokens` → adaptive + the arm's effort + 128K; Stage 2 omitted thinking → `between_tools` at `high`, since Sonnet 5.5 400s on `disabled`), scorer `score_micro_s55.py`. Baselines all on disk: three Sonnet 4.6 runs of Ps 76 (Sep 17 production, Sep 24 S383 arm B, Sep 30 S392 arm A) gave the first noise floor for this question: 29–36 insights, 27–31 figurative flags, 10–11 questions, $0.53–0.66, 0–5 "new" phrase targets against the other two. S384's micro change was post-processing only, so the Sep 17 output is still a valid baseline.

| Ps 76 | 4.6 (3 runs) | S5 xhigh (S382) | S5 max (S382) | S5.5 high | S5.5 xhigh | S5.5 max |
|---|--:|--:|--:|--:|--:|--:|
| cost | $0.53–0.66 | $0.35 | $1.21 | $0.19 | $0.43 | ≈ $1.28, empty |
| insights | 29–36 | 43 | 51 | 40 | 46 | — |
| chars / insight | 459–553 | 181 | 226 | 189 | 233 | — |
| figurative | 27–31 | 11 | 26 | 24 | 35 | — |

`max` ran 16 minutes and returned no text (all 128K output tokens thinking, as Opus 5.5 at `max` did in S384); the agent's empty-response retry sent the identical request, so it was stopped by hand. `xhigh`, read against 4.6 on vv. 5, 6, 11: the comparative מ in מֵהַרְרֵי־טָרֶף, טֶרֶף + מְעוֹנָה = Nah 2:12–13 (an Assyria oracle) as the internal basis for the LXX title, אַדִּיר / אַבִּירֵי לֵב, the Edom/Hamath emendation with Isa 37:13, תּוֹדָה → v. 12's vows, the תַּחְגֹּר / יִבְצֹר rhyme, and the best questions of any arm; 4.6 explains more per item (its אַתָּה build-up v. 5 → v. 8); one slip (אֶשְׁתּוֹלְלוּ called a hapax; Isa 59:15). Ps 77 (one 4.6 run, S387, tokens never recorded): 5.5 `xhigh` $0.69 / 7.8 min vs ≈ $0.90 / 16 min; 60 vs 53 insights, 37 vs 32 figurative; new: מַיִם רַבִּים → מֹשֶׁה (Ps 18:17, Exod 2:10), עִקְּבוֹת ↔ Song 1:8 → v. 21's flock, "only the waters see" (v. 17), Exod 15:14's רגז + חיל given to the waters, Jer 10:19 and Deut 32:7–8 at v. 11, the v. 12 ketiv/qere. Confounder noted: the 4.6 run read Bolls' lemmatized Greek (its false v. 2 "LXX reading"); 5.5 read Brenton. Not measured: the Stage-2 research requests (the request object has no serializer and the log truncates the JSON).

**Adopted (`4a50615`).** `MicroAnalystV2`: `DEFAULT_MODEL = "claude-sonnet-5-5"`; `BUDGETED_THINKING_MODELS` (4.6, 4.5, Opus 4.6) keep the old request byte for byte; others run adaptive along `ADAPTIVE_EFFORT_LADDER = ("xhigh", "high", "medium")` with `max_tokens` 128K, stepping down on `stop_reason == "max_tokens"` or an empty answer; `refusal` raises (server-side fallback would not retry the categories plausible here). Stage 2: `between_tools` + effort `high` for Sonnet 5.5 only (it 400s elsewhere); `max_tokens` 16K → 32K for the long psalms. 7 tests (`tests/test_micro_analyst_thinking.py`).

**Also in `4a50615`, the author's decisions.** (1) Trim ceiling: `research_trimmer.max_chars_for_psalm` = 350K + 5K per verse over 30 (Ps 78 560K, Ps 89 465K, Ps 119 1.08M; ≤ 30 verses unchanged), used by SD, the writer (`MasterEditorV2.write_commentary`) and the SI writer, so the shared cache still matches; the pipeline's `research_trimmed.md` uses max(400K, it). 4 tests. (2) `--fact-check`, `--reception`, `--targum` default ON (`argparse.BooleanOptionalAction`, `--no-*`); the S391 A/B driver now passes the `--no-*` flags its arms assumed. (3) Forest verse instructions, `forest_writer.S394_VERSE_EDITS` applied after the S388 edits (the pin test applies both): a walk-the-poem question about what each verse hands on; a new section THE THREAD BETWEEN THE NOTES; grouping 2–4 verses "wherever they make one movement … In a long psalm, do this freely". Every downstream parser already handled `**Verses N–M**` (Pss 70, 71, 73 used it).

**Ps 78, the first run on all of it.** Inputs: S393's cleaned deep research (current), no prior output. Costs (`psalm_078_cost.json`, two attempts):

| Stage | Cost |
|---|--:|
| macro (Opus 5.5) | $0.3824 |
| echoes v3 (62 candidates: 31 / 19 / 12; 0 dropped by the register) | $1.4021 |
| micro (Sonnet 5.5) + research bundle | $2.9669 |
| synthesis discovery, attempt 1 (failed) | $2.2569 |
| synthesis discovery, attempt 2 | $1.0037 |
| writer (essay $0.42, 72 verses $1.60) | $2.0153 |
| citation verification | $0.0645 |
| fact check (652 claims: 578 / 44 / 30; 7 web searches) | $4.4863 |
| copy editor (60 changes, 42 [FACT-CHECK]; all 44 contradicted fixed) | $0.7328 |
| **total** | **$15.3108** |

- Micro: Stage 1 10 min, no step-down, 165 insights (2.3/verse) but **127 chars/insight** (Ps 77: 254; 4.6 on Ps 37: ~2.5 KB/verse vs 5.5's ~1 KB here) and **27 of 72 verses with no figurative flag**: 5.5 compresses a long psalm. The fix to try: chunk Stage 1 by verse range for long psalms.
- Bundle 556,000 chars (a coincidence; it ends cleanly), under the 560K ceiling: nothing trimmed. Commentaries 168K (457 entries), echoes 111K, figurative 89K, reception 44K (41 of 381 passages), liturgy 39K, deep research 24K, Related Psalms 20K (105, 106, 80, 68, 18). The old 350K would have dropped Related Psalms and halved figurative.
- **SD attempt 1**: 105 s, `cache write 402,972`, `out 9,179` (~2,747 thinking by the summary's length), **0 chars of text**; not an API error (no retry fired), not `max_tokens` (that logs an error). `stop_reason` was not logged; most likely a mid-stream refusal (Opus 5.5 classifiers include `bio`; Ps 78's plagues and pestilence are in a 650K dossier), possibly an end_turn after thinking only. The pipeline then `sys.exit(1)`'d **without saving the cost file** (≈ $7 of records lost). Fixed (`4963fd0`): SD logs `stop_reason` and `stop_details`; the failure handler records the stage and writes the cost file. The lost stages were re-seeded as charges from the log's `[COST]` lines, the failed SD call from its exact logged tokens. `--resume` reused macro, echoes and micro (the echoes file exists) and re-inserted the reception section (idempotent).
- **SD attempt 2**: 375 s, `cache read 402,972`, write 0, 29,910 chars, `end_turn`, $1.00. So attempt 1's real extra cost was ≈ $0.46 (a clean SD pays the write, ≈ $2.8); a clean Ps 78 ≈ $14.8.
- Writer: `[forest] dossier head (650,669 chars) matches what synthesis discovery cached`; essay 141 s ($0.42, cache read 402,972 + write 19,117), verses 750 s ($1.60, cache read 422,089, out 72,608). Structure check clean; **7 single verses + 25 groups = 32 notes** (one group, vv. 44–48, is five verses). Essay ≈ 2,900 words, verses ≈ 17,400 (counts include Hebrew).
- Fact check $4.49 against the author's recorded ~$1.80 (≤ $2) budget: it scales with length; decision left to the author.
- Checks from the 394 handoff: `Deep Web Research: Yes (corrected against an independent check)`; no `[unconfirmed]` / `[corrected by check]` tags in the guide; the Targum used (vv. 66, 69); `UNGROUNDED SUPERLATIVES`: one "most famous" survived (line 571, the Haggadah). The DOCX methods page listed the fact check and copy editor but not reception or the Targum (fixed below).
- Documents: `Psalm 78.docx`, `.pdf`, `Psalm 78 - What the editors did.docx`.

**Reader questions removed (`44a42c1` moves + `77d141b` code).** The observations block used to be inserted before `### READER QUESTIONS (initial questions)`, and that block was then stripped (six `.replace()` calls); a missing anchor only warned. Now `MasterEditor._cross_verse_observations_block()` fills a `{cross_verse_observations}` slot right after KEY INSIGHTS, and `.format()` raises if a caller omits it. The template lost its questions block, the hook clause, STAGE 4 and the output-format entry; `write_commentary` (MasterEditor, MasterEditorSI, the live V2 base) lost `reader_questions_file` / `suppress_questions`; V2's response parser lost the questions section; `write_college_commentary` (no callers) deleted. **Verified at $0**: the full writer prompts for Ps 77 and Ps 78, forest and V4, built with the API call stubbed, are byte-identical before and after (504,323 / 758,856 chars); `forest_writer.shared_dossier` hash unchanged (`74339b7f…`). Two latent problems surfaced: the **SI writer never stripped the questions** (every SI run carried the block and STAGE 4's "generate 4-6 refined Questions for the Reader"); **`ab_writer_prompts.py` / `ab_writer_models.py` passed `suppress_questions=False`**, so the V2 fallback put the macro research questions + micro interesting questions into every arm, while the production run seeding `base` stripped them: every V4 prompt A/B seeded by `ab_seed_base_from_pipeline.py` had that second variable. Pipelines: STEP 2b and `QuestionCurator` gone (curator → `src/agents/archive/`), `--skip/--exclude/--include-questions` and `--gpt-5-4-question` hidden no-ops (`--include-questions` warns). DOCX: `DocumentGenerator` lost `reader_questions_path`, and `appendix_parts` / `compact` are keyword-only so an old 6th positional argument fails; the combined generator and the formatter lost their questions sections; all three lost the "Question Generator" methods line. `run_docx_only.py`, `ab_finish_arms.py`, `converse_with_editor.py`, `ab_seed_base_from_pipeline.py` updated. **DOCX re-render at $0** (Pss 23, 30, 100, 76, 77, 78 into the scratchpad): 23/30/100 lose exactly their questions section (+ the stale "Question Generator" line); 76–78 identical. Leftover `reader_questions*.json` exist for Pss 23–37 and 100. Archived to `archive/development_scripts/`: `run_enhanced_pipeline_TEST.py`, `run_enhanced_pipeline_with_synthesis.py`, `run_si_pipeline_with_synthesis.py`, `run_master_editor_gpt5_5_test.py`, `test_intro_only.py`, `EXPERIMENT_two_call_finalize.py` (`test_methods_page._RUNNERS` trimmed to the two live runners). Kept: `forest_writer.check_structure`'s guard against a reader-questions section in writer output; the archived V2/V3 templates.

**Methods page: reception and Targum.** `ResearchStats` gained `reception_passages`, `reception_chars`, `targum_verses`, `targum_english_verses` (set where the pipeline inserts the reception section and turns the Targum on; reset by `--no-reception`); `pipeline_summary.reception_methods_lines` feeds all three renderers; absent fields print nothing, so older psalms are unchanged. Ps 78's stats backfilled (backup `psalm_078_pipeline_stats.pre_S394_methods.json`) and its DOCX/PDF re-rendered: "Rabbinic and Later Reception (Sefaria): 41 passages (44,201 characters)…", "Targum (Aramaic): 72 verses given to the writer, Aramaic only".

**Process notes.** Heredoc-fed Python edits collapsed `\\n` to a real newline twice (two renderers and a test briefly failed to parse; caught by an AST pass and fixed with `chr(92)` / the Edit tool). `44a42c1` holds only the `git mv` renames because a `git add` path list aborted on an already-moved file; `77d141b` is the rest (pushed history not rewritten).

**Tests**: 396 pass (+7 `test_micro_analyst_thinking.py`, +4 `test_trim_ceiling.py`, +1 forest writer, +4 methods page; the six splice tests in `test_analytical_framework_removal.py` rewritten for the slot). **Spend ≈ $17.9** (A/B $2.60, Ps 78 $15.31). Handoff: `docs/plans/NEXT_SESSION_PROMPT_session_395.md`.

---

## Session 393 (2026-10-02): deep research audited, re-prompted, independently checked, and cleaned before the writer sees it

**The asks.** "in this session I'm wondering if we can figure out how to optimize deep research. I use a skill in gemini spark for it … have a look at the output of some of the more recent psalms (e.g. 75, 76, 77). can we do better?? alternative ideas? note that I like using gemini here … because it's free"; then four Ps 78 runs in Gemini, "thoughts?" after each; then "do you think it makes sense to have a cheap model, inside our workflow, do the cleanup so the master writer doesn't have to worry about it?"; "please build the small edit agent (keeping cost under 10 cents) and run it here. you can add the Tur comment too"; "happy to try sonnet (is 5.5 the same price as 5?) or gpt 6 luna"; "please make sure this is all ready to run in the next full production pipeline run, and then document, commit and push".

**Audit (Pss 75–77, $0).** Traced each deep-research item into the guides: the writer used almost only liturgy, Shimush Tehillim and reception history (Ps 76: Sukkot day 1, seventh day of Pesach, Shimush, Armada, Drumclog, Resheph; Ps 77: Tikkun HaKlali, Shimush, Cowper). Checked against Wikisource/Sefaria/Wikipedia: Shimush 76/77 right; BCP "Evening, day 15" wrong for both (Morning); Charpentier "H.206" wrong (H.179, H.219); Ps 77 "manuscript variants" (sea/night) unsourced and printed (guide line 41); Ps 76 "seventh day of Pesach" unsourced and printed (line 25); Ps 77 Sukkot days 3–6 from Wikipedia/ArtScroll with "Vilna Gaon" and a water-libation reason added by Gemini (Sukkah 55a's list is 29, 50, 94, 94, 81, 82). The liturgy and reception sections are largely Wikipedia's usage sections plus embellishment; about half of each file duplicates what the pipeline now has from primary texts. The bundle presented it as scholarly commentary.

**Four Ps 78 rounds in Gemini.** (1) old prompt in Deep Research mode (Flash): an essay, no sources, nothing on practice (best item: Sinaiticus/Porphyry/Jerome on Matt 13:35; middle verse half right, Masorah 78:36 vs Kiddushin 30a's 78:38). (2) the new prompt in plain Spark: format followed, coverage far wider, but errors moved into citations — the Old Deluder Satan Act "rests on Ps 78" (the Act cites no psalm), "Mishnah Makkot: 13 × 3 = 39" (not in the Mishnah), Clifford's title/journal invented, a "verbatim" Shimush entry that does not exist. (3) research + audit in one prompt: the audit confirmed its own errors. (4) research, then a fresh checker chat told the report has errors: caught all the hand-found errors plus Ma'aseh Rav §194 (day 2), Liturgy of the Hours Week IV, Lasso LV 705 (the *Improperia*), Jerome's Matthew commentary (no Porphyry); its own faults: "SA has no OC 237" (false) and CONFIRMED verdicts quoting text it cannot have seen. Added to the Ps 78 check as an ADDENDUM: **Tur OC 237** (verified on Sefaria) gives both reasons Ma'ariv opens with 78:38 (no evening offering; evening floggings, 13 words × 3 = 39 lashes); the Rema (OC 607:6) applies it to erev Yom Kippur. Prompt texts: `docs/prompts_reference/deep_research_prompt.md` (old one archived).

**Built: `src/agents/deep_research_cleaner.py`** (+ `scripts/clean_deep_research.py`, `tests/test_deep_research_cleaner.py`, 15 tests). The model returns FIND/REPLACE edits on the report, applied by `copy_editor.apply_edit_list`, so nothing the check does not address changes: WRONG → corrected fact + `[corrected by check]` (or deleted); NOT CONFIRMED → `[unconfirmed]`; CONFIRMED untouched; the check's quotations never copied in; an `## ADDENDUM` wins over the check. Cap $0.10/psalm enforced before each call (input counted, `max_tokens` cut). Writes `psalm_NNN_deep_research_clean.txt` + `_clean_log.md` when the check is newer than the clean file; a hand-edited clean file is never overwritten.

**Model trial on Ps 78 (same inputs):** Haiku 4.5 one pass 2.4¢ (fixed each claim once, its TOP-FINDINGS twin left wrong; softened the Old Deluder claim); Haiku + a "sweep" pass 5.1¢ (still a softened Puritan claim, two over-tagged bullets, an invented "Ashkenazic custom"); **Sonnet 5.5 one pass, effort low, 7.0¢ (every WRONG item fixed everywhere, nothing invented) — the default**; gpt-6-luna 0.3¢ (left TOP FINDING #11, Cotton Mather, untouched). A report too long for Sonnet under the cap (< 4,000 output tokens) falls back to Haiku + sweep. Sonnet 5.5 price row added to `cost_tracker` ($2 / $10, verified 2026-10-02; same as Sonnet 5). Session spend on cleanups: 14.8¢.

**Pipeline wiring.** `ResearchAssembler._load_deep_research` → `deep_research_cleaner.load_for_bundle` (cleans when needed, billed to the run's cost tracker via the micro analyst; uses the clean file when current; **demotes `#`/`##` headings** — a `##` inside the file (Pss 27, 72, 74, 77, 78) had been ending the bundle's `## Deep Web Research` section for every reader that splits on `## `). New bundle label `DEEP_RESEARCH_CHECKED_NOTE` for a cleaned file; unchecked files keep the old label. Methods page: both runners detect the label (`DEEP_RESEARCH_CHECKED_MARKER`), `ResearchStats.deep_research_checked`, and `pipeline_summary.deep_research_methods_value` (one implementation for the three renderers) prints "Yes (corrected against an independent check)". Verified at $0 with the real assembler: Ps 78 loads "checked" (23,875 chars), Ps 77 "unchecked".

**Tests**: 380 passed (+15 cleaner, +2 methods page). **Spend: ≈ $0.15** (the cleanup trials). Not done: the $0 liturgy-and-practice table (§5 of `docs/plans/S393_DEEP_RESEARCH.md`); the two unsourced sentences in the Ps 76/77 guides; the 393 handoff items (carried to the 394 prompt).

---

## Session 392 (2026-10-01): the Ps 76 reception A/B and its claim check; the SD→writer cache proven; Rabbi Sacks rebuilt from Sefaria

**The asks.** "please make sure we are locally up to date in our repo; then run our A/B test (after a test dry run)"; then "yes - run it please" (the $0 claim check); then "please fix the bug you identified; then go on to developing an improved approach to R Sacks information (investigated in the last session)"; then "where can I find the new R Sacks file? how much text…? does the pipeline know how to incorporate it properly?"

**Repo.** Local `main` was 5 commits behind (Session 391, pushed from the cloud); fast-forwarded to `0e3f81e`. `claude/bold-lamport-yq84so` adds nothing beyond it.

**The A/B** (`scripts/run_s391_reception_ab.py 76`). Dry run: 19 of 70 passages, 20,663 chars, 13 Targum verses, no failed fetches, as the handoff said. Paid run, both arms exit 0 (A 51.7 min, B 23.0 min), **$9.78**:

| | A (today's pipeline) | B (+ reception + Targum) |
|---|---|---|
| Total | $6.01 | $3.77 (reuses A's research) |
| Echoes / micro + bundle | $0.81 / $1.62 | — |
| Synthesis discovery | $1.79 (15 observations) | $2.24 (22) |
| Writer (essay + verses) | $1.24 | $1.00 |
| Citations / copy editor | $0.08 / $0.47 (17 edits) | $0.06 / $0.47 (11 edits) |
| Bundle / guide | 279,298 chars / 9,094 words | 299,967 / 8,845 |

**The SD → writer shared cache works (first proof of S388's build).** SD keep-alives `read 198,011, wrote 0` (B: 211,761); `[forest] dossier head (317,784 chars) matches what synthesis discovery cached`; essay call `cache read 198,011 + cache write 19,305` (only the tail); verse call `cache read 217,316 + write 0`. Writer $1.24 against $2.25 for Ps 76 in S386 (essay call $0.36 vs $1.09). Also confirmed: Brenton's Greek (LXX 75, 13 verses) and the hardened commentary fetch (93 entries; 13 requests where the handoff said 11; no MISSING warning). Production Ps 76 untouched (`output/psalm_76/`, the echoes dossier); one new debug dump (`output/debug/master_writer_v4_forest_prompt_psalm_76.txt`, arm B's) had no production original to restore.

**The claim check ($0; `archive/S392_reception_ab/claim_check.md`).** Scope: Talmud, Mishnah, Tosefta, minor tractates, midrash, Targum, Hasidic and practical-kabbalah citations, including those reported through a commentator; checked against the cached reception and Targum texts, the bundle's commentary entries, Sefaria (Onkelos Deut 32:24) and Hebrew Wikisource (שמוש תהלים/עו). **Arm A: 11 right / 2 wrong / 1 unverifiable of 14.** Wrong: (1) the Targum on v. 5 "translated 'You are fearsome'": it reads נְהִיר דְחִיל אַתְּ, "shining, fearsome are You"; the Alshich (Romemot El 76:5, *כדעת המתרגם שתרגם דחיל את*) quotes half, the S385 error; (2) "Hezekiah, the king of the Assyrian siege" for the amora Ḥizkiyya (AZ 3a, Shabbat 88a); the bundle had only the Chida's *אמר חזקיה*, the S386 error. **Arm B: 20 right / 1 wrong (minor) / 0 of 21**, both of A's errors right; its slip: the introduction credits the Yerushalmi's "swap the halves" to a third rabbi (Maasrot 3:4: R. Zeira, one of the two, proposes it; the v. 11 note has it right). B used 13 of the 19 reception passages (not the Mekhilta, the Shelah, Tanchuma Beshalach, Midrash Aggadah on Genesis, Yismach Moshe) and the Targum once, at v. 5. N = 1 per arm.

**Bug: "Psalm Verses Analyzed: 0".** Both A/B print-ready files said 0 verses, 0 LXX verses, 0 phonetics: `tracker.track_verse_count` ran only inside the macro branch, so a `--skip-macro` run into a fresh folder never set it. Now `run_enhanced_pipeline.py` and `run_si_pipeline.py` record it right after creating the tracker when missing; `commentary_formatter._format_bibliographical_summary(…, fallback_verse_count=len(psalm_text_data))` and `combined_document_generator` (psalm text from the db) fall back. The DOCX generator already had a fallback, so the A/B DOCX/PDF were right (13). +2 tests.

**Rabbi Sacks, rebuilt (S391 §3.3).** `src/data_sources/sacks_index.py` (harvest, $0, cache `data/sacks/`: `liturgical.json`, `works.json`, `psalm_NNN.json`, built on first use), `src/agents/sacks_librarian.py` (rules + format; same public interface), `scripts/build_sacks_index.py`.
1. **Prayer-book commentary.** `/api/links/<work>` (one request per work) gives every comment's Koren paragraph (Siddur 434 links, RH 290, YK 456, Haggadah 198, which also links Hallel verses directly). The paragraph's Hebrew is fetched and `PsalmAligner` finds the psalm verses inside it (stem-trigram candidates, then the reception module's `locate`; a verse counts at a run of at least 60% of its words, at least 4, all of a short verse). 1,064 comments, 185 aligned. A comment on a paragraph holding 60%+ of a psalm is "whole"; 2+ verses "passage"; one verse among other texts (a mosaic) "verse", kept only if it names the psalm, or two consecutive words of its Hebrew lemma are in the verse and the paragraph is not another psalm in full (one word, e.g. לַמְנַצֵּחַ, matched Ps 13 from Ps 19's paragraph). Ps 76 and 77: nothing (S391's 76:8 false positive is gone).
2. **Books.** `book_titles` from Sefaria's catalogue (every title under a '…Jonathan Sacks' category, minus the liturgical works and the Hebrew/Family editions; 27 works); `/api/links/Psalms.N` filtered to them. **Most Jewish-thought books exist on Sefaria only in Maggid's Hebrew translation** (v3 warning 102, "Available languages are hebrew"): used in Hebrew and labelled, so that an English back-translation is not passed off as his words.
3. **Phrase search** (`/api/search-wrapper`, first and last four words of each verse) for quotations the links miss; the hits are in the Hebrew translations under the same refs, so a hit counts only when the verse (4+ words) is found in that Hebrew paragraph. Two traps fixed: `tokens()` folds final letters (a query with אלכ finds nothing, so `query_word` restores them), and the maqaf bug below.
4. **Passages**: the linked paragraph whole, neighbours (nearest first) while at most 1,600 chars, never ending on a colon (a lead-in to an absent quotation); a paragraph over 3,200 cut at a sentence with […]. Footnotes stripped by depth (Sefaria nests `<i>` titles inside `<i class="footnote">`). Prayer-book comments whole.
5. **Selection** (`select`): prayer-book comments first (whole, passage, verse), then book passages round-robin by verse, at most 4 per verse (English and linked first; Ps 23:4 had 10), 20K budget; reprints merged (5-gram overlap 0.6+) with "Also printed in". Section: `## Rabbi Jonathan Sacks on Psalm N`, a one-sentence introduction (was 2,243 chars), `### In his prayer-book commentary` / `### In his books`, `#### Reference N: <work>, <rubric> (<verses>)` (the methods-page counter is unchanged).
6. **Coverage, all 150 built (0 failures): 95 psalms have a section (71 with prayer-book commentary) vs 56 in the old file**; median 4.6K chars, max 21.9K (Ps 115). Ps 23: 9 passages / 14.2K (old 10 / 19.7K of windows); Ps 27: 10 / 13.3K; Ps 92: 10 (5 prayer book) vs 2 old. Lost: Ps 80, whose old "excerpt" was a footnote citing Midrash Shoher Tov to 80:6. `sacks_on_psalms.json` (7 MB) deleted.
7. **Pipeline**: no change needed: `ResearchAssembler` calls the same two methods and places the section where it was; the trimmer never touches it; verified at $0 on Ps 27 (10 references, 13,337 chars, counted 10). A `--skip-micro` run keeps the reused bundle's old section. A Sefaria failure omits the section with a WARNING.

**Found on the way.** `sefaria_reception.word_tokens` stripped the niqqud range U+0591–U+05C7 before turning the maqaf (U+05BE, inside that range) into a space, fusing maqaf-joined words (כִּֽי־אֵלֵךְ became כיאלך); fixed (Ps 76's reception section is identical: 70 located, 19 kept, 20,663 chars). A `?` in a ref (an *Essays in Ethics* title) began the URL's query string (400); `_quote` escapes it.

**Tests**: 363 passed (+17 `tests/test_sacks_index.py`, +2 `tests/test_methods_page.py`; the Ps 23 Sacks-count test now builds references offline). **Spend: $9.78** (the A/B); the rest $0. Not done: a paid writer run with the new Sacks section; the author's read of the A/B guides.

---

## Session 391 (2026-10-01): Sefaria evaluated; the methods page's Sacks count fixed

**The ask.** "In this pipeline we use sefaria for various things. Since the project started, sefaria has come a long way … It now contains a lot of new content (including R Jonathan Sacks content) … Our R Sacks approach was also very clunky … can you evaluate how we use sefaria, what if anything is now accessible that might substantially improve our insights or make our content legitimately more interesting/richer (so not just another medieval commentator similar to ones we have), and what we'd need to do to incorporate it?" Mid-session: "FWIW, the methods section of ps 77 says 'Rabbi Jonathan Sacks References Reviewed: 4'."

**What was done.** An evaluation, measured against the live API at $0 (no model calls). The full write-up is `docs/plans/S391_SEFARIA_EVALUATION.md`; the probe scripts and reduced data are in `archive/S391_sefaria_probe/`.

1. **Inventory of today's use.** Psalm text and lexicon via `sefaria_client` (v1, unpinned default versions, baked into `tanakh.db`); 11 commentators via `commentary_librarian` (v1, one request per commentator per verse, 10 s timeout, no retry); the liturgy harvest into `liturgy.db`; the fact checker (the only v3 user); and Sacks from a static 7 MB JSON built in Session 68 (no API).
2. **The catalogue and the links.** `/api/index` (6,610 works) and `/api/links/Psalms.N` for all 150 psalms (125,838 links). Medians per psalm: midrash 70.5, Hasidut 50.5, Kabbalah 26, thought 19.5, Musar 19, Targum 13, Talmud 11.5, halakhah 10. English share: Talmud 97%, midrash 62%, Kabbalah/thought 47%, Hasidut 24%.
3. **Ps 77 read in full.** The prototype harvest gives 162 reception passages after dropping the anthologies (85 midrash, 22 Hasidic, 21 Targum, 12 Kabbalah, 10 thought, 6 Musar, 3 halakhah, 3 Talmud). Highlights: Sanhedrin 19b and the Targum on 77:16; Berakhot 59a (Shmuel's thunder) on 77:19; the Rema / Shelah / Toldot Yaakov Yosef / Tzofnat Paneach line on the crux 77:11 ("the change is in the receiver"); Midrash Tehillim's Habakkuk circle.
4. **Evidence that the writer needs it.** The Ps 27 guide attributes Vayikra Rabbah 21:4 (Rosh Hashanah / Yom Kippur on 27:1) to "later pietistic works". The Ps 76 (S385) guide cites the Targum through the Alshich as דְּחִיל alone, but the Targum reads נְהִיר דְּחִיל, both readings at once.
5. **The Targum.** Aramaic on Sefaria for all 150 psalms; English for only 35 (Cook / community).
6. **Sacks.** The links give 286 passages over 67 psalms (181 shared with the file). His siddur, Rosh HaShana / Yom Kippur mahzor and haggadah commentary (1,305 comments, 1.38M chars, CC-BY-NC) was downloaded and prototype-aligned to the psalms by Hebrew incipit and "Psalm N" mentions: about 92 psalms, with false positives. A Hebrew phrase search finds quotations that were never linked. After a rebuild, 105 psalms have something vs 56 today; Ps 77 has nothing.
7. **Rejected.** Steinsaltz on Psalms (running paraphrase; ©), Topics, sheets, manuscripts, web pages (not in the API), the anthologies.

**The Sacks count (fixed).** On a `--skip-micro` run, `_parse_research_stats_from_markdown` (five identical copies across the runners) set `sacks_count` to the number of "Rabbi Sacks" / "Jonathan Sacks" / "### …Sacks" strings anywhere in the bundle, provided "Rabbi Jonathan Sacks" or "## Rabbi Sacks" appeared anywhere. Ps 77 has no Sacks section, so the mentions came from elsewhere in the bundle (the Research Summary line "Rabbi Sacks references: 0" is one of them), and the result was 4. On Ps 23 the same regex gives 9 for 10 real excerpts. New: `sacks_librarian.count_references_in_bundle(markdown)` counts the `#### Reference N:` entries inside `## Rabbi Jonathan Sacks on Psalm N`; all five runners call it. Tests: `tests/test_methods_page.py` +3 (no section → 0; a real Ps 23 section → 10; every runner uses the shared function and none keeps the regex). Suite: 302 passed, 15 skipped in the cloud container (the skips need `database/tanakh.db` etc.).

**Second half: the author's decisions, then the build.** The author: *"I'm less interested in Kabbala and jewish-thought… I worry that a selection model will overdetermine what the writer agent ends up writing. are there SMART rules…? licensing: only for personal use… fine to use 76 and 77 as tests… are we able to create a fair comparison against what ran historically?"*; then *"am I right that we are STILL planning to pull the commentators we currently use…? why don't we have arm A as: fixed research bundle… arm B as: … WITH the new sefaria content… just ps 76 because of the cost"*; then *"yes, go ahead with 1,400. is the 350K budget still a good trim ceiling?"* and *"should we raise/remove the 350K cap?"*

1. **Selection rules, prototyped at $0 on Pss 76/77** (`archive/S391_sefaria_probe/rules.py`, `rules2.py`). v1 ranked by content (verse words reused outside the quotation, cue words) and dropped Sanhedrin 19b (per-verse cap), Berakhot 59a (שבגלגל: two prefixes) and the Hasidic line on 77:11 (paraphrase). v2 selects by kind and age (§3.1a of the doc), with a convergence rule for later readers; it keeps all three. Shipped as `src/data_sources/sefaria_reception.py` (CACHE_VERSION 2: entities unescaped; dates shown as Sefaria's ranges, ordered by midpoint, because "Tanchuma Buber c. 150" came from `[150, 750]`). Ps 76: 70 located → 19 kept (20.7K chars); Ps 77: 82 → 30 (32.7K).
2. **No historical baseline is fair**: Ps 77's guide rests on S387's synthesis discovery, cut at 14 observations by the old 64K cap and never re-run, plus a bundle with uncurated figurative material, a missing Ibn Ezra 77:9 and the lemma-based false LXX reading; Ps 76's synthesis discovery is complete but its bundle predates the S384 concordance fixes and radar, its echoes are legacy and its writer had no LXX. Hence paired fresh arms.
3. **Commentary librarian** (the author: keep the commentators, add retries): per-psalm fetch, 4 attempts, 30 s timeout, `PINNED_VERSIONS`, disk cache, a WARNING naming a lost commentator. First live comparison showed 3 differences on Ps 76:3 (Ibn Ezra, Radak, Malbim): partial English that the old per-verse endpoint served and "English = None" pinning dropped; then Ibn Ezra on 1:1 showed the old endpoint MERGED versions comment by comment (1 from Wikisource, 6 from the community translation). With the comment-level merge, all 660 verse-commentator pairs of Pss 1, 23, 27, 76 and 77 are identical to the old output.
4. **Targum** (`src/data_sources/targum.py`): all 150 psalms fetched; verse counts equal the Hebrew's everywhere (0 mismatches; Sefaria's Targum uses the MT numbering); English on 35. `MasterEditor.include_targum` adds `**Targum:**` (and `**Targum (English):**`) after `**LXX:**`; off, `_get_psalm_text` is byte-identical.
5. **Pipeline**: `--reception` (inserts the section into the research bundle file after step 2, before Sacks / Related Psalms; logs `[STEP 2+]`), `--targum`. Verified at $0: `--smoke-test` with both flags, and `--reception` on a reused bundle with every paid step skipped.
6. **Isolation**: `debug_paths.OUTPUT_ROOT` reads `PSALMS_OUTPUT_ROOT`. The forest writer's thinking, saved essay call and telemetry went to the production psalm folder whatever `--output-dir` said (S383 patched this by hand).
7. **Driver** `scripts/run_s391_reception_ab.py`: arm A as a pipeline subprocess (`--skip-macro`, production macro copied in); arm B on A's macro/micro/bundle with `--skip-micro --skip-lit-echoes --reception --targum`; production echoes dossier and debug dumps backed up and restored; refuses arm B if its bundle would cross 350K (one-sided trimming would confound the test). Dry-run verified with placeholder inputs.
8. **The 350K ceiling**: keep for now (doc §6a). It was sized for a 200K-token window; Opus 5.5 has 1M context, 128K output and a flat price (checked against the current API reference). It has never fired, and it guards cost and dilution (≈ $0.33/psalm per extra 100K chars). Revisit before Ps 78.
9. **Guards**: the section's `### Verse N — Work` headings match neither the forest writer's commentator count (`### ch:v — Name`) nor its verse finder (`### Verse N`), nor the fact checker's commentary sections (tested).

Tests: 329 passed, 15 skipped (+9 `test_commentary_librarian_fetch.py`, +14 `test_sefaria_reception.py`, +4 `test_targum.py`). **Not done**: the paid A/B (the author's machine; `NEXT_SESSION_PROMPT_session_392.md`) and the Sacks rebuild. Ps 77's guide was not re-rendered, because its files are on the author's machine; the doc's §4.5 gives the two-step repair. **Spend: $0.**

---

## Session 390 (2026-09-30): the methods page and the editors' report tell the truth; the pipeline's Septuagint is real Greek

**The ask.** "Continuing this work. Please address the items in the handoff" (`NEXT_SESSION_PROMPT_session_390.md`,
and S388's still-open `NEXT_SESSION_PROMPT_session_389.md`). Everything done was $0; nothing was run against a paid
API. The author's read of the new Ps 77 guide (§1), the SD↔writer cache check (needs the next paid psalm run) and
the author decisions (Opus proposer effort, the work-level register) are carried forward.

**1. The methods page was wrong in four places — all fixed.**
- *Echoes lines.* The tracker keeps a psalm's earlier `model_usage` keys, and `research_assembler` stamped
  `literary_echoes_pass_1/_3 = gemini / gpt-5.6-terra` into the bundle's "Models Used in Research" whenever echoes
  existed; `--skip-micro` copied those back over STEP 1b's keys. Now: `echoes_v3.methods_models()` (one definition)
  gives `echoes_proposal` / `echoes_locate`; `research_assembler` uses them when the dossier `is_v3_dossier()`
  (it opens with `DOSSIER_OPENING`); the pipeline's `_track_echo_models(tracker, "v3"|"legacy"|None)` clears every
  echoes key before setting its own (the `--skip-lit-echoes` branch now labels the canonical file by its shape);
  `_drop_legacy_echo_keys_if_v3` runs after STEP 2 in case a bundle re-adds them.
- *Labels.* The three renderers each carried the legacy pass labels; they now share
  `pipeline_summary.echoes_methods_lines()` (as S384 did for the concordance line). v3: "Echoes & Resonances
  (Proposal; the Master Writer selects)" and "(Locating Sources)"; legacy labels byte-identical; a v3 key wins.
- *Fact Check.* Popped from `model_usage` whenever the copy editor runs this run; re-set only if the fact check
  succeeds.
- *Concordance Searches: N/A.* `_parse_research_stats_from_markdown` now returns `concordance_per_query` (from the
  `### query (N external results…)` headings) and `shared_vocabulary_count` (the radar's "Closest single
  passages"); `--skip-micro` stores both. **Found while checking: the DOCX's summary renderer kept only the leading
  number of a Hebrew-bearing line**, so since S384 every guide's line read "Concordance Searches: 22" and dropped
  "word searches finding 514 matching verses, 181 of them quoted to the writer; 20 shared-vocabulary parallels…".
  Fixed in `document_generator._add_summary_paragraph` (the prose before the Hebrew breakdown is kept).
- *Ps 77.* Its stats were repaired once with the same helpers (backup `psalm_077_pipeline_stats.pre_S390.json`),
  the guide re-rendered ($0). Paragraph diff vs the delivered DOCX: exactly the four lines, nothing else.
  `Documents/…/Psalm 77.docx` replaced; the PDF copy was blocked (file open) — see the handoff.

**2. The editors' report on a run without `--fact-check`.** The intro now says "Two things checked or changed it…
**No fact check ran on this version of the guide**" (+ "the fact check saved beside it belongs to an earlier
version" when `_load` found a stale one); every fact-check row and section is dropped (contradicted, web,
unverifiable, supported, appendix, S387's without-report comparison, the post-copy-edit re-check sentence, which
only runs with the fact check); factual copy edits are listed as "made without a fact-check report" (Ps 77: 6,
incl. the Laetoli and grip-strength corrections). **Cost**: a resumed run continues the cost file, so the total is
every run of the psalm; the table now shows "Cost of this run (run 3…) $4.11" and "all 3 recorded runs $13.77",
labels every stage row with its attempt, and the copy-editor/fact-check rows take the LATEST stage (they took the
first: Ps 77 showed attempt 2's $0.555, not attempt 3's $0.535). The copy editor's model comes from the stats.
Rebuilt `output/psalm_77/psalm_077_editors_report.{md,docx}` (not copied to Documents, per the handoff).

**3. The LXX was lemmas (S389 handoff §3) — replaced with Brenton's inflected Greek.** Bolls.life's "LXX" is
dictionary forms: Ps 77:2 arrived as "φωνή ἐγώ πρός κύριος κράζω … καί προςἔχω ἐγώ" for "Φωνῇ μου πρὸς Κύριον
ἐκέκραξα … καὶ προσέσχε μοι". **It did harm**: Ps 77's micro research asks about "the LXX's psalmist-as-listener
reading" of 77:2 — "προςἔχω ἐγώ" read as "I attend", where the Greek says "He gave heed to me". Bolls has no other
Greek OT. New `src/data_sources/lxx_brenton.py`: Brenton's 1851 Greek (public domain, eBible.org `grcbrent`),
downloaded once (~5 MB zip) and cached at `data/lxx/brenton_greek.json` (gitignored; a fresh clone re-downloads on
first use). **Same numbering as Bolls for all 150 psalms (0 verse-list mismatches, checked live)**, heading = v.1.
`SefariaClient.fetch_lxx_psalm` uses it first and falls back to Bolls with a LEMMATIZED warning; the fact checker's
`get_lxx` returns `greek` + `greek_form` (Brenton's Greek for 33 books; Bolls lemmas, labelled, for Song of Songs
and the few Brenton's file lacks). **Finding, not changed: the WRITER never receives the LXX** —
`MasterEditor._get_psalm_text` emits Hebrew, English and phonetics only, though its prompt heading says "PSALM TEXT
(Hebrew, English, LXX, Phonetic)". The guides' inflected Greek (Ps 77: ἐμνήσθην τοῦ θεοῦ καὶ ηὐφράνθην) is the
writer's memory; lemma-form citations like Ps 57's "rendered the participle εὐεργετέω" (the LXX has τὸν
εὐεργετήσαντά με) came through the micro analyst. Whether to hand the writer the Greek is the author's call.

**Tests**: 310 pass (298 + 9 in `tests/test_methods_page.py`, + 2 in `tests/test_lxx_brenton.py`, + 1 in
`test_fact_checker.py`). 

**4. The author's decisions, same session.** "Make sure the writer gets the Greek from Brenton"; "never reuse a
work ideally would actually be 'never reuse a quotation'… in PRINCIPLE… fine for two psalms to quote Hamlet, from
different passages"; the Opus proposer stays as is.
- *The writer's Greek.* `MasterEditor._get_psalm_text` adds `**LXX:**` per verse (plus a one-line note naming the
  Greek psalm number); synthesis discovery builds its dossier head with the same method, so the SD↔writer cache
  stays byte-identical. Ps 77 adds ~2.2K chars. **Found: `get_lxx_psalm_number` was wrong for nine psalms** (MT
  10 → LXX 9 from verse 1; MT 114/115 → 113/114; MT 116 → 115 only; MT 146 → 146; MT 148–150 → 147–149). New
  `lxx_brenton.mt_to_lxx` / `lxx_to_mt` / `greek_by_mt_verse` map verse by verse (MT 10:1 = LXX 9:22, MT 115:1 =
  LXX 113:9, MT 116:10 = LXX 115:1, MT 147:12 = LXX 147:1); checked against tanakh.db and Brenton: all 2,526
  Greek psalm verses land on exactly one Hebrew verse; only MT 116:14 has none (the LXX lacks it; the writer sees
  "(no equivalent in the Septuagint)"). `fetch_lxx_psalm` (micro analyst) now returns Greek keyed by Hebrew verse;
  the fact checker's `get_lxx` maps each verse; `get_lxx_psalm_number` returns the chapter of verse 1.
- *Passage-level register* (`USED_WORKS_VERSION` 3). The extractor now returns `kind` (text / other), `passage`
  and `quote` (the guide's first 10–15 quoted words) with the WHOLE work's title. A text with a passage or a quote
  on record is used passage by passage; anything else (and a text only mentioned, e.g. a scientific paper) whole.
  Before locating, `register_hit` drops a candidate only on the same work at the same passage; `same_locus` was
  rebuilt after the collection showed its flaws (roman numerals unread: "Act V, scene ii" = "Act 4, scene 6" on
  'scene'; top-two-levels only: Horace Odes 2.14 lines 5–8 = lines 25–28): levels compared as far as both go,
  ranges must overlap. After locating, `repeated_quotation` drops a text whose cut passage contains a ≥ 6-word run
  of the register's quote (accents/case ignored). The proposers and the writer are told the passage rule
  (`PROPOSE_PROMPT`, the dossier's closing list, `forest_writer.S388_ECHO_EDITS` essay + verse sentences).
  `same_author` now tolerates name forms; `same_work` no longer matches on one stray shared word when a creator is
  missing ("Book of the Dead" had blocked Bialik's *Metei Midbar* in Ps 77's pool). **Pre-existing bug fixed**:
  `used_works` read side folders (`psalm_57_opus48`, `psalm_67_old`, `psalm_19_old`, `psalm_100_old`…) as
  guides, each overwriting its psalm's register entry; only `output/psalm_N/` counts now.
- *Register rebuilt*: $0.117 (gpt-6-luna), 363 entries from 46 guides; 320 passage-level, 43 whole. Ps 57 failed
  three times in the first pass ("incomplete", no output; a later probe completed) and was filled on the second.
  Over the whole collection the new rules flag exactly 8 real repeats (Gilgamesh XI in Pss 30/50, Sappho fr. 31
  in 39/55, Celan's "Psalm" 41/44, Szymborska 46/68, Amichai 49/61, Donne HS 14 51/62, Shamlou 54/63, Moses ibn
  Ezra 65/67) and allow every different-passage pair (Hamlet acts, Lear scenes, Horace odes, Baal Cycle
  columns, Akhmatova's Requiem sections). Replaying Ps 77's S389 pool at $0: the old filter dropped 3 (Dante
  *Inferno* V ×2, Bialik); the new one drops none.
- *Methods label*: "Echoes & Resonances (Locating Sources): gpt-6-luna" (the parenthetical was dropped at the
  author's request); Ps 77 re-rendered.

**Tests**: 314 pass (298 + 9 `test_methods_page.py`, + 2 `test_lxx_brenton.py`, + 1 `test_fact_checker.py`, + 4
`test_echoes_v3.py`). **Session spend ≈ $0.12** (register rebuild) + a $0.003 probe.

---

## Session 389 (2026-09-30): echoes v3 — a better, cheaper literary-echoes stage, resonances beyond literature, a register of used works, and the writer as the selector

**Parallel sessions.** This session ran alongside Session 388 (editor cost work) and started before S388 committed,
so its code comments, test names and design doc (`docs/plans/S388_ECHOES_V3.md`) say "Session 388"/"S388". It is
Session 389.

**The ask.** "Build a better and perhaps less costly literary echoes sub-pipeline… more apt and perhaps more
interesting and illuminating… we don't need be restricted to the models we use." After v3: author diversity as a
tie-break only; "I LOVE the idea of resonances outside literature… fine for there to be plenty." After reading the
v3 annotated report, seven points: (1) could proposers naming different sections of a work confuse retrieval? (2) a
Gemini judge beside Opus — the items the author liked most were Gemini's and the judge discarded them; (3) wants
the non-literary items in the guides; (4) "richer and stranger", freer association, any field; (5) ~1 Jewish/Hebrew
poem of the last 2,000 years; (6) judge for quality, humour, haunting, originality, not only aptness; (7) stop
reusing the same poem (Celan's "Niemand"). After v3.1 ("wow. I really liked the entries"): get the cost down — only
Opus 5.5 and Gemini 3.1 Pro proposing, counts proportional to the psalm, retrieve cheaply, hand everything to the
writer with targets (≥ 1 Jewish/Hebrew, ≥ 1 far per 5 verses, 0.5–1.5 literary-or-beyond per verse, space no
object); a register of used works, never reused; test on Ps 77 reusing the last run. Finally: is the methods page
accurate; document, commit, push.

**Diagnosis (the production pipeline, measured).** On Ps 77 the writer's best echoes (Hopkins ×2, Dickinson, on
vv. 3–7) came from its own memory: both poets are banned from the dossier by the author ledger (Hopkins 6 psalms,
Dickinson 8), and Dickinson was the generator's "Default bypassed" for 77:3–5. The bans kept apt echoes out of the
dossier, not the guides. The generator reads only the psalm text (no macro reading) and clusters by topic; the
writer framed several entries as opposites. Verification repairs quotations recalled from memory: 8–13 of ~20
entries corrected per psalm, 55–70% of a bill that rose from $0.85–1.05 (to Ps 72) to $1.18–1.41 (Pss 73–77).

**v3 (Pss 76, 77; $3.01).** Opus 5.5 + GPT-6 Sol + Gemini 3.1 Pro each read the psalm and the macro reading, name
the psalm's MOVES, and propose literature and "beyond literature" candidates with NO quotation (work, locus,
≤ 10-word anchor); an anonymised, shuffled pool; an Opus judge (aptness first, author ledger as tie-break);
retrieval. Every held-out answer surfaced unprompted: Byron's *Destruction of Sennacherib* (all three), the Iliad,
Sennacherib's prism, Herodotus 2.141 for Ps 76; Hopkins (all three), Dickinson, Cowper for Ps 77. Retrieval went
through three designs: luna COPYING the passage (bug: the fact checker's JSON parser reads the key `claims`, and a
schema keyed `items` parsed to zero records; then luna returned ONE line of a public-domain Hopkins sonnet — model
reproduction limits); substring page checks (false negatives on RPO's line-numbered Cowper, JavaScript pages);
finally **luna LOCATES (≤ 3 URLs + first/last line) and Python CUTS the passage from the page** (`html_to_lines`,
`extract_passage`, `plausible_passage` guards against page furniture). Ps 76 $1.17 vs production $1.18; Ps 77
$1.48 vs $1.41. The production dossiers and v3's pools do not overlap (Ps 76: 0 of 18; Ps 77: 4 of 19).
Weaknesses: the Opus judge kept 14/16 of its own proposals (Ps 77); every Gemini non-literary item the author
later liked (Chelyabinsk, the Illerup bog, Durkheim, tsunami drawback, the Kelvin wake, the Creation of Adam) was
discarded. A blind packet and an annotated report went to the author.

**v3.1 (Pss 76, 77; ≈ $5.3 incl. ~$0.5 unrecorded).** A Gemini judge beside Opus, merged deterministically (both
judges' picks first, then single picks alternating); both judges SCORE every candidate 0–5 on illumination, truth,
craft, interest, humour, haunting, memorable, originality, thought-provoking, with gates "true or fixable" and
"illuminates" (a fixable error is corrected, not rejected); a FAR-ASSOCIATIONS lane (abstract the move to a bare
pattern, find it in a distant field; each proposer gets its own random 15 of 203 fields); ≥ 2 Jewish/Hebrew poems
per proposer and ≥ 1 in the dossier; one locus per entry (the judge's `retrieve` is authoritative); a WORK-level
used-works register from the finished guides (luna, $0.11 once; 411 works in 47 guides; it found Hopkins's "I wake
and feel" already in Ps 43's guide, repeated in Ps 77's). Results the author loved (garden-path sentences, memory
reconsolidation, model collapse, Bach's mirror fugue, the watermark, the Mechanical Turk, FRE 803(5)), but $2.01 /
$2.66 a psalm, Ps 77's union reached 55 entries, and one Opus proposal was blocked by Anthropic's output content
filter (retry passed; the blocked stream never reached the tracker).

**v3.2 = production.** `EchoesV3Agent.run_for_writer`: Opus 5.5 + Gemini 3.1 Pro propose three lanes at
0.6 / 0.4 / 0.25 per verse each (`budgets_writer`); same-PASSAGE duplicates merge (`same_passage`; another passage
of the same work stays); the register filters; every candidate is located and cut; one retry; the whole unfiltered
dossier (`assemble_writer_dossier`, headings from `###`) goes into the research bundle, ending with the register
as "never quote or cite these". The forest writer's `ECHOES AND RESONANCES` sections carry the author's targets:
`forest_writer.S388_ECHO_EDITS` holds the (old, new) pairs applied to the approved S384–S386 texts; the pin tests
apply the same pairs to the archived approved texts and still require a byte-for-byte match. The register
(`data/literary_echoes/used_works/psalm_NNN.json`) is every work a guide quotes or cites as a comparison, but not the
psalm's own liturgical settings (v1 had filled it with "Yom Kippur Vidui", "Sefard Siddur"; `USED_WORKS_VERSION` 2);
382 works in 48 guides. Pipeline: `--echoes v3` (default) / `legacy`; STEP 1b writes the canonical echoes file;
on `--skip-micro` the reused bundle's echoes section is replaced (`replace_literary_echoes_section`, ending at the
next `## ` because the old dossier has its own `---` rules); every echoes call goes into the pipeline CostTracker.

**Ps 77 test** (`--skip-macro --skip-micro --reuse-synthesis-discovery`, no fact check; old guide archived to
`archive/psalm_77_S387_guide/` and kept in Documents as `Psalm 77 (S387).pdf`): **$4.11**. Echoes $1.22 (Opus
$0.65, Gemini $0.23, locate ~$0.34; 47 candidates 22 / 15 / 10; dropped by the register: Dante's *Inferno* ×2 (Ps
40), Bialik's *Metei Midbar* (62), Halevi's *Yom le-yabbasha* (51)); texts: literature 17/22, beyond 14/15, far 9/10.
Writer $2.29 (cache write 251K vs 231K; the bigger dossier ≈ +$0.08); citations $0.07; copy editor $0.54 (edits
mode, 17/17 applied; 15 changes, one correcting a far-association fact). The guide used ~20 literary-or-beyond items
(target 11–32), exactly 4 far (floor 4: Laetoli, memory reconsolidation, Bach's Contrapunctus 12, catastrophic
interference), *Yedid Nefesh*, and no register work (0 Hopkins/Dickinson/Celan/Larkin).

**Editors' report fix.** A run without `--fact-check` left S387's `fact_check.json` in place and the report paired
its 316 claims with the new copy edit. A fact check older than `print_ready.md` is now ignored (test). Still open:
the report's intro and cumulative "cost of the whole run" on such a run.

**Methods page (the author asked).** Four lines are wrong on the new Ps 77 guide — echoes "Pass 3: gpt-5.6-terra",
the legacy pass labels, "Fact Check: gpt-6-sol" with no fact check, "Concordance Searches: N/A" — from stale
`models_used` keys and the known `--skip-micro` gap. Causes and a fix sketch: `NEXT_SESSION_PROMPT_session_390.md`.

**Tests**: 298 pass (21 in the new `tests/test_echoes_v3.py`; 3 new/updated in `tests/test_forest_writer.py`).
**Session spend ≈ $12.5.**

---

## Session 388 (2026-09-29): editor cost work — Sol's price, OpenAI cache writes, an edits-mode copy editor, free lookups, and a dossier cache shared by synthesis discovery and the writer

**The ask.** After reading the Ps 77 editors' report ("EXCELLENT"): can the editors cost less — more caching? why so
many fact-check tokens? are the lookup errors a concern? Then four items: (1) can synthesis discovery safely share the
writer's cache, and how fragile is it; (2) optimise the copy editor; (3) improve the free lookups; (4) correct the Sol
price. Then "1. yes 2. now 3. don't bother" (build the shared cache; make edits mode the default now; don't rebuild the
Ps 77 report), and finally: document, commit, push, and watch the cache on the next psalm.

**Where the fact check's money goes (Ps 77, measured).** Stage 1 (gpt-6-sol, local) was $1.42 of $1.57: uncached input
247K tokens ($0.49), visible output 40K ($0.40), cached replay 1.38M ($0.28), reasoning 25K ($0.25). Rounds were
already batched (4–11 per chunk, ~8 lookups a round). Replaying all 315 lookups at $0 showed they returned only ~86K
tokens; the uncached input is first-sight text (six opening prompts ~115K + lookups ~86K + fed-back output ~40K), so
there was no more caching to find inside the fact check. Chunk 1 (the essay) carried all 148 commentator entries
(92K chars) and was replayed 12 times: 30% of the stage. Measured but not built: scope evidence to the commentators a
chunk names (~$0.10) and a one-line format for supported records (~$0.08).

**Pricing (item 4).** OpenAI's pricing table lists gpt-6-sol at $2 / $0.20 cached / $10 as STANDARD; its only promo
footnote reads "GPT-5.6 Sol's promotional pricing is available at least through November 21, 2026" — a different model
($4/$20). S384 had pinned it on gpt-6-sol, so every "at durable rates" figure since doubled the fact check. Row
corrected; `INTRO_PRICING` entry removed; `editors_report` now shows a saved promo flag only if the model is still in
`INTRO_PRICING`. The same table has a **cache writes** column: OpenAI's caching guide says GPT-5.6 and later bill a
write at 1.25× input, implicit or explicit, reported as `input_tokens_details.cache_write_tokens` (inside
`input_tokens`). A two-call gpt-6-luna probe confirmed it (first call: 7,466 of 7,469 tokens written). New
`openai_usage.split_input_tokens(usage) -> (fresh, cached, write)` for both API shapes; wired into the fact checker
(`_empty_usage` gains `cache_write`; `_price`, `_bill_tracker`, the per-stage table), figurative curator and question
curator (chat.completions — both had also billed cached input at the full rate), literary echoes pass 3 (`price_call`,
`_record`), and the copy editor. `cache_write` rows: gpt-5.6-terra $2.50, gpt-6-sol $2.50, gpt-6-luna $0.125
(`cache_write_1h` the same: OpenAI has one write rate). `price_tokens(cache_write_tokens=)`. Tests: vendor-aware
multiplier test, GPT-5.6+ rows must bill writes, Sol pinned at $2/$10 after the old expiry, split shapes. On Ps 77 the
old accounting missed ≈ $0.12 of the fact check. Also seen: `gpt-6.1-sol` now exists at $2 / $0.10 cached / $10.

**Free lookups (item 3).** 29 of 315 Ps 77 lookups had failed: 13 guessed siddur/machzor refs Sefaria rejects (400 on
non-leaf nodes), 5 asked Sefaria for the Septuagint, 8 named works Sefaria lacks or spells differently, 3 were absent
commentary entries. Cost was negligible; recall was not — C61 (Ne'ilah placement), C63 (Ta'anit Esther selichah), C65
(Shir HaYichud), C71 (Shimush Tehillim) passed as supported with no basis, and C50 went to the web and came back
unverifiable. The prayers were on disk: `data/liturgy.db` (1,123 prayers, 5.4M chars, exact Sefaria refs, service
order). New in `fact_checker.py`: `search_liturgy` (Hebrew phrase → consonantal match with a ~600-char passage; a name →
matching prayers, best partial match when no prayer has every word; each hit names the prayers before/after it in its
service; the AI-written catalogue descriptions are not returned), `lookup_text` answers a liturgy.db ref from disk,
`_text_not_found` routes a failed ref (Septuagint → get_lxx; liturgy → search_liturgy; else Sefaria's `/api/name`
completions, texts only), `get_lxx` (Bolls.life: Brenton's English aligned by verse counts + the Greek, which is
LEMMATIZED — flagged), a 404 commentary entry reads "no entry … he most likely does not comment on this verse", and
`shared_evidence(psalm=)` puts the psalm's text first in every chunk with a note that the guide numbers verses as the
Hebrew does (closes S386's verse-number item). Replaying the 28 distinct failures: each now returns the right next step;
`search_liturgy("אזכרה אלהים ואהמיה")` finds Ps 77:4 in the Ashkenaz Ne'ilah "Sanctification of the Day" beside the
Thirteen Attributes — exactly C50/C61. Not yet measured in a paid run.

**Copy editor (item 2).** Full mode re-typed the whole guide (~19K of 21K output tokens) to make 29 changes. New
"edits" mode: `EDIT_LIST_FORMAT` goes LAST in the user message (after the report) and overrides the system prompt's
output section; the system prompt is byte-identical (its hash test untouched) and full mode's user message is unchanged
(tested). `apply_edit_list` (pure): FIND must occur once (verbatim, else modulo whitespace and quote/dash style); a
numbered line inside a FIND is not a new change; anything else is left undone and marked "NOT APPLIED: …" in the
change's line; the result is handed on as the same "corrected text + ## Changes" a full reply would be, so the structure
check, reassembly, diff and editors' report are untouched; a reply that returns the full text anyway is used as in full
mode. Ps 77 with identical inputs: $0.449 vs $0.556, 337 s vs 542 s; output 5,261 vs 21,371 tokens, but reasoning 18,690
vs 9,728 (N=1); fact-check uptake identical (26/28 contradicted sentences changed, the same two left); 35/35 edits
applied verbatim. It made three good changes full mode did not (two ungrounded superlatives; "the last word of the first
half" for וְהַאֲזִין, which is in the second half) and one wrong one: it removed the dagesh in רָאוּךָ מַּיִם (77:17), which
the Masoretic text has. Hence `pointing_regression`: an edit that changes only Hebrew pointing is refused when the
original word pair is in tanakh.db (pointed, no cantillation; `masoretic_word_stream`, built once) and the
replacement's is not; replayed on the saved response it refuses exactly that edit. Default flipped to "edits" at the
author's word (`CopyEditor.DEFAULT_EDIT_MODE`); `--copy-edit-mode` (pipeline) / `--edit-mode` (run_copy_editor).

**Shared dossier cache (item 1).** Both stages build the psalm text, macro, micro, trimmed bundle and phonetics with the
same helpers from the same files, and in the same order; only SD's role line and headings differed. Now:
`forest_writer.shared_dossier` builds the head from `MASTER_WRITER_PROMPT_V4` itself and cuts it at
`### KEY INSIGHTS TO INCORPORATE` (`split_inputs`); SD sends [head][role text ("Above, under YOUR INPUTS…", derived from
`INPUTS_HEADER` with one word changed) + computed facts + framework + task]; the writer's first turn is
[head ⟨breakpoint⟩][tail: insights, SD observations, questions][essay instructions ⟨breakpoint⟩] — same text, cost-neutral
when nothing was shared. `model_effort.adaptive_thinking` is now the one thinking dict for both (the cache key includes
it; SD had omitted `display`). With `share_cache_with_writer` (pipeline: `--writer-prompt forest` and SD model ==
writer model) SD puts a breakpoint on the head and a thread sends `max_tokens=0` keep-alives every 200 s once the stream
has begun, plus one at the end if the last read is > 120 s old; SD's billing now includes cache fields (`_bill`). The
writer logs whether its head hashes equal SD's. Verified at $0 on Ps 77: heads byte-identical (349,179 chars), the SD
observations land in the tail. `scripts/run_synthesis_ab.py` updated to `_stream_call`'s new return.

**The paid test missed.** `EXPERIMENT_s388_shared_cache.py 77`: SD wrote 214,085; the first keep-alive WROTE 214,084;
the end-of-run keep-alive wrote again; the writer probe wrote 240,192 and read 0 — $5.78 against ≈ $2.5. The one-token
difference pointed at trailing whitespace; `cache_whitespace_probe.py` ($0.31) confirmed that **the API trims trailing
whitespace from the last block of a message**: a head ending in "\n\n" sent alone is one token shorter than the same head
followed by any block (which reads fine), and an rstripped head reads when sent alone. Fixes: `split_inputs` rstrips the
head (the whitespace opens the tail; the writer's text is unchanged); a keep-alive miss (`cache_creation_input_tokens`
> 0) stops all further keep-alives, including the end-of-run one that had ignored it. Not yet re-run end to end. The
dossier-first SD prompt itself: 31 complete observations, finished normally at 65,276 output tokens (S387's run was cut
at 14 by the old cap), S387's main finds re-found plus new ones — one run, descriptive.

**Code**: 275 tests pass (250 + 25: 13 lookups/edits-mode/guard in `test_fact_checker.py`, 7 shared cache in
`test_forest_writer.py`, 4 pricing in `test_prompt_caching.py`, plus the adjusted promo-stage test).
`docs/plans/S386_FACT_CHECK_COST.md` known limits updated. Records in `archive/psalm_77_S388_cost/`.
**Session spend ≈ $6.54** (copy-edit test $0.45, SD with the failed cache $5.78, whitespace probe $0.31, OpenAI usage
probe < $0.01).

**Next**: `docs/plans/NEXT_SESSION_PROMPT_session_389.md` — on the next psalm run, read the SD keep-alive and writer
cache lines; also the edits-mode log line, the free lookups in the editors' report, and the lemmatized-LXX question.

---

## Session 387 (2026-09-29): Opus 5.5 everywhere, the forest writer in production, Ps 77 end to end with an editors' report

**The ask.** (1) Codify Opus 5.5 in every position that used an older Opus; (2) make the S384–S386 "forest" prompt
the master writer; (3) run Ps 77 on the updated pipeline with the S386 fact check + copy edit, with detailed telemetry
(every fact evaluated, which model ruled, what was looked up and found, what was checked for free, what it cost).
Deliverables: (a) a DOCX of the guide with the writer's thinking as an appendix; (b) a separate readable
fact-check/copy-edit report. Mid-run the author asked for a more economical print layout ("it can be a PDF").

**Opus 5.5.** `MacroAnalyst.DEFAULT_MODEL`, `synthesis_discovery.DEFAULT_MODEL`, the writer default in both runners
(`--master-editor-model` choices gain `claude-opus-5-5`), and the runners' `macro_mdl` now follows
`MacroAnalyst.DEFAULT_MODEL` rather than a literal. `MasterEditor.discover_cross_verse_observations` took a hard-coded
`"claude-opus-4-8"` default; it now resolves SD's own default. Effort `high` from `model_effort.py` (S383 had already
verified the macro/SD call shapes on 5.5). `test_every_model_the_pipeline_can_select_is_priced` lists 5.5.

**The forest writer, ported** — `src/agents/forest_writer.py` (pure: texts, `extract_inputs_block`,
`essay_instructions`, `verse_instructions`, `first_turn`, `replayable`, `check_structure`, `check_essay`, `assemble`)
and `MasterEditor._call_forest_writer` (calls, keep-alive, retries, cost, captures). One code path: the V4 prompt is
built exactly as before and only its INPUTS block (the S384 cut) is sent. The approved texts were lifted from the trial
scripts with `ast` (no retyping) and three Ps-76 tokens made variables (psalm number; the commentator count, twice);
for Ps 76 both texts reproduce the archived prompts byte for byte, and tests pin that. `writer_mode` on `MasterEditor`
(`--writer-prompt forest|v4`). Call 1's full content is saved (`psalm_NNN_forest_essay_call.json`, keyed by a hash of
the first turn) so a failed call 2 never pays for the essay twice; a finished run marks it done so a deliberate re-run
gets a new essay. Captures: `…_master_writer_v4_thinking.txt` (both parts, headed) plus
`…_forest_essay_thinking.txt` / `…_forest_verses_thinking.txt`; telemetry in `psalm_NNN_writer_calls.json`. Effort `max`
is refused. `MasterEditorSI` overrides `_perform_writer_synthesis`, so SI stays one-call (on 5.5).

**Telemetry and cost.** Fact checker: every function call is traced with its args and a one-line summary of what came
back (`summarize_tool_result`), every web action with its query (`_web_action`), the gathered passages with their page
checks, the evidence pre-fetched per chunk, per-call usage/cost/status; written to `psalm_NNN_fact_check_telemetry.json`.
Every record gets `checked_by`. `CostTracker`: `add_charge` (non-token fees in every total; web search now billed),
`snapshot`/`record_stage` (per-stage rows with promo vs durable cost), `load_dict` (continue a saved cost file),
`notes`; `to_dict` emits the new keys only when present. The runner brackets every paid step. New
`src/utils/editors_report.py` builds `psalm_NNN_editors_report.{md,docx}` at $0: an at-a-glance table, the editors'
roles, the cost tables (per stage, inside the writer, inside the fact check, promo prices), every contradicted claim
with evidence, suggested fix, ruling model and whether/how the copy editor acted (exact whole-sentence test, closest
final sentence, matched log entry), the web claims with page checks, the unverifiable list, the copy editor's full log
with untagged factual edits and UNVERIFIED notes flagged, the $0 checks, the supported claims, and an appendix of every
lookup. Rendered through `DocumentGenerator`'s Hebrew-aware paragraph code plus tables.

**Compact layout (the author's paper request).** `DocumentGenerator(compact=True)` is the default: body 10.5 pt
(Hebrew +1), 0.75″ margins, explicit spacing halved, block-quote indents narrowed, tables fitted, no forced page
breaks, a hairline under H2, the methods block in two 8-pt columns, and the writer's-reasoning appendix in two 8-pt
justified columns with small-caps run-in labels. Ps 76 test: 25 → 16 pages. `export_pdf()` saves a PDF through Word
via PowerShell COM (no pywin32/docx2pdf here); the pipeline writes one beside the DOCX. `run_docx_only.py` gains
`--standard`, `--no-appendix`, `--pdf`. `writer_reasoning_parts()` lives in `document_generator.py`.

**Ps 77, run 1** (`--fact-check --delay 30`): macro $0.2993; literary echoes $1.4141 (a stale
`exclusion_source_files` log line made the step LOOK failed after the dossier was written — fixed in both runners; one
Tchernichovsky entry kept unverified after an incomplete verifier response); micro + bundle $1.2576, **but the
figurative curator's phase 2 timed out three times** (gpt-5.6-terra, high, non-streamed, SDK default 600 s) and the
bundle fell back to uncurated figurative output; Sefaria timed out on Ibn Ezra 77:9. Synthesis discovery $2.1934 —
**in=228,354, out=64,000: it hit `max_tokens` and ended inside observation 15**. Writer $2.1951: essay 135 s, $1.3792
(cache write 230,824, out 11,253); verses 364 s, $0.8159 (cache read 230,824, write 0, out 35,693); structure clean;
essay 1,963 words, liturgy 670, verses 7,974. Citation check $0.0759. **Fact check crashed**: chunk 4/6 (vv. 10–15)
returned JSON cut off at char 21,448; `json.loads` raised out of `_loop`, the other five chunks' 273 records were
lost, and — because the checker billed the tracker only at the end — so was its spend (est. $1.5–2.5). The copy editor
then ran without the report and timed out at 600 s; `_call_editor`'s own loop retries timeouts 3×, each with 2 SDK
retries (up to ~90 min). Run 1 was stopped; its cost file rebuilt from the exact per-stage `[COST]` lines (writer and
SD token-exact from `writer_calls.json` and SD's log line; macro/echoes/micro/citations dollars only) with notes.

**Fixes.** Curator client `timeout=1800, max_retries=1`; copy editor `timeout=1800, max_retries=0`; SD
`max_tokens=128000` + ERROR on `stop_reason == "max_tokens"`, and its log no longer claims `effort=max`. Fact checker:
`salvage_records` (complete records from a truncated answer), `_local_chunk_safe` (a truncated chunk re-checked in
halves; the superseded run stays billed), a failed chunk no longer sinks the others (`failed_chunks` in telemetry),
`check()` → `_check()` with `_bill_tracker()` on success AND failure, `expand_sentence` (non-supported records get the
full guide sentence — stage 1 writes six-word stubs for supported claims and a web-bound claim kept its stub through
the judge, so C2 reached the copy editor as "In 1773, on the edge of"). Resumed runs continue the cost file.

**Ps 77, run 2** (`--fact-check --skip-macro --skip-micro --skip-writer --skip-print-ready --skip-lit-echoes --delay 5`):
citations $0.1014 (1 issue: the Ps 57:9 fragment in v.7); fact check $1.5678, 7 min — 316 claims (278 / 28 / 10), all
six chunks clean this time, 315 lookups (research search 136, verse 95, Sefaria text 51, Bible word search 23,
commentator 10), 19 claims to the web, 4 searches, 25 passages, 20 found on their pages, 2 pages unreadable; copy editor
$0.5554, 542 s (just under the old limit) — 29 changes, 26 tagged [FACT-CHECK], 0 untagged factual edits, 0 UNVERIFIED,
27 of 28 contradicted sentences changed (left: C175, v.10 בְּאַף "spelled exactly like" אַף), no citation mismatch
introduced. Contradictions included: Cowper "then severely depressed" (the hymn was written in prospect of the 1773
relapse), הָמָה as lions' growl (bears), אָשִׂיחָה "fourth" appearance (third), Rashi and the LXX on חַלּוֹתִי conflated,
Ibn Ezra's two readings of v.7 merged into one, Ps 42 and 77 "beside" each other in the Tikkun HaKlali (Ps 59 between),
"no fixed festival recitation" (Parshat HaChodesh; Sukkot days 3–6), the exact Italian of Iago's Credo.
**Measured total $9.66** (report shows $11.17 at an assumed durable GPT-6 Sol price).

**Report fixes after reading it.** A two-tag change-log entry (`[CITATION FIX] [FACT-CHECK] [7]`) was mis-parsed;
the rationale-on-its-own-line format had no "Why:"; web items were matched by (stub) sentence; tool names with
underscores rendered as italics; bundle commentary summaries showed the analyst's request line instead of the text
(the 10 commentator lookups in this run's telemetry were re-summarised at $0); list items rendered at 12 pt.

**Deliverables** (`Documents/Psalm study guide/`): `Psalm 77.docx` / `.pdf` (23 pp) and
`Psalm 77 - What the editors did.docx` / `.pdf` (60 pp). **Tests: 250 pass** (223 + 27 in `tests/test_forest_writer.py`).

**Open.** This guide lacks the curated figurative insights and SD observations 15+ (~$4.4 to redo SD + writer); the
methods page reads "Concordance Searches: N/A" after a `--skip-micro` resume; `liturgical_librarian`,
`question_curator` and macro's GPT path still use `OpenAI()` defaults; no with/without-report copy-edit comparison
(run 1's no-report arm timed out); the ab_writer_prompts A/B scripts vary V4, which production no longer uses.

---

## Session 386 (2026-09-29): the two-call writer ran; the fact checker from $4.87 to $1.83

**Repo.** S385 had run in the cloud on `claude/exciting-mendel-77ecwv`. Local `main` equalled `origin/main`, so it was
fast-forwarded to the branch (10 commits) and pushed at the end of this session.

**Two-call forest writer on Ps 76** (`scripts/s385_two_call_writer.py`): **$2.2471** (essay $1.0924, 97 s, cache write
185,595; verses_new $0.5253, 217 s; verses_F $0.6294, 274 s; both verse calls cache_read 185,595 / write 0). No keep-alive
needed. Structure OK. Metrics against K (S383 one-call guide): essay 1,446 / 2,158 (new) / 1,987 (F) words; liturgy 752 /
640 / 652; verses 6,261 / 5,029 / 5,666; notes 240–670 / 225–425 / 209–504; essay↔verse 6-grams 24 / 36 / 18; Greek in
4 / 3 / 1 of 13 notes. DOCXs copied to `Documents/Psalm study guide/`. The author: *"all quite good. I'm satisfied with our
approach"*, with one fix: **the reader-questions section**, retired from the pipeline long ago (production strips it when
no questions are supplied, `master_editor.py` ~1174) and re-added by S385's `VERSE_INSTRUCTIONS`. Removed from the
instructions, the output shape, `write_guide_files`, and the DOCX; `check_structure` now reports a questions section as a
problem. DOCXs rebuilt at $0 and re-copied; verified no questions paragraph remains.

**Probe A** (the S385 checker on the S383 guide): **$4.8748**, 992 s, 296 claims (264 / 25 / 7), 77 searches, 171 lookups.
PASS: the רשף plural sentence contradicted with Ps 78:48 לָרְשָׁפִים; Minchat Shai's undotted פ supported. A duplicate
record also marked the same sentence supported (its second half). Of 25 contradictions ~11 are real (Shabbat 88a's Ḥizkiya
as "King Hezekiah"; Lecha Eli before Kol Nidrei; נודע/נורא two letters; the piyyut quotation missing יָד לְ; "straight into"
the confession; Malbim's anger ≠ a proper name; Salem; Resheph "of the arrow"; the Targum has both light and fear…), some
pedantic (Edom's vowels, the metrical "Isr'el"), and **two false positives on the guide's deliberate אֱלֹקִים**. Cost:
uncached input $2.49 (1.25M), cached $0.65 (3.24M), output $0.97, search fees $0.77.

**The cost work** (all on Probe A; `archive/psalm_76_S386_fact_check_cost/`; table and reasoning in
`docs/plans/S386_FACT_CHECK_COST.md`):
- luna_baseline $0.59 (17 contradicted, 4 divine-name false alarms; misses web and rabbinic errors).
- staged_v1 (luna local → sol web → sol review) $1.39; 8 contradicted; luna marked 284 claims supported, trusted the
  bundle's liturgy summaries, never listed the Shabbat 88a sentence.
- sol_v2 (sol local, no bundle in context, bundle via tools) **$5.11**: 560 lookups, each output replayed on every later
  round; 70 claims to the web (103 searches). Best recall so far: Asaph's guild is Levite (Chronicles), not Josephite;
  Josh 14:15 is the Caleb story, the conquest refrain is 11:23; the Vilna Gaon and Edot HaMizrach Sukkot customs
  conflated; the selichah is BaHaB, not pre-Rosh-Hashanah; the zemer is a 10th-century composition, not Hasidic; Don
  Giovanni's line precedes the sinking.
- sol_v3 (a 72K-char shared evidence block: all 92 commentator entries, 52K chars, + 56 cited verses) **$5.86**: local
  $2.07 (3.15M cached replay), web $3.79 (122 searches; 959K tokens of search results at Sol's input rate).
- Gemini 3.1 Pro as web judge (grounded, `high`): $1.28, **5 searches for 71 claims**, the rest from memory; reversed the
  Kol Nidrei catch. Gemini 3.8 Flash as gatherer: $0.08 but **no grounding metadata at all**, passages from memory;
  probe: 3.8 Flash/3.5 Flash/3.1 Pro (low) do not search, `gemini-3-flash-preview` does (4 queries). Gather-only probe with
  the new page check: 33/71 claims with a passage really on its page; `RECITATION` blocked batches.
- v4 (per-chunk evidence, triage, compact supported, luna gather + page check + sol judge) $3.16: local $1.59, gather
  $1.12 ($1.01 of it the fee on 101 searches), judge $0.45. 18 contradicted.
- **v5 (shipped) $1.8293**: strict triage (24 to the web), ≤ 1 search per claim (13 searches), smaller lookups. Local
  $1.56, gather $0.15, judge $0.12. 22 contradicted, ~17 real; passed "King Hezekiah" this run (caught by three others).
- v6 (v5 at `medium`) $1.42: 12 contradicted, half the catches, one false alarm (Hebrew vs English verse numbers).

**Code.** `src/agents/fact_checker.py`: staged `check()`; `LOCAL_INSTRUCTIONS` / `GATHER_INSTRUCTIONS` /
`WEB_JUDGE_INSTRUCTIONS` / `REVIEW_INSTRUCTIONS` / `WEB_INSTRUCTIONS` (direct gpt web path); `DIVINE_NAMES_NOTE`,
`MATERIALITY_NOTE`; `LOCAL_SCHEMA` (adds `needs_web`), `FINAL_SCHEMA`, `GATHER_SCHEMA(_STRICT)`; `merge_stage_results`
(an unreviewed or unmatched claim never keeps a stage-1 contradicted), `claims_block`, `commentary_entries(verses)`,
`chunk_verses`, `cited_refs`, `shared_evidence`, `search_bundle` (Hebrew on consonants), `lookup_text`, `quote_on_page`,
`fetch_page_text` (pypdf for PDFs), `verify_sources`; `_gemini_web` (kept, behind the page check); per-stage and per-tool
accounting in `meta.stages`. `validate_records(allowed=…)`. `cost_tracker.py`: `gpt-6-luna`, `gemini-3.8-flash` (+ its 2026
promo in `INTRO_PRICING`). `run_fact_checker.py`: `--web-model`, `--review-model`, per-stage print.
`run_enhanced_pipeline.py`: STEP 5a¾ log line. `pypdf` installed in the venv. **223 tests pass** (10 new).

**Spend ≈ $28.5**: writer $2.25; Probe A $4.87; luna $0.59; staged $1.39; v2 $5.11; v3 $5.86; Gemini Pro web $1.28;
Flash web+judge $0.49; probes ≈ $0.3; v4 $3.16; v5 $1.83; v6 $1.42.

**Open.** `--fact-check` still default OFF. Essay-F test and the with/without-report copy-edit comparison not run. Web-search
fees are outside CostTracker. GPT-6 Sol's durable price is an assumption (OpenAI's page lists $2/$10 as standard). Next
(author): the whole updated pipeline on Ps 77 with an editors' telemetry report and full cost tracking —
`docs/plans/NEXT_SESSION_PROMPT_session_387.md`.

---

## Session 385 (2026-09-28): the author's blind read of the essay trials; the two-call forest writer (built, not run); the copy editor and fact-checking

**Author's verdict (blind)**: best F, C; middle I=J<K<H<D; weaker A, E, B, G. Key and analysis:
`archive/psalm_76_S384_essay_trials/AUTHOR_READING_S385.md`. The three forest essays by Opus 5.5 (F, C, D) took the top three
places. Same model, effort and inputs as I (P0), so the instructions made the difference, with one confound: P1's word band
is 1,200–2,000 vs P0's 800–1,400. Every Sol essay is middle or below. None of the top three used a dossier echo, while all
five that did are in the lower half; the top three's outside material (Sennacherib's prism, Herodotus 2.141, Byron) is
about the same night. Commentator mentions rose (3 → 6–8) under the demoted-commentator prompt, and F slipped on Rashi 76:11:
it presents one continuous reading (fury → praise, *and thereby* the rest restrained, Mishnaic תחגר) as two alternatives and
drops Rashi's real alternative (girding). F's thinking had it right. P2's first readings passed Opus's material to Sol
(H's Byron); the radar showed no effect in essays. Both Opus arms thought similarly (8.1–10.2K output tokens at `high`).

**One call or two**: two. They cost ≈ $2.15 with a 5-minute cache vs ≈ $1.90 for one (1-hour ≈ $2.70; uncached ≈ $2.60);
the case is quality. The Opus 5.5 facts used were checked against the bundled claude-api reference: preserved thinking
(Opus 5.5 reads its own replayed blocks; edits to earlier turns invalidate them); a cache entry lives from the START of the
request that wrote or read it; cache reads 0.05×, 5-minute write 1.25×, 1-hour write 2×; `max_tokens: 0` keep-alive with
the same thinking and effort, no stream.

**Built**: `scripts/s385_two_call_writer.py`, with `VERSE_INSTRUCTIONS` (8,377 chars), variants **new** (replays call 1's
thinking) and **F** (text only), a structure check (it catches the S383 `**Verse 2.**` liturgy line on K), metrics vs K
(verses 6,261 words, notes 240–670), and a compact reading DOCX through the production `DocumentGenerator` with
`TanakhDatabase` stubbed from the inputs block. $0 tests: `--dry-run` (the prefix is identical across calls; estimate
≈ $3.1) and `--selftest-docx` (K renders with all sections, divine names modified, and the appendix). **Not run: the
container had no `ANTHROPIC_API_KEY`.** LibreOffice here would not load any DOCX, so there was no visual render check.

**Copy editor**: GPT-6 Sol vs gpt-5.4 is about ±$0.2/psalm. The Terra findings argue against switching on price.
Lookups are possible three ways: the bundle, our own function tools, web search. Proposed, not built: a separate
fact-check pass with evidence, the copy editor correcting facts only from it, and the $0 citation verifier re-run after the
copy edit. Plan and probe cases: `docs/plans/S385_two_call_writer_and_fact_check.md`. Next: `NEXT_SESSION_PROMPT_session_386.md`.

**Orchestration, and why nothing ran**: the author added the keys to the cloud environment. A child session started to
run the writer could not see `PSALMS_ANTHROPIC_API_KEY` and stopped before any paid call; it was archived. A second
child session built the fact check, and it DID see `OPENAI_API_KEY`, so cloud environment variables work and the
Anthropic key was most likely saved under another name. It ran a $0.23 smoke test, which caught the S383 "only other
plural use" error with Ps 78:48 evidence and marked Herodotus 2.141 supported from Rawlinson. It then made two Probe A
attempts, one aborted because a bare `pytest` run had left an EMPTY `database/tanakh.db` (fixed: `usable_db`,
`pytest.ini`). It was then redirected, through a trigger fired into it, to finish with no further spend, and it pushed `src/agents/fact_checker.py`, `scripts/run_fact_checker.py`, the copy-editor
`supplementary_prompt` path (the prompt is byte-identical with no report, tested), the S383 `_reassemble` split fix,
`--fact-check` in `run_enhanced_pipeline.py` (default OFF, with the $0 citation re-check after the copy edit) and tests
(`pytest tests/`: 199 passed, 14 skipped at commit 30646cc, re-run in the parent session), plus `docs/plans/S385_FACT_CHECK_RESULTS.md`. The author continues LOCALLY (VS Code;
`.env` keys). The writer runner now loads `.env` and reads `PSALMS_ANTHROPIC_API_KEY` first: in a cloud session a plain
`ANTHROPIC_API_KEY` would also be visible to Claude Code itself.

**Spend**: ≈ $1.18 of OpenAI, all by the fact-check child (≈ $0.95 of it estimated, since aborted calls return no usage);
`archive/psalm_76_S385_fact_check/ledger.json`.

---

## Session 384 (2026-09-28): the concordance was searching the wrong words and cutting Psalms out; echoes budget; overnight "forest" essay trials

**Trigger**: the author's review of Ps 76 arm B (Opus 5.5): (1) concordance counts differed between A and B, "have a look… could it use some renovation… are we selecting items that make good use of the concordance affordances?"; (2) literary echoes with SOTA models (later DEFERRED); (3) the writer skimped on echoes (~0.75/verse welcome, if good); (4) the writer "loses the forest for the trees" — plan prompt and model tests (Opus 5.5, GPT-6 Sol), run autonomously overnight. Follow-ups: implement the concordance and echo fixes; Opus 5.5 + GPT-6 Sol only (Fable/Astra too expensive); judges should describe, not rate; essays only, on B's materials.

**Session cost: ~$11.47** — essay trials $11.45 (of which **$5.23 was two Opus-5.5-max attempts that wrote nothing**), plus ~$0.02 of preflight calls. The concordance work, radar, packets and all measurements were $0.

### 1. Concordance
- **Why counts differ**: "Concordance Entries Reviewed" summed capped hit counts over whatever the micro analyst chose to search. Only 7 of ~25 queries were string-identical across A and B.
- **`בצר` (48 vs 74), the case the author spotted**: A's 48 were ALL lemma צר (foe / distress / Tyre); B's 74 = the same 48 + ~26 correct בצר verses (Gen 11:6, Deut 24:21, Judg 9:27), admitted only because B's micro listed `יבצר` as an alternate, which resolved to the right lemma.
- **D1, wrong-lemma resolution**: `_resolve_lemma` took the Bible-wide most frequent lemma for a spelling. Ps 76: בצר→צר, רדם→רדה, חמת→חמת (Hamath/wineskin), ענו→ענה, plus תודה for תּוֹדֶךָּ. **Fixed**: resolve against the source psalm's tokens first (exact surface → token whose lemma IS the query → prefixed form with ≤3 of ו ה ב כ ל מ ש), then fall back. Threaded through the librarian, `lemma_frequency`, and micro's root selection/dedupe.
- **D2, alphabetical truncation**: `ORDER BY c.book_name` + `LIMIT max_results` before sampling. מגן kept 4 of 19 Psalms verses; נצח 12/73; ענה 0/53; ירא 0/73; `רכב+סוס` lost Ps 20:8. The same truncation existed a second time in the librarian's "post-search filtering" (it walked the alphabetical list up to max_results). **Fixed**: no limits, `sort_canonically`, and a section-stratified display sample (`_allocate_slots`: Psalms floor 3, ≥1 per other non-empty section, rest proportional; pins kept). Each search header now has a "Where it occurs: Torah · Prophets · Psalms · Writings" line.
- **Consequence to know**: the ResearchAssembler COMMON_CAP (>120 external hits drops a single-word search) now sees TRUE totals and actually fires. `חמת`→חמה (122) is now dropped, instead of A's 39 verses of Hamath.
- **Validation** (`archive/psalm_76_S384_planning/validate_concordance.py` + output): A's and B's searches re-run through the fixed librarian (alternates unavailable, so counts are not strictly comparable where alternates mattered).
- **Methods line**: one helper, `pipeline_summary.concordance_methods_summary`, replaces three copy-pasted blocks in `document_generator`, `combined_document_generator` and `commentary_formatter`.
- **Affordances**: the finds that made B original are CLUSTERS of shared vocabulary; the LLM finds them only by guessing the right pair. **New `src/concordance/intertext_radar.py`** finds them exhaustively. It found, among others, Hos 1:7, Isa 43:17, Gen 49:17/24 and **Isaiah 31** ("Assyria shall fall by a sword not of man"), none of which either guide used. It is wired into every bundle.
- **Tests**: `tests/test_concordance_retrieval.py`, 21 tests.
- **Known limits**: homonyms share one lemma (no BHSA homonym markers); ~3% of tokens lack a lemma (סוּכּוֹ in 76:3, so `סוך` still resolves to "anoint").
- **Not done**: micro naming a word by verse position (mostly unnecessary now); semantic-field searches.

### 2. Literary echoes — diagnosed, deferred by the author
- **The pipeline optimizes novelty, not aptness.** The "Second Echo Principle" makes Gemini record the obvious echo as "Default bypassed" and then drops it. For Ps 76 it dropped Byron's *Destruction of Sennacherib*, the Iliad's "sleep of bronze" (Homer is fully banned), Rev 8:1, Ozymandias and the Magnificat.
- **Quality and cost**: 12 of 18 quotations were corrected by Pass 3, because the generator quotes from memory. Pass 3 is 69% of the $1.18.
- **The writer's usage**: 4 of 18 echoes, 0.3 per verse.
- Ranked ideas are in `docs/plans/SESSION_384_PLAN_concordance_echoes_writer.md` §2.3.

### 3. Echo budget (SHIPPED)
- **Why**: B's thinking self-capped echoes at "two or three in the commentary plus one in the essay" and trimmed public-domain poems (Trakl, Darío) to "a couple lines" over copyright.
- **Items 7 and 12 now say**: ~3 echoes per 4 verses across the guide, "a level to reach with GOOD echoes, not a quota"; 3–8 lines; public-domain works generously; modern works as the dossier supplies them; plus a context statement (published sources, private study).
- **Size**: 76,052 → 77,184 chars; SI derives correctly (+425).
- **Stated limit**: no prompt text was written to push a model into reproducing long in-copyright works verbatim.

### 4. Writer-prompt diagnosis
- **Where the prompt spends its words** (by section): commentator handling ~19.5K (26%; RULE 8b 15.4K is the largest single section); formatting and grammar presentation ~14K; prose anti-patterns ~11K; the essay's "what is the psalm doing" ~1.5K (2%); cross-domain insight 0.
- **Where the writer spends its thinking**: 55% (A) and 60% (B) of the summary text sits in paragraphs about commentators. B ran a psalm-wide Tier-1 ranking (paragraphs 7–30) and then re-ranked verse by verse while drafting (78–125), exactly as RULE 8b's "rank before you cut… COUNT THEM" instructs.
- **Where its reading goes**: the 205K bundle is 26.5% commentaries, 22% figurative, 19% concordance. No input is an experiential reading of the poem.

### 5. Overnight essay trials ($11.45, 52 min)
- **Harness**: `scripts/s384_essay_trials.py` (dry-run verified that the rules section is byte-identical to B's, and that the P0 task delta is exactly +1,132 = the echo edit; B's reader-question stripping preserved).
- **Arms**: P0 (production, essay only), P1 (the "forest" rewrite, `P1_INSTRUCTIONS`), P2 (P1 + two research-free first readings + the radar). Opus 5.5 high ×2 on P1, max ×1; GPT-6 Sol high ×2 on P1, xhigh ×1; P0 and P2 once per model at high.
- **Outputs**: descriptive notes from both models on blind letters, an ideas map, and counts. Packet: `Documents/Psalm study guide/Psalm 76 - Essay trials (S384).docx` (64 pp) + reasoning companion (10 pp).
- **Observations (descriptive; the author judges)**:
  - P1/P2 essays introduced material no P0 essay had: Sennacherib's prism and the Assyrian royal-radiance claim, Herodotus 2.141, the Black Obelisk, Aeschylus' *Eumenides*, J. L. Austin, combat-freeze psychology.
  - Byron's poem (discarded by the echoes pipeline) appeared in 4 essays from the models' own knowledge.
  - Both first readings found the silence structure independently.
  - The radar's best finds did not appear in any P2 essay.
- **Model facts**:
  - **Opus 5.5 at effort MAX wrote nothing**: 2 × 128,000 output tokens of reasoning, ~19 min and $2.61 each; a third attempt was content-filtered.
  - GPT-6 Sol at high reasons only ~2.5–5K tokens and writes 1,000–1,700 words (Opus ~1,900–2,050); at xhigh it reasons ~7.5K.
  - Cached extra essay: ~$0.24 Opus, ~$0.08 Sol.
  - GPT-6 tokenizes B's inputs at ~129K tokens vs Opus's ~181K.
  - One Sol call returned `incomplete` with zero usage and succeeded on retry.

### 6. Other code
- **Pricing**: `gpt-6-sol` row (the durable $4/$20 is an ASSUMPTION) + an `INTRO_PRICING` promo ($2/$10) through 2026-11-21.
- **Writer guard**: `MasterEditorV2._call_gpt_writer` refuses `gpt-6-*`, because chat.completions with `max_tokens=16000` and no reasoning effort would silently cripple it.
- **Test**: `test_intro_rates_keep_the_anthropic_cache_multipliers` made vendor-aware.
- **192 tests pass.**

### Watch
- No guide has been generated on the fixed concordance, the radar, or the echo budget.
- The "forest" prompt lives only in the trial script, essay-only.
- Next decisions are the author's, after reading the packet.

---

## Session 383 (2026-09-24): Opus 5.5 A/B on Psalm 76 — the lift came from synthesis discovery, and the price cut is outrun by output volume

**Trigger**: the author — *"Opus 5.5 is out! I'd love to do an A/B on ps 76, the last psalm we ran, where we swap out the places where opus is in used with 5.5, high thinking. I'd like to compare the output with the current output in terms of style, quality of writing, compellingness of writing, originality of content, etc etc. Please run only those elements of the pipleine that NEED to be run to re-run the opus elements. please generate a 'B' complete DOCX. don't overwrite anything."* Mid-turn: *"also compare cost"*. Follow-up: *"can you append the psalm_076_master_writer_v4_thinking (for the B run) to the docx? also, please format the docx elegantly so that it requires less paper to print"*.

**Session cost: ~$5.79** — arm B pipeline $5.7833 plus a $0.008 access smoke call. The print edition was $0.

---

### 1. Design of arm B

| Stage | Arm A (production, 2026-09-17) | Arm B |
|---|---|---|
| Macro | `claude-opus-4-8`, effort high | `claude-opus-5-5`, effort high |
| Synthesis discovery | `claude-opus-4-8`, effort high | `claude-opus-5-5`, effort high |
| Master writer | `claude-opus-5`, effort high | `claude-opus-5-5`, effort high |

**What had to re-run.** The macro feeds the micro analyst, which issues the research requests, so changing the macro forces a new micro pass and a new research bundle, then SD → writer → print-ready → citation filter → copy editor → DOCX. **Literary echoes do not depend on anything upstream**, and its step writes the *canonical* `data/literary_echoes/psalm_076_literary_echoes.txt` — so B skipped it and read A's.

**Opus 5.5 API differences checked before spending anything** (from the claude-api skill's migration guide):
- **Default effort is `medium`**, one level below Opus 5's `high`. `model_effort.py`'s substring ladder already mapped `opus-5-5` → `high` via `"opus-5"`, but it is now listed explicitly: a miss here would *downgrade* the model, not leave it at its old behaviour.
- Thinking **cannot be disabled** (`disabled` and `budget_tokens` both 400); forced `tool_choice` 400s. Macro, SD and writer all send `{"type": "adaptive"}` and no tools — no change needed.
- `THINKING_DISPLAY_MODELS` already matched via `"opus-5"`; the summarized-thinking capture worked (52K chars).
- A live smoke call (`adaptive` + `display: summarized` + effort high) confirmed account access before the $5 run.

**Pricing verified live** on Anthropic's pricing page: **$4 / $20**, 5-min write $5, 1-h write $8, **cache read $0.20 = 0.05× input**. That is a second exception to the 0.1× rule (after Fable 5.1's 0.025×), so the correct row fails `test_cached_input_is_never_free` and the model is named in `CACHE_READ_MULTIPLIER_EXCEPTIONS` — the Session-382 discipline, reapplied.

### 2. "Don't overwrite anything" took more than `--output-dir`

Three writers ignore the output directory:
1. `debug_paths.thinking_file()` always resolves to `output/psalm_76/` — the writer **and** copy-editor thinking captures would have overwritten A's. The driver patches `debug_paths.psalm_output_dir` at runtime (it is looked up at call time by `thinking_file`, so the patch takes).
2. `output/debug/{master_writer_v4,synthesis_discovery}_{prompt,response}_psalm_76.txt` and `copy_editor_response_psalm_76.txt` are single shared slots. Backed up before, copied into `_opus55_B/_debug/` after, and restored, with md5 verification.
3. Literary echoes (skipped, above).

A **7,178-file md5 manifest** over `output data Documents docs src scripts tests database logs` before and after the run showed exactly the five expected debug slots changed plus new log files — `tanakh.db` included, despite the `Database schema created` log line.

### 3. Cost

| Stage | A in / out | A $ | B in / out | B $ |
|---|---|---|---|---|
| Macro | 4,926 / 4,261 | 0.13 | 4,928 / 10,459 | 0.23 |
| Synthesis discovery | 164,932 / 24,508 | 1.44 | 178,827 / 46,330 | 1.64 |
| Writer | 187,958 / 34,770 | 1.81 | 208,573 / 54,930 | 1.93 |
| **Opus subtotal** | | **3.38** | | **3.80** |

- **Output tokens +76%** (63,539 → 111,719) against a **20% per-token cut**. At Opus 5 rates B's volume would have cost $4.76.
- Input +10% on SD/writer from a bigger bundle and a bigger observations block (SD file 18.7K → 32.0K chars).
- Downstream re-runs: micro (Sonnet 4.6) $0.53 → $0.66, because a larger macro produced more research requests (concordance entries 529 → 828); liturgical $0.18 → $0.14; copy editor $0.65 → $0.62.
- Full run: B $5.78 without literary echoes, which puts it near $6.9 production-equivalent against A's $6.42 — **≈ +$0.5/psalm (+7–8%)**. A's figurative-curator cost was not logged separately, so the echoes share is estimated.
- Wall-clock is not slower: B's SD took 440 s and its writer ~8.7 min (A's writer ~10.7 min).

### 4. Quality — read in full, both arms

Honest framing: one reader, one psalm, and a whole-pipeline swap (B has its own macro and bundle), so the comparison cannot attribute a gain to the writer alone. See `SESSION_372_TRANSLATION_SLOT_AND_JUDGE_VARIANCE.md` on single-judge readings.

**Originality — B, clearly.** Verified parallels in B that A lacks: Hosea 2:20 (the same bow/sword/war list broken, followed by *sleep*, with Israel sleeping there and the invader here); the Song at the Sea reversed (Exod 15:3 *"man of war"* → the breaker of מִלְחָמָה; also explains the 7th-of-Pesach custom); Isa 37:33 (*there*, arrow, shield, turned from negative to positive); Josh 14:15 *"the land had rest from war"* split across the two panels (מִלְחָמָה before the first Selah, אֶרֶץ… שָׁקָטָה at v. 9); Deut 4:36 as the diction behind the Talmud's Sinai reading of v. 9; Ps 10:9's lion in its covert seizing the poor, inverted (*"the one lair whose lion hunts the hunters"*); Pss 9–10 answered point by point; Song 4:8 as evidence for the MT's טֶרֶף; the Minchat Shai masoretic list filing סֻכּוֹ beside a lion's lair and a torn-down booth; Zech 14 and Ezek 38–39 as the actual Sukkot haftarah logic (A explained the custom by pun alone); the ד/ר single-letter frame נוֹדָע → נוֹרָא.

**Architecture — B.** One controlling thesis — *no one in the psalm ever says "we"* — runs from the first paragraph through "who holds the verbs" to the Covenanters coda (*"They sang a poem in which no human being fights, and then they fought"*). A's essay has more threads and a weaker spine.

**Prose — A.** Longer, more rhythmic periods; more pathos; better aphorisms (*"Assyria was a licensee"*; the hands that cannot be found becoming the hands that bear tribute). B is more didactic — three H2 subheads inside the essay, ~9 bulleted lists, inline glosses for lay readers — clearer, less literary.

**Length flat**: 7,692 vs 7,525 English words; B's intro shorter (1,529 vs 1,771), verses longer (5,976 vs 5,567).

**Accuracy**: B has one overclaim (*"Every other lion in a covert hunts the helpless"* — Jer 25:38's lion is God) and one properly flagged conjecture (Gen 49:24). Concordance spot-checks against `tanakh.db` confirmed מִגַּעֲרָתְךָ ×2 and the רִשְׁפֵי form claim.

### 5. The lift is upstream of the writer

Grepping both arms' synthesis-discovery files for B's distinctive finds: Hosea (A_SD 0 / B_SD 6), Exod 15 (0/7), Isa 37:33 (0/2), Josh 14:15 (0/2), Pss 9–10 (1/8), Deut 4:36 (0/3), Zech 14 (0/6), Song 4:8 (0/4), the absent "we" (0/4), Gen 49:24 (0/4). **Nearly all of them originate in B's SD output**; the writer added only a few (Ps 121:4, 1 Sam 26:12). A's own distinctive dîn//mišpāṭ legal-formula finding likewise came from A's SD. SD is the stage the pipeline deliberately pins to Opus 4.8 "for cost". **Next arm: SD-only on 5.5, A's macro and bundle held fixed (~$2).**

### 6. Pipeline defects surfaced (not model defects)

1. **`CopyEditor._reassemble` misfiles liturgical labels.** It splits the corrected text into intro/verses at the first `^\*\*Verses?\s+\d+`. B's writer labelled its liturgical key verses `**Verse 2.** In Nusach Sefard…` (Opus 5 used `**v. 2 — …**`), which matches, so Key-verses and Practical Kabbalah were filed under verse commentary in `copy_edited.md`. The copy editor's own displacement warning fired, and `_extract_sections_from_copy_edited`'s RECOVERY moved 3,280 chars back, so **the DOCX was correct**. Fix: anchor the pattern to a header alone on its line. Queued as a separate task, not done here.
2. **The gpt-5.4 copy editor introduced four defects into B**: it changed the writer's correct *"the only other occurrence of the form רִשְׁפֵי is Song 8:6"* into the false *"the only other plural use of the noun"* (Ps 78:48 לָרְשָׁפִים is plural), mangled two quotation marks, and added a redundant sentence at v. 5. The raw writer text had none of these. A shows the same quote-mangling pattern, so it is a copy-editor behaviour, not an arm difference.

### 7. Print edition of the B guide ($0)

`Documents/Psalm study guide/Psalm 76 (B - Opus 5.5).docx` was rebuilt through a `DocumentGenerator` subclass (`archive/psalm_76_S383_opus55_ab/build_compact_B.py`), so Hebrew/RTL, divine-name handling and quote blocks are the production code paths; **nothing in `src/` changed**.
- Letter, margins 0.75″ sides / 0.7″ top / 0.65″ bottom; body 10.5pt Aptos with Hebrew at +1pt (the house ratio); explicit run sizes scaled by 10.5/12; paragraph spacing halved; quote indent 0.5″ → 0.35″; psalm table widened to the text block.
- The two forced page breaks were removed (after the psalm table, and before the methodology).
- H2 gets a grey hairline rule; headings keep with their next paragraph.
- Appendix: *"The Master Writer's Reasoning"*, with a one-line caveat that it is a summary, not a trace, and predates the copy edit. 126 paragraphs at 9pt in two columns, closed by a continuous section break so Word balances the last page.
- **Guide 25 → 15 pages; with the appendix, 25 total.** Verified by Word `ExportAsFixedFormat` + `pdftoppm` renders of pages 1, 2, 6, 15, 16 and 25.
- Pre-existing and left alone: the concordance-entries line in the methodology renders Hebrew/Latin in scrambled bidi order (in the original too).

### Files

- `src/utils/cost_tracker.py` — `claude-opus-5-5` row.
- `src/utils/model_effort.py` — explicit `opus-5-5 → high`, with the `medium`-default rationale.
- `tests/test_prompt_caching.py` — `claude-opus-5-5: 0.05` in `CACHE_READ_MULTIPLIER_EXCEPTIONS`. **171 tests pass.**
- `archive/psalm_76_S383_opus55_ab/` — README, both drivers, and both arms' macro, SD, raw writer response, thinking, copy-edited guide, copy-edit changes, cost and stats JSON.
- Outputs (gitignored): `output/psalm_76/_opus55_B/`. Deliverable (untracked, like the other guides): `Documents/Psalm study guide/Psalm 76 (B - Opus 5.5).docx`.

### Watch

- **No production default moved.** The author is reading both guides before deciding.
- If 5.5 is adopted anywhere, **pass effort explicitly**, and budget for output volume rather than the per-token cut.
- The thinking-capture and `output/debug/` collision across A/B arms is still **unfixed in `src/`** — worked around only in the driver.
- The copy editor's damage to a correct concordance claim is worth a look independently of the model question.

---

## Session 382 (2026-09-17): A promo that became permanent walked past the safeguard built to catch the opposite failure

**Trigger**: the author, three items in one message — (1) *"I recently read the output of ps 74. a concern - nearly all of the v7 commentary recapitulated what had already been stated in the essay. what happened there?"*, corrected one turn later to *"I MEANT that the repeat between v7 and the essay was in ps 75, not 74. sorry! 75 seems much more egregious."*; (2) *"have the running costs of any of the models changed since we last hard coded their costs into our cost calculator?"*; (3) *"are there any zero-cost opportunities to move to more capable models that we have NOT already tested?"*

**Session cost: $1.5526** — one live A/B, two arms. A third run died before any API call at $0.

---

### 1. The pricing audit

Checked every row in `src/utils/cost_tracker.py` against the live Anthropic, OpenAI and Google pricing pages. **No model that has ever billed in a saved run is mispriced** — all nine (`claude-opus-5/4-8/4-7/4-6`, `claude-sonnet-4-6`, `gpt-5.1`, `gpt-5.4`, `gpt-5.6-terra`, `gemini-3.1-pro-preview`) still match. Two rows were wrong, and one of them was wrong *that day*.

#### `claude-sonnet-5` — wrong at read time, not merely latent

The row held the durable $3/$15 behind an `INTRO_PRICING` override carrying $2/$10 "through 2026-08-31". The override's own design note explains the direction:

> Encode the promo rate in the row and the table silently goes wrong on the day the promo ends... Encode the durable rate and the override simply STOPS APPLYING on its own. The failure mode is self-healing.

That reasoning covers exactly one failure mode. **The event that occurred was its mirror image: on 2026-08-10 Anthropic made $2/$10 the standard price and cancelled the scheduled 2026-09-01 increase.** Anthropic's platform pricing page now carries an explicit note saying so. Against *that*, the self-healing direction heals **into** the wrong number and then sits there silently — from 2026-09-01 until this fix, `resolve_pricing("claude-sonnet-5")` returned $3/$15, a **50% over-report on both axes**, verified by running it.

Corrected all six fields (input 3.00→2.00, output/thinking 15.00→10.00, cache_read 0.30→0.20, cache_write 3.75→2.50, cache_write_1h 6.00→4.00) and emptied `INTRO_PRICING`, keeping the mechanism and recording the lesson in place: **an expiring override is only half a safeguard; when an expiry passes, the durable row has to be re-verified.** An expiry that fires unattended is indistinguishable from one that fired correctly.

Blast radius is zero dollars — `claude-sonnet-5` appears in no saved cost JSON across 33 runs — but it is one flag from live as `literary_echoes_agent.SECOND_GEN_MODEL`, and it falsifies the row's own comment that a decision made on promo economics *"unmakes itself on 2026-09-01"*. Sonnet 5 is now permanently 33% cheaper on output than Sonnet 4.6.

#### `gemini-2.5-pro` — 140% over-stated on input

$3.00/$12.00 against a real $1.25/$10.00 (≤200k tier). The two fields commented *"(approximate)"* were **Anthropic-shaped guesses** — a 10% cache read and a 25% write markup — applied to a vendor that prices neither way. Google bills context caching by storage-time, so `cache_write` is now 0.00, matching how `gemini-3.1-pro-preview` was already encoded. Latent: the only caller is `synthesis_writer`'s liturgical-librarian path.

#### `claude-fable-5-1` — the row that correctly breaks a test

Added, and its cache read is **$0.25/MTok = 0.025× input**. Fable 5.1 and Mythos 5.1 are the only models on any vendor we use that are not 0.1×; Anthropic footnotes it explicitly. Session 377's `test_cached_input_is_never_free` asserts `cache_read == 0.10 * input` on **every** row, so writing this row honestly makes that test fail.

Fixed in the test, via a named `CACHE_READ_MULTIPLIER_EXCEPTIONS` set — not in the row. Relaxing the assertion to `cache_read > 0` would have restored green while discarding the precise check that caught the original Session-377 bug.

#### Verification

Re-priced all **33** saved cost JSONs under the old and the new table: **0 disagreements**, so no historical figure moves. Four files' stored totals do not reconstruct under *either* table — Ps 70–72 carry the pre-Session-373 terra over-report that Session 377 documented and deliberately chose not to retro-edit. **171 tests pass** (169 + 3 new, 1 rewritten).

Two comments were also upgraded from caveat to measurement: `gpt-5.4`'s long-context boundary, which Session 377 called *"not stated on OpenAI's pricing page"*, is **272K**, with input 2× and output 1.5× for the whole session past it. The encoded $5.00/$22.50 figures were correct, and the copy editor at ~29K input has an order of magnitude of margin. Terra's $4.00/$0.40/$18.00 long-context tier is confirmed too.

Session 377's test that pinned the live Sonnet 5 promo (`test_sonnet_5_intro_pricing_expires_on_its_own`) was rewritten against a **synthetic** model. A test that reaches into `INTRO_PRICING` for a real model asserts two things at once — that the mechanism works, and that a particular promotion is still running — and when the second changed, it failed for a reason unrelated to what it was protecting.

---

### 2. Psalm 75 verse 7 — and why Psalm 74 verse 7 is a different problem

The author first reported this on Ps 74, then corrected to Ps 75. Both were examined, and they fail for **opposite reasons** — only one is a real defect.

**Ps 74 v7 was starved.** It has **5** commentator entries, the fewest of any verse in that psalm (others run 6–10), and of those five, two are masoretic minutiae and two argue the same word-order transposition. The writer's thinking capture shows it working through them and discarding: *"Alshich on שלחו באש in verse 7 (they struck with a spear while it burned) feels thin, so I'll skip it. Minchat Shai notes on verse 7 about the unusual lamed... are masoretic minutiae—skip those too."* The result is 245 words, second-shortest of 20 notes. Its three paragraphs each carry genuinely new evidence (Judges 1:8, the miqdash/mishkan pair, Lam 4:11 / 2:4) but all three land on the essay's thesis sentence.

**Ps 75 v7 is the inverse: it had material and the essay spent it first.** 8 commentator entries, at the psalm's median. The essay carries a labelled section — **"The crux that is the hinge"** — that is entirely verse 7 and does the evidence-room job there: the kamatz argument, Norzi/*Minchat Shai*, the Tanchuma, and the missing-north/Zaphon observation with Ps 48:3. The writer planned it that way; from the thinking capture:

> ...mapping the structural pattern of actor migration and the absence in verses 9-10, **using verse 7 as the hinge with support from Minchat Shai and Tanchuma**, examining the הלל quarantine...

Four of the note's six paragraphs then restate the essay, two near-verbatim:

| essay | verse-7 note |
|---|---|
| "A rabbinic reading and a Masoretic vowel arrive at the same verdict from opposite directions." | "Two independent instruments, a vowel point and a midrash, returning the same verdict." |
| "The consonants keep the landscape in view… the fourth item on the list turns out not to be a place at all." | "the consonants keep the mountains standing there… The fourth item looks like one more landscape and turns out to be the thing the landscapes were supposed to supply." |

**The Tanchuma is quoted identically in both** — כל הרים שבמקרא הרים חוץ מזה שהוא רוממות. Only Ibn Ezra's anti-astrology reading and Ezekiel 26:7 are new. The essay also runs **4** bold section headers against the prompt's "no more than 2-3" (Ps 74's has 1).

#### Three detectors, three null results — reported, not buried

Built and ran corpus-wide over 865 verse notes across 65 guides:

| detector | Ps 75 v7 | corpus |
|---|--:|--:|
| English 4-gram overlap with its own essay | 2.1% | median 0%, top-25 runs 8–17% |
| shared Hebrew quotations (unpointed) | 1 | — |
| shared named sources | 5 | — |

**Ps 75 v7 does not crack the corpus top 12 on any of them.** Every sentence was reworded, so the repetition lives at the level of *argument structure*. No regex or n-gram gate will find this — the same conclusion Session 380 reached about superlatives.

#### The fix, after one rejected proposal

My first proposal was a copy-editor category, on the reasoning that the copy editor already receives `intro_body` and `verses_body` concatenated in a single call (`copy_editor.py:769`), so it would cost no extra API call. **The author rejected it and was right**: *"the copy editor won't (and shouldn't) rewrite an entire verse's commentary."* A note that re-argues its own essay needs **replacing**, and minimal local change is the copy editor's entire discipline.

The author's counter-proposal — tell the writer not to repeat — turned out to be **already in the prompt three times, all three of which lost on Ps 75**:

- **line 536** is a *test* ("not a rehash of the essay"), and the note passed it on the letter: it did contain new material.
- **line 538** offers *"either skip it or approach it from a completely different angle"*. **Neither remedy exists at a crux.** You cannot skip v7 — the reader arrives wanting to know what הָרִים means — and there is no other angle, because the essay took the vowel *and* the midrash, the only two witnesses there are.
- **line 643** says *"add a NEW angle on it"*. Phrased as **add**. The writer added.

**Every existing rule is about what to ADD. None grants permission to DECLINE to re-establish** — and the counter-pressure is strong, because leaving a verse's crux unexplained reads as a coverage failure. A fourth prohibition would be the fifth instance of a rule already losing, against the standing prior that additions to `master_editor.py` produce the opposite of restraint.

The prompt already contained both missing pieces and never connected them: **line 561** (*"COVERAGE IS ALREADY DISCHARGED... A phrase you pass over in silence is not a gap"*) is the premise that makes deferral safe, but is scoped to phrases within a verse; **line 271**'s *"pure deferral"* worked example is scoped to routine facts with no payoff, which no writer would apply to the psalm's central crux.

Fix **(a)**, the author's choice of the two offered — two sentences replacing line 643's final clause:

> If a verse was central to the essay's argument — if its crux WAS your hinge — do not re-establish what the essay established: point back to it in a single sentence and spend the whole note on what the essay could not use. COVERAGE IS ALREADY DISCHARGED by the translation line, so passing over an argument the reader has just finished reading is not a gap; and a note that arrives at the essay's own conclusion by a second route has written the essay twice, however fresh its wording.

**75,697 → 76,052 chars (+355).** SI derives correctly (`SI − V4 = 425 = len(SI_SECTION)`), so one template edit covers both pipelines. **Un-A/B'd — no psalm has been generated on it.** Ps 75 is the natural test case; its production run seeds the `base` arm at $0 via `ab_seed_base_from_pipeline.py`, one arm ~$2. If an exemplar is ever added, `WRITER_PROMPT_POSITIVE_EXEMPLARS.md` warns it must not be mined from the psalm being tested on.

---

### 3. Zero-cost model upgrades

| move | rate | status |
|---|---|---|
| **beta reader** Sonnet 4.6 → Sonnet 5 | −33% both axes | **free, untested** |
| micro Sonnet 4.6 → Sonnet 5 | −33% both axes | tested twice, not adopted (below) |
| macro + SD Opus 4.8 → Opus 5 | same *rate* | **not** same cost |
| copy editor gpt-5.4 | — | nothing available |
| literary echoes Gemini 3.1 Pro | — | still Google's GA flagship |

The **beta reader** is the only genuinely free untested move. One trap: it passes no `thinking` config, which means OFF on 4.6 but **adaptive ON** on Sonnet 5 — it needs an explicit `thinking={"type":"disabled"}`.

**Macro + Synthesis Discovery → Opus 5** is same-rate but not same-cost: Opus 5 emits ~1.71× the output tokens (measured on the writer), and sizing that against real runs gives **+$0.48–0.59/psalm, 6–8% of a run**. Still the author's open agenda item (c) from Session 371; worth an A/B, not free.

The **copy editor** has no zero-cost upgrade. Its only cheaper-and-newer option was terra, settled and rejected on quality (`COPY_EDITOR_TERRA_FINDINGS.md`); above gpt-5.4 ($2.50/$15) the lineup jumps to gpt-5.6-sol ($5/$30) or gpt-6-astra ($10/$50), and gpt-5.6-luna ($0.20/$1.20) is the small tier, not an upgrade.

---

### 4. The Psalm 76 micro A/B

Baseline is the production Sonnet 4.6 run already on disk, so only the arms cost money. Stages 1–2 only (Stage 3 is not a Sonnet call). Full record: `archive/psalm_76_S382_micro_sonnet5_ab/`.

| | Sonnet 4.6 | S5 `max` | S5 `xhigh` |
|---|--:|--:|--:|
| **cost** | **$0.5298** | $1.2079 `+128%` | **$0.3447 `−35%`** |
| wall clock | not recorded | 26.6 min | 6.4 min |
| input tokens | 22,402 | 29,289 `+31%` | 24,331 `+9%` |
| output tokens | 30,841 | 114,932 `+273%` | 29,604 `−4%` |
| **JSON bytes** | **37,045** | 36,951 `−0%` | 27,523 `−26%` |
| lexical insights | 29 | 51 `+76%` | 43 `+48%` |
| lexical detail (chars) | 16,637 | 15,826 `−5%` | 11,277 `−32%` |
| **figurative flags** | **27** | 26 `−4%` | **11 `−59%`** |
| interesting questions | 10 | 16 `+60%` | 12 `+20%` |

**Verdict: keep Sonnet 4.6.** This replicates Session 362's conclusion — *"you cannot get cheaper AND richer at once"* — on a second psalm, under permanent pricing.

#### My own estimate was 3× wrong, and the doc now says so

I quoted the author **+$0.22/psalm** for `max`, taken from the Ps 65 record's intro-pricing column. On Ps 76 the same setting at the same rate cost **+$0.68** (+128%). The per-psalm premium does not generalise across psalms, and `SONNET5_MICRO_AB_FINDINGS.md` now carries an explicit warning not to quote one from a single psalm again.

#### Three things Ps 65 could not show

1. **`max` buys thinking, not content.** 114,932 output tokens produced a *marginally smaller* JSON (36,951 B) than 30,841 did (37,045 B). `budget_tokens` is removed on Sonnet 5, so at `max` adaptive thinking is uncappable — a 0% content return on a +273% token spend.
2. **The insight count is re-cutting, not new ground.** Classifying all 51 against the baseline's phrase coverage under consonantal normalisation: **73% re-cut ground 4.6 already covered** (81% at `xhigh`). Where 4.6 writes one dense entry on מְעוֹנָה carrying three proof texts, Sonnet 5 writes three thinner ones. That is why insights rise 76% while lexical detail falls 5% — and it confirms the Session-362 doc's own diagnosis that Sonnet 5 *"follows length instructions literally and defaults terse."*
3. **`xhigh` collapses the figurative axis, 27 → 11.** Session 362's table has `—` in that cell, so this is new. It is structural, not a parse failure: per-verse counts are `[0,1,1,1,1,1,1,0,1,1,1,1,1]` — floor-level compliance at one flag per verse, against 4.6's 2–3.

**Ps 65's quality headline did not replicate either**: `max` doubled figurative flags there (13 → 27); flat here (27 → 26).

#### Two checks that came back clean — do not re-investigate

- **Cantillation is not a regression.** `max` emits te'amim in **84%** of `phrase` fields against 4.6's **0%** (`xhigh` does not). Tested rather than assumed: `hebrew_text_processor.normalize_for_search` neutralises it at both the `voweled` and `consonantal` levels, which are the levels the concordance searches. Cosmetic only.
- The `figurative` drop was verified per-verse before being reported, precisely because a 59% fall is the shape of a parse failure.

#### What genuinely improved

~8 of `max`'s 14 new phrase targets are real finds, 4 of them LXX-grade, and `xhigh` keeps 6 of the 14 — including **πρός τὸν Ἀσσύριον** (v1), an LXX-only superscription plus and the earliest datable link of Ps 76 to Sennacherib's 701 BCE campaign, which 4.6 missed entirely. Also **ἑορτάσει** (v11, LXX read תַּחְגֹּר as חגג not חגר, defusing "wrath that praises"), **וּמִי־יַעֲמֹד לְפָנֶיךָ** (v8, double-vocabulary overlap with Nah 1:6), **וַיְהִי** (v3, wayyiqtol amid timeless perfects), and **כׇּל־סְבִיבָיו** (v12, verbatim Ps 89:8). Filler in the remainder: `סֶלָה` twice, `{פ}` the petuchah.

**Caveat:** four of the eight are LXX, and the LXX budget is still **not** biting (RULE 8b caps it at ≤2 verses in 5; Ps 27 measured 64%). Richer LXX raw material may push that the wrong way.

#### The lever still worth pulling

Session 362's own *"if revisited"* item 1 — a **model-gated density nudge** to `DISCOVERY_PASS_PROMPT`'s WRITING-DENSITY block — is now the single most promising untested option. Every Ps 76 failure is terseness, not incapacity: `xhigh` found 6 of the best new targets while emitting one figurative flag per verse. If a density instruction buys 4.6-level depth at `xhigh`'s −35% and 4× faster wall clock, that is the win the investigation was originally after. Must be model-gated so 4.6/production stays byte-identical.

#### Method note

The A/B runner does **not** modify production code. It shims `client.messages.stream` to apply the two Sonnet 5 migration changes the Session-362 doc documents, and each arm's `shim_log.json` records that they fired exactly once: Stage 1's `thinking={"type":"enabled","budget_tokens":32768}` → `{"type":"adaptive"}` with `max_tokens` raised to 128000, and Stage 2's absent `thinking` → `{"type":"disabled"}`. The `xhigh` log also shows `effort_was: max` → `effort_now: xhigh`, proving the arms differ only in effort.

**A gotcha already documented and hit anyway:** `MicroAnalystV2`'s default `db_path` is `data/tanakh.db` while the populated 87 MB DB is at `database/tanakh.db`. The Session-362 doc's reproduction notes state this exactly; I ran before reading it. The run failed before any API call, so it cost $0 — but it cost a cycle, and it is an argument for that doc's existence.

---

### Files changed

- `src/utils/cost_tracker.py` — Sonnet 5 corrected, Gemini 2.5 Pro corrected, Fable 5.1 added, `INTRO_PRICING` emptied with the lesson recorded, gpt-5.4 long-context boundary measured
- `tests/test_prompt_caching.py` — `CACHE_READ_MULTIPLIER_EXCEPTIONS`; `test_no_model_is_on_expired_introductory_pricing`; `test_sonnet_5_is_priced_at_its_permanent_rate`; the promo-mechanism test rewritten against a synthetic model
- `src/agents/master_editor.py` — `RULE 3 RELATIONSHIP TO INTRODUCTION` crux-deferral clause (+355 chars)
- `docs/plans/SONNET5_MICRO_AB_FINDINGS.md` — Session 382 replication box, pricing basis marked superseded, per-psalm premium warning, lever 1 strengthened
- `archive/psalm_76_S382_micro_sonnet5_ab/` — both arms, baseline, costs, shim logs, scripts, README

**171 tests pass.**

---

## Session 381 (2026-09-10): Every quoted Hebrew line had been printing its own full stop at the head of the sentence

**Trigger**: the author, on the Psalm 74 DOCX — *"have a look at the docx output for ps 74. for quotations, the hebrew punctuation is usually at the beginning rather than the end of the sentence. please fix."*

**Session cost: $0. No API call was made.**

---

### The bug

`DocumentGenerator._segment_by_script` walks text character by character and puts every non-Hebrew character into an LTR run. On a line that is *nothing but* quoted Hebrew — a poem line, a piyyut colon, a liturgical clause — that splits the sentence's own terminal `.` / `,` / `;` / `?` off into its own LTR run.

Word's bidi engine then resolves that mark at the **paragraph's LTR level** and draws it at the **right edge** of the RTL island. The right edge of an RTL island is where its **first** word sits. So the mark prints against the head of the sentence and reads as if it opened it.

`_add_primarily_hebrew_line` has documented this exact hazard since it was written — *"segmenting it in an LTR paragraph would split the punctuation into its own LTR run and make Word reorder the cola as separate islands"* — but it only fires on lines carrying a **sof-pasuq**, and **not one** of the affected lines has one. The guard existed and the traffic went around it.

### Word's own measurement API lies about bidi order

The first two rounds of diagnosis used Word COM's `Range.Information(wdHorizontalPositionRelativeToTextBoundary)` against the delivered `Documents/Psalm study guide/Psalm 74.docx`. It is a **caret** position, not a glyph position:

- it reported the comma on the **correct** (left) side of a Hebrew word in a case the rendering proves is drawn on the right;
- it reported the **first character of every paragraph** at the left margin regardless of direction;
- in a controlled two-variant probe it gave near-identical numbers for two variants that in fact render on opposite sides.

Screenshots of the rendered page were tried next and were **not decisive** either — Hebrew glyph order cannot be read reliably off an image at page zoom.

**Ground truth came from the PDF.** `ExportAsFixedFormat` the DOCX through Word, inflate the content streams with `zlib`, and read the `Tm` / `Td` / `TJ` operators directly (~40 lines of pure Python, $0). Hebrew and Latin runs carry different font resources, so "which side is the mark on" becomes a coordinate comparison rather than a judgement:

| Psalm 74 p.18 y=416.76 | Hebrew run | the period |
|---|---|---|
| before | `/F4` x=108.05 | `/F9` **x=155.83** — a separate run, to the RIGHT |
| after  | `/F4` x=108.05 | glyph `0011`, the run's **leading** glyph |

That is Amichai's `בְּעֶרֶב שַׁבָּת.`: the period was printing after `בְּעֶרֶב`, the first word, not after `שַׁבָּת`, the last. The same read found the other four: p.18 y=386.28 (`?` at x=207.91), p.26 y=249.43 and y=234.07 (`,`), p.26 y=218.47 (`.`).

### The first draft was broader than the bug and broke ordinary prose

The rule *"Hebrew present, no Latin letters → one RTL run"* is right about a **line** and wrong about a **markdown fragment**. `_process_markdown_formatting` splits on emphasis before anything else, so a line of ordinary English prose that glosses a Hebrew term inside parentheses yields a Latin-free fragment consisting of the parenthesised Hebrew plus the English sentence's following comma. Treating *that* as a quoted Hebrew line drags the English comma inside the RTL run, where it renders in front of the opening parenthesis. A clean regression on a real bug, introduced by the fix for it.

It was caught by instrumenting `_segment_by_script` and **building all 75 rebuildable guides for real** ($0), then diffing old-vs-new over the **13,892 unique fragments** the build actually passes it.

A first regression harness that fed **raw markdown lines** to the segmenter reported **1,674 changed lines** and was simply wrong: it swallowed the `>` and `*` markers that `_collect_quote_block` and `_process_markdown_formatting` strip before the segmenter ever sees them. **Roughly 6x too many.** The lesson is that the harness must call the code the way production calls it.

### The fix

New `DocumentGenerator._is_hebrew_only_line(text)` — Hebrew present, not one Latin letter. Markdown emphasis markers and the Hebrew's own punctuation are not Latin letters, so a fully italicised quote line still answers True.

The verdict is taken **once per line** and handed down as `hebrew_line=` through `_add_inline_runs` and `_add_formatted_content` to `_segment_by_script`, which then emits the fragment as one RTL run with the punctuation inside it (leading and trailing whitespace stay outside).

`_add_paragraph_with_soft_breaks` needed separate care: it splits on emphasis **before** it splits on newlines, so the loop variable named `line` is a fragment, not a line. The verdict is taken at the top of the method instead, and a test asserts the fragment-level call does not reappear there.

**Mixed prose is deliberately out of scope.** There the mark after a Hebrew term belongs to the **English** sentence — 139 such spots in Psalm 74 alone — and the island's right edge is exactly where an English reader expects it. Those runs come out byte-identical.

### Verification — a matched A/B, not a before/after against the delivered file

The delivered `Psalm 74.docx` (17 Aug) predates the current markdown; its intro wording already differs. It is **not a control**. The control was built from the same inputs with the generator patched so `_is_hebrew_only_line` always returns False, which exactly reproduces the pre-session behaviour.

Both exported to PDF and diffed at the text-operator level:

- **31 pages both** — no reflow.
- **Only pages 18 and 26 differ** — the two pages carrying quoted Hebrew blocks.
- **6 lines repaired** on those pages (5 terminal marks plus an ellipsis that had been drawn in a symbol font at the right edge).
- Every other delta on those two pages is a **~1-2pt vertical shift**, from the punctuation joining the 13pt Hebrew run instead of a 12pt Latin one.
- The inline-prose case (p.18 y=564.41, the Malbim gloss) is **byte-identical**.

Corpus-wide, from the instrumented 75-guide build: **271 lines repaired across 28 guides**. Worst: Ps 18 (24), Ps 17 (23), Ps 14 (21), Ps 13 (18). Psalm 74: 6.

**169 tests pass** (156 + 13 new in `tests/test_hebrew_line_punctuation.py`). Three of the new tests are structural: they read the source to assert the verdict is taken before the emphasis split, that the soft-break path never asks it of a fragment, and that a hardcoded true verdict appears at **no** call site.

`output/psalm_74/psalm_074_commentary.docx` regenerated via `run_docx_only.py 74` ($0).

### Watch

- **The delivered guides in `Documents/Psalm study guide/` are stale** — 28 of them would change. `run_docx_only.py N` re-renders at $0. The delivered `Psalm 74.docx` was **left alone on purpose** (it may carry the author's annotations); only the pipeline's own `output/psalm_74/` copy was regenerated.
- The verdict keys on **Latin letters**, so a quoted Hebrew line carrying a siglum (`MT`, `LXX`, `4QPs`) falls back to the old behaviour. None in the corpus today.
- `combined_document_generator.py` does **not** have this fix. It is already documented (S353) as retired and still on the legacy reverse+LRO bidi path; if it is ever revived this belongs in the port list.
- Inline Hebrew inside English prose is unchanged by design. If the author wants those marks moved to the far side of the Hebrew too, that is a **different rule** — it puts the comma next to the preceding English word, and it would touch 139 spots in Ps 74 alone.

---

## Session 380 (2026-08-15): The research bundle had been cutting 23% of every commentary entry at 400 chars — and the superlative tic turned out to be three failures, not one

**Trigger**: the author, reviewing the Psalm 73 output, with two items. (1) *"I'm seeing multiple examples of an 'LLM verbal tic' — describing something as 'the most' something. Caldereon's quote is the "the most famous soliloquy in Spanish". (really?) "Leaven is the one thing barred from the altar." (really??) "The second half is the most argued clause in the psalm" (how can you know that???) How might we approach this? in the writer? the copy editor? directly? subtly?"* (2) *"reading the thinking output there are a couple places where it mentions a commentary being cut off. what's happening there?"*

---

## Item 2: the truncation

### The bug

`ResearchAssembler._generate_markdown` capped every traditional-commentary quotation at **400 characters** and appended a bare `...`:

```python
hebrew_text = comm.hebrew if len(comm.hebrew) <= 400 else f"{comm.hebrew[:400]}..."
english_text = comm.english if len(comm.english) <= 400 else f"{comm.english[:400]}..."
```

Two lines, unchanged for the life of the project. Nothing ever raised, because a truncated quotation is still a valid quotation.

### Scale, measured not estimated

- **Corpus-wide: 1,119 of 4,907 commentary entries truncated (23%).**
- **Psalm 73: 67 of 198 (34%)** — the worst of the recent psalms.
- Re-fetching all 67 from Sefaria (the librarian is pure Python, no LLM — **$0**) measured **19,273 characters discarded**: 40 Hebrew entries over cap (median loss 222, max 2,395) and 24 English (median 108, max 346).
- The single worst entry is **Malbim on 73:17 — 2,795 chars, 2,395 of them cut.** Verse 17 is the sanctuary pivot, the structural hinge of the psalm, tagged in the dossier as serving macro Q2 and Q3.
- Most frequent casualties: **Romemot El**, which the bundle's own header describes as *"present on nearly every verse"*, and **Radak**, *"expansive linguistic explanation"*. Exactly the two commentators whose value is that they say more than a line.

### The tokens were never the argument

Restoring everything grows the **median bundle by 2,877 chars** and the worst (Psalm 73) by 19,273. Checked against every ceiling in the tree across all 86 bundles: **not one bundle newly crosses 300k, 350k or 400k.** The live writer ceiling is `master_editor.py`'s 350,000; `synthesis_writer.py`'s tighter 300,000 is dead code (`SynthesisWriter` is REMOVED from `run_enhanced_pipeline.py`). Cost is roughly **$0.05–0.12/psalm** across the writer and synthesis-discovery calls, against an $8.56 run.

**The real cost was that the writer read the fragments and threw them away.** From the Session-376 thinking capture on Psalm 73:

> "The Malbim's reading of עמו as 'of heaven's people' is interesting … and his comment on v.15 about publishing the question causing heresy **is cut off mid-thought**."

> "The Torah Temimah reference to a Chagigah/Bava Metzia story **appears to be cut off**."

Both were rated **Tier 1** and then discarded. We paid for the Sefaria fetch, paid input tokens on the fragment, and paid thinking tokens on the writer working out that the material was broken — and got nothing.

**This is the first bug the thinking capture has found on its own.** Session 376 shipped it as a hypothesis generator whose output needed A/B confirmation; here it pointed straight at a defect that four sessions of work on this same psalm had walked past, and the confirmation cost $0.

### The fix

- Cap **400 → 2,000**. Recovers 66 of Psalm 73's 67 truncated entries whole, while still bounding the pathological case — a Torah Temimah entry can quote an entire Talmudic sugya.
- Marker `...` → **` […truncated]`**. A bare ellipsis is indistinguishable from one the commentator wrote, which is precisely why the writer had to *infer* the damage rather than being told about it. The house marker in `research_trimmer` is `[...]`; this one says the word.
- **Exactly one definition**, `truncate_commentary` / `COMMENTARY_ENTRY_MAX_CHARS` / `COMMENTARY_TRUNCATION_MARKER` in `commentary_librarian.py`, next to `CommentaryEntry`. It lives there and not in `research_assembler` because the dependency runs assembler → librarian; the assembler imports it. A test reads the module source and asserts no second copy has grown back. This project has now lost time to a duplicated constant three times (S373's `writer_prompt_variants` drift, S377's third pricing table, S379's hand-copied splice that had been wrong for eight sessions).
- Also fixed the librarian's own **300-char** variant of the same bug in `CommentaryBundle.to_markdown`. That path has no callers outside the module's own `main()`, but a debug dump that misrepresents what the writer sees is worse than useless.

---

## Item 1: the superlative tic

### It is three different failures wearing one surface form

- **"the most famous soliloquy in Spanish"** — an appeal to external reputation the model cannot check and the guide never sources.
- **"Leaven is the one thing barred from the altar"** — **false, and refuted by the words quoted in the same sentence.** The guide cites Lev 2:11 as *"no leaven **and no honey** shall you burn as an offering to YHWH"* and then claims leaven is the one thing. The writer had the correct text on screen and overrode it.
- **"The second half is the most argued clause in the psalm"** — a claim about scholarly consensus, unknowable in principle.

Shared mechanism: **a superlative is a free intensifier.** It costs no evidence and adds rhetorical torque, so it gets reached for exactly where an argument needs force it has not earned. The leaven case is the tell — the superlative was doing the argumentative work, pivoting to *"a leavened heart may not come near"* — and the point survives its removal intact.

Notably, the third case had a *better* line available from the dossier: Minchat Shai plus four disagreeing commentators are right there on the page, so "commentators divide here" is both true and stronger than an unverifiable ranking.

### The hard part is not catching superlatives, it is not catching the wrong ones

Census over the 44 finished guides: **529 raw hits, 1.62 per 1,000 words.** But hand-classifying all 20 hits in Psalm 73:

| | count | example |
|---|---|---|
| false positives | 6 | "the Most High" (translating עֶלְיוֹן), "the greatest good" (inside the Calderón translation), "the nearest antecedent" (a grammatical term) |
| **verifiable, dossier-backed** | 8 | "דּוֹר בָּנֶיךָ occurs nowhere else in the Bible", "the poem's single Tetragrammaton" |
| the actual tic | 6 | the author's three, plus "its most famous consolation", "the Bible's seat of the deepest interior", "the sharpest of these reassignments" |

The middle row is the point. Those eight are the **entire payoff of the concordance pipeline**, and a blanket ban on superlatives would delete them. The discriminator is semantic, not lexical.

### Why the copy editor and not the writer

1. All four instances **passed the copy editor untouched** — verified by grepping the pre- and post-copy-edit Psalm 73 text. This is a gap in the ruleset, not a rule firing weakly. (`copy_editor.py`'s item 9(g) already contains a superlative example — "the most countable thing on the human body" — but framed as a wrong *analogy*, so it never generalised.)
2. It is a local, sentence-level failure. That is the copy editor's job description; it is not a compositional failure needing the writer to plan differently.
3. The standing five-instance prior: text added to `master_editor.py` intending to produce restraint reliably produces its opposite, and any addition there is an un-A/B'd delta on the arm-E prompt.
4. **`RULE 9` of the writer prompt says "Do not hedge."** Any "soften your superlatives" instruction collides with it head-on. The repair had to be **cut or ground, never hedge** — and the rule text says so explicitly, because "perhaps the most famous" keeps the unsupported ranking and adds evasion on top.

### What shipped

**`src/utils/superlatives.py`** — patterns, detector and rule text in one module, on the `banned_phrases.py` model so the rule the copy editor is given and the list audited against cannot drift. Two tiers:

- **RECEPTION** (high precision, gates): fame, scholarly consensus, circulation. A guide that cites its sources for everything else cannot source these.
- **CANDIDATE** (low precision, review only): the broad ranking/uniqueness family. Deliberately **not** wired into the copy editor's warning channel — at a ~70% false-positive rate it would cry wolf and train the author to ignore it.

**Copy editor category 9(h)**, spliced into `COPY_EDITOR_SYSTEM_PROMPT` with the same fail-at-import anchor discipline as the banned-phrase rule, positioned inside category 9 so it inherits *"Do not remove arguments that can be salvaged; fix them."* The rule text names three shapes: reception claims (cut or ground), uniqueness the evidence contradicts (scale to the evidence), and an explicit **LEAVE ALONE** clause for textual-distribution claims and divine titles.

**`scripts/check_superlatives.py`** — backstop, on the `check_banned_phrases.py` model. Exit 1 on reception claims; `--all` for the review tier; `--delivered` for the whole guide folder.

### The dangerous false positive, caught by measuring before shipping

The first draft of the `fame` pattern included `read`, which matched:

- *"The unmarked entry of divine speech … is **better read as** the requested answer"* (Psalm 60)
- *"It is **best read as** a capstone"* (Psalm 71)
- *"most read Job as parodying Ps 8"* (Psalm 8)

**`COPY_EDITOR_SYSTEM_PROMPT` lists "is best read as" twice as a sanctioned flagged conjecture the editor is explicitly forbidden to delete or weaken.** Shipping that pattern would have pointed the audit at the exact constructions the prompt protects. Removed, and `test_no_reception_pattern_matches_a_verb_of_interpretation` now blocks re-adding any interpretive verb structurally rather than by example.

A second pattern was narrowed for the same reason: `canonicity` was `the most <any adjective> <text-noun>`, which caught *"the most honest line in the psalm"* — the author judging the text in front of him, not a claim about the world. It now requires an explicit word of circulation.

**Result: 62 → 51 hits across the 89 delivered guides, and all 51 matched spans are genuine reception vocabulary** ("most famous" ×19, "most contested" ×6, "most debated" ×5, "most cited" ×3, …).

### Live validation on Psalm 73

Re-ran the copy editor on the same `psalm_073_print_ready.md` the original run consumed, output isolated to `output/psalm_73/_superlative_test/` so the shipped artifacts are untouched. **$0.6912**, 385.8s, gpt-5.4.

Reception claims **3 → 1**. Five 9(h) fixes, self-tagged in the changes log:

| verse | before | after |
|---|---|---|
| 3 | "the Bible's most reserved divine attribute" | "a divine attribute the Bible guards closely" |
| 20 | "the most famous soliloquy in Spanish" | "a soliloquy" |
| 21 | "Leaven is **the one thing** barred from the altar" | "Leaven is barred from the altar" |
| 24 | "the most argued clause in the psalm" | "a debated clause in the psalm" |
| 26 | "the best-documented moment of actual use" | "a well-documented moment" |

**Verses 3 and 26 were never in the detector** — the model generalised from the rule text. And the leaven note reads *"The original was contradicted by the very verse it quoted, which also bars honey (Lev 2:11)"*: it reached the self-contradiction by reasoning against the quoted evidence, which is exactly the case that a regex cannot decide.

**All seven protected concordance claims survived intact** ("occurs nowhere else in the Bible", "single Tetragrammaton", "the first word of Lamentations", "appears here and nowhere else in the psalm", "the construct phrase is unique in the Bible", "the last one is the only one that lasts", "the first time in the poem God is addressed"). Word count 13,590 → 13,510, so no collateral rewriting.

One genuine miss survived: *"Lamentations, in the middle of its most famous consolation."* Same shape as the two it caught. The new audit logs survivors at WARNING so it will not ship silently.

---

### Verification

- **156 tests pass** (133 existing + 23 new), via `pytest tests` — running `pytest` at the repo root still executes stray debug scripts (Session 379's warning stands).
- `tests/test_commentary_truncation.py` (10): cap behaviour including the inclusive-boundary off-by-one, empty/None input (`comm.english` is routinely empty — most Hebrew commentators have no Sefaria translation, and the old call sites indexed it unconditionally), the marker is not a bare ellipsis, the cap still recovers the Psalm 73 entries, and a source-level grep proving no second definition and no surviving `comm.hebrew[:N]` slice in either render path.
- `tests/test_superlatives.py` (13): the author's three examples are caught; the sanctioned "best read as" hedge and all five protected concordance forms are not; one hit per site not one per pattern; the splice lands inside category 9 and is idempotent on module reload.

### Watch

- **No psalm has been generated on the restored bundle.** Every truncation figure is measured on bundles and against Sefaria, not on output. The writer has still never seen a complete Malbim on 73:17.
- **The 9(h) rule is validated on one psalm, one arm, with no beta-reader read.** It has not been A/B'd for whether removing these superlatives costs anything in reader experience — same honest framing as Session 378's framework removal: it fixes a defect the author reported, it is not shown to improve the guide.
- **The copy editor has no access to the research bundle.** `edit_commentary` receives the print-ready text plus an optional `supplementary_prompt` and nothing else. 9(h) therefore tests uniqueness claims against evidence quoted on the page and against the model's own knowledge. That was enough for the leaven case only because `RULE 8`/`8b` force the guide to show its evidence. Wiring the real bundle in through the existing `supplementary_prompt` channel is possible but is ~270k chars against a currently ~29k-token input — **not done, not priced beyond that estimate.**
- The broad candidate tier is review-only by design. Do not promote it to a gate.

---

## Session 379 (2026-08-14): The analytical framework is out of both writer prompts — and the SI pipeline's hand-copied splice had drifted twice

**Trigger**: the author — *"please pick up the leftover work from the previous session"*, i.e. the agenda in `docs/plans/NEXT_SESSION_PROMPT_session_378.md`, whose decision (*"the framework goes"*) was already made on Session 378's two-dossier Psalm 27 A/B.

### What shipped

**The `{analytical_framework}` INPUT block is gone from `MASTER_WRITER_PROMPT_V4`.** 75,777 → **75,697 chars**, exactly the predicted −80. Because `MASTER_WRITER_PROMPT_SI` is derived from V4 by a `.replace()` that inserts the SI directive before `## YOUR INPUTS` and never touches the INPUTS, the one template edit covered both pipelines: SI went 76,202 → 76,122.

**The SI splice anchor — Session 378's named hard blocker — is fixed.** `master_editor_si.py` had its own copy of the cross-verse splice with the old single anchor (`### ANALYTICAL FRAMEWORK …`) and a missing anchor only logged a warning, so removing that header would have silently dropped the whole Session-347 synthesis-discovery block: **~$1.50/psalm of analysis, on a run that still exits 0**.

### The blocker was a symptom; the duplication was the disease

Fixing the anchor by hand would have left two hand-maintained copies of the same splice. Measuring the built prompts caught what that had already cost: the SI writer prompt came out **777 chars SHORTER** than the normal one despite carrying an extra directive section. The gap was the observations block itself — **the SI copy was still the pre-Session-371 text**, opening `(use where they fit; do NOT structure your commentary around them)` with blanket conjecture-hedging. That is the exact wording Session 371 measured as suppressing the single best idea in the Ps 71 dossier under Opus 5 (the old-poet's-anthology reading, the author's favourite insight in any Ps 71 essay). Session 371 rewrote it in `master_editor.py` and **never mirrored it** — while the SI comment claimed *"Mirrors the splice in MasterEditor."* The comment had been false for eight sessions.

So the splice was **hoisted into one shared method**, `MasterEditor._splice_cross_verse_observations(prompt, label=...)`, which SI now inherits. Same trick the prompt template already uses. Two drifts, one of them silent and behavioural, were repaired by deletion.

### The agenda's cleanup list named the wrong sites — two of three would have broken things

The plan listed four plumbing sites per file. Tracing them found that only one class was actually dead:

- **`master_editor.py:912`/`951` (the `load_analytical_framework()` call and its kwarg) are NOT writer plumbing.** They sit in `run_synthesis_discovery()` and feed `SynthesisDiscoveryAgent.discover(analytical_framework=...)` — a **different agent, with its own prompt, still using it**. Arm F only ever cut the block from the writer prompt string. Removing these would have been an un-A/B'd change to a $1.50/psalm agent. **Left in place.**
- **The `analytical_framework: str` parameter cannot be removed either.** `MasterEditor.write_commentary` delegates to `MasterEditorV2.write_commentary` (in `src/agents/archive/`), which loads the framework and passes it **by keyword** into `self._perform_writer_synthesis(...)`. Dropping the parameter raises `TypeError` on every production run. Both overrides keep it, now commented `UNUSED`. (A first pass gave it a default, which forced a default onto `reader_questions` too; reverted — every caller passes both.)
- Genuinely removed: the `.format(analytical_framework=…)` kwarg in both files, and SI's own `RAGManager` load, which fed nothing but itself.

`str.format()` ignores extra kwargs, so none of this would have raised — the half-done removal the plan warned about is invisible by construction, which is why it was traced rather than pattern-matched.

### The legacy-bundle trap, closed at the load path

**54 bundle files on disk still carry the framework inline** as a `## Analytical Framework for Biblical Poetry` section (34 canonical `psalm_NNN_research_v2.md` dossiers, psalms 1–34, plus trimmed copies and legacy test/rerun dirs) — the old prose version, uniformly **25,794 chars**, i.e. **2.6× the block just removed from the prompt**. A full pipeline re-run regenerates the bundle without it (S257), but a **writer-only** re-run feeds it straight back through the dossier. Session 378 hit this on Ps 27 and had to strip it by hand before its A/B measured anything.

New `ResearchTrimmer.strip_analytical_framework()` removes the section from the heading to the next top-level (`#`/`##`) heading. **It had to be called before `trim_bundle`'s early size return**, which fires on every real bundle (~226k against a 350k ceiling) — anything placed after it would never have run. Validated across all 86 bundles on disk: 34 stripped with every other heading preserved in order, **52 modern bundles byte-identical**, zero problems. The synthesis-discovery agent still gets a clean copy via its own parameter, so this also ends the double-read for old psalms.

### Verified

- **133 tests pass** (121 + 12 new in `tests/test_analytical_framework_removal.py`).
- `MASTER_WRITER_PROMPT_V4` is **75,697** chars; SI is now exactly V4 + `SI_SECTION` (asserted in a test — if that ever stops holding, one template edit no longer covers both pipelines).
- **The check that would have caught the S378 confound**: built the real writer prompt for both pipelines on Ps 27's live 17,318-char synthesis-discovery file, model call stubbed, $0. Both splice correctly against the READER QUESTIONS anchor, observations precede reader questions, no unrendered placeholders, and the framework value does not leak in via any other path. The no-observations control leaves the prompt byte-identical.
- `python scripts/ab_writer_prompts.py <N> --arms F_no_framework` now **raises in pre-flight** (`_cut` on a block that is gone) — the intended end state, matching `variant_b`/`d`/`e`. Left in the registry as the audit trail.
- `docs/architecture/analytical_framework_for_RAG.md` is **still on disk and still loading** (9,239 chars): `RAGManager._verify_files()` raises without it and `get_rag_context()` loads it unconditionally for macro, micro and research_assembler.

### Honest framing

The A/B showed removal **costs** nothing. It did not show removal **gains** anything. This shipped for hygiene — no rule invokes it, it taught Lowth's taxonomy under an Alter banner, and it carried 33 dangling `[Ref##]` markers. **No psalm has been generated on the new prompt**; the deltas above are measured on built prompts, not on output.

### Watch

- **Running `pytest` at the repo root executes stray debug scripts** — one made a live OpenAI call and rewrote the tracked `test_api_out.txt` (reverted). The 5 "errors" at root are this, not test failures. **Use `pytest tests`.**
- The SI pipeline's *behaviour* changes with this session beyond the framework removal: it now gets the Session-371 observations guidance for the first time. That text is production-validated on the normal pipeline but has **never run through the SI pipeline**.
- Still open from the S378 agenda's non-blocking list: the **LXX budget is not biting** (Ps 27 at 64% against a 40% ceiling), the **thinking capture collides across A/B arms**, and **prompt caching for A/Bs** (worth building at N≥3 arms, a loss at 2).

---

## Session 378 (2026-08-14): The analytical framework earns nothing — measured twice on Psalm 27; a pipeline shipped a DOCX whose commentary was the copy editor's refusal; the splice anchor was a one-variable trap

### Trigger

The author: *"when we built this pipeline months ago I created a section that was to be included in every research bundle. I forget what we called it but it was a dense primer on reading biblical poetry including the poetic mechanisms to look out for. is that still in there? does it need to be? the writer models have come a long way since we built that…"*

Then: run an A/B on Psalm 27 with *"the minimum API re-run… i.e. just the writer"*, *"don't use any of the old outputs"*, both arms as DOCX, caching if easy. Then, on learning how much had been reused: *"what should be running is everything that would run from: python scripts/run_enhanced_pipeline.py 27"*.

### The document, and where it had been

`docs/architecture/analytical_framework_for_RAG.md` — "Framework: Telescopic Analysis of Biblical Poetry", 10,691 chars: parallelism (synonymous / antithetic / synthetic), terseness and ellipsis, concrete imagery, paronomasia, alliteration and assonance, metaphor and simile, merism, personification, chiasmus, inclusio, refrain, meter.

The author's memory was correct in both halves. Its history:

| session | date | what happened |
|---|---|---|
| S66 | 2025-11-02 | added to the **research bundle** as `## Analytical Framework for Biblical Poetry`, 27,678-char prose version |
| S256 | 2026-02-12 | rewritten telegraphically, **−61%** (old version archived) |
| S257 | 2026-02-12 | **deleted from the bundle** as a *"duplication bug"* — the writer had been reading the whole thing **twice** |

**56 research bundles on disk still carry the inline prose copy** (psalms 1–34 plus legacy test/rerun dirs). What survives in production is the `{analytical_framework}` block in the writer's INPUTS (`master_editor.py:466`), reaching the Master Writer only — micro opts out explicitly (`include_framework=False`), macro's `include_full_framework` defaults `False` and no runner passes `True`.

Both prior cuts were **cost** decisions. Nobody had asked whether the writer should have it.

### The A/B, run twice

**Run 1 — thin dossier (Jan-2026 artifacts, writer-only re-run), $4.50.** Ps 27's bundle still carried the legacy 27,730-char copy at line 1408; left alone both arms would have received the framework via the dossier and the A/B would have measured nothing. Stripped from the bundle for **both** arms, making Ps 27 behave like a current-production psalm.

**Run 2 — full fresh pipeline, $9.90.** `run_enhanced_pipeline.py 27` rebuilt everything ($6.6231, incl. literary echoes $1.1517 and synthesis discovery $1.5037); the fresh bundle (339,370 chars) has a real `## Cross-Cultural Literary Echoes` section and no framework section, confirming S257's removal on a live run.

| metric | run 1 base → F | run 2 base → F |
|---|---|---|
| words | 7,562 → 7,547 | 8,838 → 8,014 |
| verse coverage | 14/14 → 14/14 | 14/14 → 14/14 |
| **device vocabulary** | **18 → 16** | **5 → 5** |
| commentator citations | 29 → 30 | 23 → 21 |
| LXX blocks | 23% → 25% | 71% → 43% |
| framework size | 5,370 tok ≈ $0.027 | 4,601 tok ≈ $0.023 |

**No capability difference either time.** The decisive evidence is convergence, not counts: on the full dossier both arms independently produced the six hapax `־נִי` verbs, the סתר reversal, Psalm 31 as the control case, the twice-only `אֲבַקֵּשׁ`, the Rabia al-Adawiyya echo and the Proverbs `יָפִיחַ` formula. Arm F's thinking capture — no poetics reference in its prompt — used *parallel* ×6, *inclusio*, *wordplay* ×2, *metaphor* ×3, and its v.1 turned on the `אוֹרִי`/`אִירָא` near-anagram, the framework's own §III.1 Paronomasia.

**Stated honestly**: the A/B shows removal **costs** nothing; it does not show removal **gains** anything. The case for cutting is hygiene — no rule invokes it (the only other uses of "framework" in the prompt are a warning to keep it out of the output and an entry in BLURRY WORDS TO WATCH); it teaches Lowth's taxonomy under an Alter banner, whose *"synonymous = 2nd colon restates the 1st"* is the reading Alter and Kugel wrote against; and it carries 33 dangling `[Ref##]` markers from an uncleaned Deep Research export.

### The pipeline shipped a guide whose commentary was the copy editor's refusal

`run_enhanced_pipeline.py 27` exited **0** having produced a 41,790-byte DOCX whose introduction and verse commentary both read *"I don't see the Psalm 27 commentary text in your message. Please paste the full commentary…"*.

The writer was fine — 51,486 chars saved to debug. `_parse_writer_response`'s patterns are `###?`, which matches `##` or `###` but **not** a single `#`, and this run emitted `# INTRODUCTION ESSAY` / `# VERSE COMMENTARY` as H1. Both sections parsed empty, which **also disabled the Session-374 fallback** (it is guarded on `verse_match`), print-ready was built from nothing, and the copy editor answered the only way it could.

Heading level is the model's to choose and varies run to run on identical input — the same class as S374's Pass 4, S373's quotation marks and S376's thinking display. Fixed to `#{1,4}` in all three patterns; the real commentary (11,171-char intro + 40,271-char verses) was recovered from the saved response at **$0**.

### The splice anchor was a two-variable trap

`### ANALYTICAL FRAMEWORK (poetic conventions reference)` doubles as the splice anchor for the S347 cross-verse observations block, and a missing anchor **only logged a warning**. The fresh dossier has a synthesis-discovery file (the Jan-2026 one did not), so arm F would have lost the framework **and** the entire 17,318-char observations block — ~$1.50/psalm — while presenting as a one-variable arm. Caught one minute into a paid run and killed.

`master_editor.py` now resolves the anchor through a **fallback chain** (framework header → `### READER QUESTIONS (initial questions)`): both land the block in the same position relative to every block present in both variants, and framework-carrying prompts stay byte-identical. Verified live — *"Spliced cross-verse observations block (17,318 chars) into writer prompt before '### READER QUESTIONS (initial questions)'"*. **`master_editor_si.py:247` still carries the old single anchor.**

### A completed pipeline run's writer pass IS the base arm

Verified the pipeline and `ab_writer_prompts.py` feed the writer identically: `insights_file=None` in both (S374 comment), `reader_questions_file=None` in both when no such file exists (a fresh run produces none), same synthesis-discovery file, same template. New `scripts/ab_seed_base_from_pipeline.py` recovers base from the saved response — **$1.95 saved**, growing with arm count.

It refuses to seed when the comparison would be invalid: a reader-questions file present, a dossier newer than the response, or **another arm already holding writer output at least as new as the response**. That last guard came from the script's own self-test, which seeded `base` with arm F's text — `output/debug/master_writer_v4_response_psalm_N.txt` is a single slot overwritten by every writer call.

### Caching: evaluated, declined, not built

The arms share a ~95% prefix and diverge *after* the research bundle, so no reordering is needed — unlike the shelved dossier-cache plan, which concerned a shared *middle*. But a writer call runs ~10–12 min against a 5-minute default TTL, and the 1-hour TTL costs 2× on write: at two arms, 2.0× + 0.1× versus 2.0× uncached is a **loss**. At five arms it is 2.4× versus 5.0×. Worth building at N≥3; documented in the next-session plan, not implemented.

### Deliverables

- `Documents/Psalm study guide/Psalm 27 (Baseline).docx` — 68,771 bytes, 299 paragraphs
- `Documents/Psalm study guide/Psalm 27 (no analytical framework).docx` — 65,565 bytes, 263 paragraphs

Both carry full modern methodology blocks (Literary Echoes: Yes · Synthesis Discovery: claude-opus-4-8 · Master Writer: claude-opus-5 · Copy Editor: gpt-5.4). `output/psalm_27/` holds base's finished artifacts at the production paths. Prior state preserved at `archive/psalm_27_PRE_S378/` (Jan-2026 originals, previously untracked) and `archive/psalm_27_S378_abrun1_writeronly/` (run 1).

**Session spend ~$14.40.**

### Also found, not fixed

- **The LXX budget is not biting.** `check_lxx_density.py 27` scores the delivered guide at **64% — OVER by 4 verses** against RULE 8b's ≤40% ceiling, on the first fresh full-pipeline psalm measured since S375 set it.
- **The thinking capture collides across A/B arms.** `writer_thinking_path()` has no arm in the path; both runs lost the base arm's reasoning.

---

## Session 377 (2026-08-07): A cost audit of the Psalm 73 run — five pricing defects, a third duplicate rate table, and the dossier-cache plan re-shelved on measurement rather than estimate

### Trigger

The author, on the Ps 73 cost summary: *"please have a look at all the costs that were incurred in
the most recent run. 1. did we get all the pricing right based on current prices? 2. are you seeing
any obvious inefficiencies such as an opportunity to use a less costly model?"* Then, after the
audit: *"shelve the plan to cache; document reasons. also please move where we store the model
thinking to the psalm's output folder."*

### The headline: the $8.5571 total was CORRECT, and five rows were still wrong

Every rate the Ps 73 run actually touched priced correctly — re-pricing the saved
`psalm_073_cost.json` under the corrected table returns **$8.5571 to four decimal places**, so
nothing in the historical record moves. The defects are all latent: they misprice paths that exist
but were not exercised, which is the hardest kind to notice and the reason this audit was worth
doing at all.

Verified against the vendors' live pages on 2026-08-07 — Anthropic, OpenAI, Google:

| Row | Table said | Truth | Status |
|---|---|---|---|
| claude-opus-5 / 4.8 | $5 / $25 | $5 / $25 | ✅ |
| claude-sonnet-4-6 | $3 / $15 | $3 / $15 | ✅ |
| claude-haiku-4-5 | $1 / $5 | $1 / $5 | ✅ |
| gpt-5.1 | $1.25 / $10 | $1.25 / $10 | ✅ |
| gpt-5.4 | $2.50 / $15 | $2.50 / $15 (short ctx) | ✅ rate, ⚠️ tier |
| gpt-5.6-terra | $2.00 / $12 | $2.00 / $12 (short ctx) | ✅ rate, ⚠️ tier |
| gemini-3.1-pro | $2 / $12 | $2 / $12 (≤200k) | ✅ |

**1. `cache_read` was 0.0 on four rows, commented "Not applicable."** It is very applicable:
gpt-5 / gpt-5.1 ($0.125), gpt-5.4 ($0.25) and gemini-3.1-pro ($0.20) all bill a cache hit at 10% of
input. A cached token would have priced at **zero** the moment any caller wired it up — the same
silent-under-report shape as the Session-373 audit, pointing the other way. The new
`test_cached_input_is_never_free` asserts every row's `cache_read == 0.10 × input` and immediately
caught a fifth row (legacy `gpt-5`) that the manual pass had missed.

**2. OpenAI has added LONG-CONTEXT TIERS to two models we use, and neither is encoded.** gpt-5.4 is
$5.00 / $22.50 and gpt-5.6-terra $4.00 / $18.00 above the boundary. Recorded as caveat comments
rather than code, because `CostTracker` accumulates per-model **totals** and has no per-call prompt
length — a tier cannot be applied without pricing at the call site. Did not bite Ps 73: the tier is
per *request*, and Terra's 395k input tokens arrive as ~26 small calls (echoes Pass 3 is one call
per entry at ~14k each), never as one oversized prompt. OpenAI's page does not state the threshold.

**3. `claude-sonnet-5` and `claude-fable-5` had no rows at all, and the fallback was silent zeros.**
`PRICING.get(model, {all zeros})` meant an unknown model reported **$0.00** with nothing said. The
shelved Sonnet-5 micro A/B (`SONNET5_MICRO_AB_FINDINGS.md`) would have scored its cost arm at zero.
Fixed twice over: both rows added, and `resolve_pricing()` now returns `None` for an unpriced model
so the caller must decide. `CostTracker` warns and stamps `*** FLOOR, NOT ACTUAL ***` on the grand
total plus an `unpriced_models` key in the JSON (emitted only when non-empty, so every existing cost
file keeps its shape); `price_tokens()` raises. The split is deliberate — the tracker must not
destroy the report of a run already paid for; a single-call helper has no reason to return a wrong
number.

**4. Sonnet 5's introductory pricing is encoded so that it EXPIRES ON ITS OWN.** The row holds the
durable $3/$15 and a separate `INTRO_PRICING` override supplies $2/$10 through 2026-08-31. Encoding
the promo rate in the row and a comment saying "changes on 2026-09-01" is exactly how *"priced
IDENTICALLY to gpt-5.4… cost-neutral by construction"* survived six weeks in Session 373. This way
the override simply stops applying; the failure mode is self-healing.

**5. A THIRD duplicate pricing table, in `figurative_curator.py`.** `GPT54_INPUT_COST_PER_M = 2.50`
/ `OUTPUT = 15.00` — gpt-5.4's price — while `MODEL` had been `gpt-5.6-terra` ($2.00/$12.00) since
Session 367, under a comment reading *"same capability tier at identical pricing"* that was true
when written. It inflated the curator's own reported cost by **25%** (verified: $0.3700 → $0.2960 on
a representative call). The run total was never affected, because `add_usage` passes raw tokens and
the tracker prices them. Session 373 found this bug in `cost_tracker`, Session 374 in
`literary_echoes_agent`; this is its third home. Constants deleted; the curator now calls the new
shared `price_tokens()`, and a test greps the module to make sure a fourth copy is not added.

### Where the $8.56 went, and what is actually inefficient

No per-agent attribution exists in the cost JSON, so this was reconstructed from `DEFAULT_MODEL`
constants and call counts: Master Writer (opus-5, 1 call) **$2.4972**; Macro + Synthesis Discovery
(opus-4-8, 2) **$1.8867**; literary echoes **$1.3996**; Micro analyst (sonnet-4-6, 2) **$1.0962**;
copy editor (gpt-5.4, 1) **$0.8195**; figurative + question curators (terra, 6) **$0.5146**;
liturgical librarian (gpt-5.1, 8) **$0.3433**. By token class: **output+thinking $5.10 (60%)**,
input $3.44, cache credits −$0.02.

- **A Gemini generation returned NOTHING and cost $0.16 (1.9% of the run).** The tracker recorded 3
  Gemini calls; the echoes report records 2 passes. The ghost call: 6,785 input (identical to
  pass_1a's), **0 output**, 12,254 thinking tokens. That is the Session-374 empty-generation retry
  firing on Ps 73. The retry is right — losing a whole pass silently was worse — but it is a
  recurring tax. Note the echoes report is honest on **cost** (it reads the ledger, which counts
  retries) and not on **tokens** (which count only calls that returned); that asymmetry is what made
  the ghost call findable.
- **Echoes Pass 3 caches only 19% of its prompt.** 20 calls, 350,855 total prompt tokens, 65,925
  cache hits. OpenAI auto-caches any prefix ≥1024 tokens, so 20 calls sharing a large invariant
  preamble should hit far higher; if the per-entry payload precedes the shared instructions the
  prefix differs on every call. Reordering is worth **~$0.35/psalm at no quality risk** — identical
  tokens, different order within one message. **Inferred from the hit rate, not from reading the
  prompt builder; NOT DONE.**
- **The cheap model swaps are all argued against by the project's own evidence.** Copy editor →
  Terra: settled no (`COPY_EDITOR_TERRA_FINDINGS.md`). Micro → Sonnet 5: shelved on quality, and
  while Sonnet 5's promo makes output 33% cheaper than Sonnet 4.6 — the axis the micro analyst spends
  89% of its money on — that promo expires 2026-08-31, so a decision made on it unmakes itself.

### THE DOSSIER CACHE PLAN: re-shelved, and its own predicted failure has occurred

`DOSSIER_CACHE_KEEPALIVE_PLAN.md` (Session 359) warned that the optimization was *"coupled to both
Opus calls running on the same Anthropic model"* and that *"any divergence silently disables the
cache."* **That divergence shipped in Session 373**: the writer moved to `claude-opus-5` while
Synthesis Discovery was deliberately pinned to `claude-opus-4-8`. Anthropic caches are model-scoped,
so the plan cannot work today — not "works worse", cannot work. Its own guard rail
(`enable only when sd_model == writer_model`) evaluates false on every production run.

Measured on the real Ps 73 prompts rather than estimated:

| Measurement | Value |
|---|---|
| Writer prompt | 437,851 chars |
| Synthesis Discovery prompt | 362,947 chars |
| **Common leading prefix** | **10 chars** (`"You are a "`) |
| Longest shared block anywhere | **315,731 chars** — 72% of the writer prompt, 87% of SD's |
| Its offsets | writer 67,478 · SD 17,325 |

The shared material is enormous (~178k tokens); what defeats caching is purely **placement**. Each
agent front-loads its own instructions, so an identical 316k-char body starts at two different
offsets, and caching is prefix-only. **An earlier estimate of $0.30–0.65/psalm given to the author
mid-session was withdrawn and corrected on this evidence** — the number is roughly right (~$0.58)
but requires three coupled, un-A/B'd changes, and moving SD to Opus 5 would raise its output bill by
about the 1.7× thinking-volume factor Session 373 measured, plausibly eating half of it.

Also worth stating so nobody tries it: **the writer is ONE call per run**, so caching it alone is a
pure 1.25× write with no read — **+$0.31/psalm, a loss.**

**Where the win actually lives: `ab_writer_prompts.py`** — N arms, one shared dossier, one model by
construction, no model decision required. Dossier-first ordering + 1-hour TTL (a writer call runs
~700s, outside the 5-minute window) on 5 arms × 247,515 tokens: **$6.19 → ~$2.98, saving ~$3.21
(~52%)**, and it makes the content-filter retry nearly free. The catch is honest: the reorder is
itself a prompt change, so you need an A/B to justify the change that makes A/Bs cheap. **Author's
call: shelve. Documented, not implemented.**

### Model thinking moved to the psalm's own folder

New `src/utils/debug_paths.py`. Captures now land at
`output/psalm_NN/psalm_0NN_{agent}_thinking.txt` instead of the flat shared `output/debug/`, so one
psalm's artifacts are in one place. The helper exists because two naming facts would otherwise have
to be remembered independently at each call site: the **directory is unpadded** (`psalm_73`) while
the **files inside it are zero-padded** (`psalm_073_*`), and **both directory forms exist on disk**
— an existing directory always wins, so a psalm built under the older padded convention does not
silently grow a second folder. Applied to the Master Writer and, for consistency, the copy editor;
the copy editor's raw *response* stays in `output/debug` (a transient artifact of the call, not
something anyone reads back). Agent prefixes keep `master_writer_v4` / `college_writer` /
`copy_editor` apart so an SI or college run cannot overwrite the production capture.
**Forward-only** — existing captures stay where they are, like the S373 quotation-mark fix.

### Verification

- **121 tests pass** (114 before, 7 new in `test_debug_paths.py`, 9 new pricing tests).
- Re-pricing the saved Ps 73 cost JSON under the corrected table returns **$8.5571**, identical.
- Ps 73's writer thinking file exists at 23,706 chars — the Session-376 capture fired on its first
  production psalm, and the `elif "display" in thinking_cfg` warning branch stayed quiet.

### Watch

- The echoes Pass-3 prefix reorder (~$0.35/psalm) is **identified and not done**, and the diagnosis
  is inferred from a cache-hit rate rather than from reading `_build_pass_3_prompt`.
- The long-context tiers are **documented, not enforced** — a single oversized OpenAI prompt would
  still under-report.
- `INTRO_PRICING` has never been exercised across its own expiry date in production; the test proves
  the mechanism, not the calendar.
- The moved thinking path has **not been exercised by a live run** — no psalm has been written since
  the change. Same shape as Session 376's caveat about its own capture.

---

## Session 376 (2026-08-06): The writer's reasoning has been generated, paid for, and discarded since the Opus 4.7 migration

### Trigger

The author, on two connected worries. First, that the guides still leave things unexplained —
*"especially Talmudic ideas"* — despite Session 373 having rewritten RULE 5 specifically to demand
the inferential step, and Session 375 having built and then reverted a further attempt at the same
failure. Second, that the writer prompt at 75,777 characters may be self-defeating: *"I wonder
whether we're inadvertently getting in our own way by providing instructions that when the writer
encounters them are somewhat conflicting."* Which led to the session's question:

> *"Is there a way to actually watch the inner workings of the writer model as it goes about its
> thinking and writing? My thinking is that this might allow us to see if it's getting tripped up in
> knots somewhere along the way. This may not be possible."*

### The finding: the instrument existed, and had gone dark

`MasterEditorV2._call_claude_writer` has sent `thinking={"type": "adaptive"}` on every Claude writer
call for many sessions, and has iterated stream events catching `thinking_delta` since **Session 327**,
which added the capture explicitly as "Master Writer thinking visibility". But it kept only
`len(event.delta.thinking)` in a `thinking_chars` counter, and it **never set `thinking.display`**.

On Opus 4.7 and later — including Opus 4.8 and Opus 5 — `display` defaults to `"omitted"`, which
streams thinking blocks whose text is the **empty string**. The counter was therefore measuring a
quantity that had become structurally zero, and its only output was a log line guarded by
`if thinking_chars:` — so it simply stopped printing.

**It worked when it was written.** Session 327 was built against Opus 4.6, whose default *was*
`"summarized"`. Opus 4.7 flipped the default and introduced the `display` parameter; production cut
over to Opus 5 in Session 373. No error was ever raised at any point in that chain.

This is the **third instrument in four sessions found to have been failing silently**, and the shape
is identical each time: literary-echoes Pass 4 truncating finished dossiers (S374), the copy editor
deleting quotation marks around Hebrew abbreviations (S373), and now this. In all three the failure
produced no exception, no empty-output check, and no metric that moved.

### Verified live before shipping

Two calls to `claude-opus-5`, ~$0.015 total, same stream/accumulate shape as the production path:

| `thinking` config | thinking chars returned |
| --- | --- |
| `{"type": "adaptive", "display": "summarized"}` | **560** |
| `{"type": "adaptive"}` — the production default | **0** |

The bug is reproduced, not inferred from documentation.

### The fix

Two edits, both in `src/agents/archive/master_editor_v2.py` — the base-class writer call that **both**
the enhanced and SI pipelines reach (production `master_editor.py` overrides `_call_claude_writer`
only to add content-filter retries, then delegates via `super()`). Verified there are exactly two
definitions of that method in the tree, so there is no third path that bypasses this.

1. **`THINKING_DISPLAY_MODELS`** (module level, after the imports) — the models whose `display`
   defaults to `"omitted"`: `opus-4-7`, `opus-4-8`, `opus-5`, `sonnet-5`, `fable-5`, `mythos-5`.
   `display` is sent **only** for these. Opus 4.6 and Sonnet 4.6 are deliberately absent: they already
   default to `"summarized"` and do not accept the parameter, so passing it unconditionally would
   400 any Opus 4.6 A/B arm. This mirrors how `apply_effort` omits `output_config` for old models.
   Substring matching was checked against nine model IDs — `opus-4-5` does not false-match `opus-5`,
   and `sonnet-4-5` does not false-match `sonnet-5`.

2. **`_call_claude_writer`** — `thinking_chars` (an `int`) becomes `thinking_text` (a `str`); the
   deltas are accumulated rather than counted; and the text is written to
   `output/debug/{debug_prefix}_thinking_psalm_{N}.txt`, beside the existing response file. The
   token-count log line is preserved, now derived from the accumulated text so there is one source.

**Cost: $0.** `display` controls visibility only — the thinking happens and is billed into
`output_tokens` under every setting. This reasoning was already being paid for on every writer run
and thrown away.

**The instrument now reports its own death.** If `display` was requested and no thinking comes back,
an `elif` branch logs a WARNING naming the model. Session 327's real failure was not the missing
parameter but that an empty counter is indistinguishable from a quiet run; a warning is not.

### What this can and cannot answer

Stated plainly, because the author's question was about seeing the model's "inner workings":

- **Available**: a model-generated **summary** of the reasoning. The raw chain of thought is never
  returned on Opus 5 under any setting. A summary can rationalise after the fact, so this is a
  **hypothesis generator** — confirmation remains `ab_writer_prompts.py` (prompt varies, model fixed).
- **Not available**: activations, attention over the prompt, which rule fired when. That is
  mechanistic interpretability and requires open weights. No proxy was substituted for it.

On the Talmudic item specifically, the capture does separate two diagnoses that call for **opposite**
fixes: the writer weighing the inferential step and cutting it (something competes with RULE 5 — the
fix is subtractive) versus the step never arising at all (RULE 5 is not reaching the behaviour — the
fix is a demonstration, not more rule text). Three sessions have now attempted this failure without
being able to tell those apart.

### On the "70,000 characters is getting in our own way" hypothesis

Half right, and the project's own record says which half. **Length is not the variable**: arm B WON
while making the prompt **7,325 characters longer** (S371), and arm A's deletion of the 24-item
checklist made the guide **13% longer**, not better. The standing five-instance prior (S368 copy
editor, S370 RULE 8b, S371 arms C/B2/B3) is about a **kind** of instruction — exhortation, added text
intended to produce restraint — not about a character count. The right experiment is therefore a
**conflict audit** of the prompt (read it cold, list every place two rules pull opposite ways, check
whether the Talmudic failure sits on one), **not a shortening pass. Not run this session.**

### Also committed (not this session's work)

An intro-recovery fix was already sitting uncommitted in the working tree from a prior session, in
the same file, and is included in this commit rather than left dirty. `_parse_writer_response` now
falls back to "everything before the VERSE COMMENTARY header" when the writer omits
`### INTRODUCTION ESSAY`, stripping a leading `# <title>` line. On Psalm 1 (S374, Opus 5) the writer
opened with its own essay title instead of the expected header, and the pipeline wrote a
**zero-byte introduction** that the copy editor then ran on — the same silent-loss shape again.
**This session neither wrote nor tested that change.**

### Files changed

- `src/agents/archive/master_editor_v2.py` — `THINKING_DISPLAY_MODELS`; thinking capture in
  `_call_claude_writer`; (pre-existing) intro recovery in `_parse_writer_response`
- `CLAUDE.md`, `docs/session_tracking/IMPLEMENTATION_LOG.md` — session documentation

No scripts were created or changed, so `scriptReferences.md` is untouched. The smoke test was written
to the session scratchpad, not the repo — it is a one-shot verification, not a maintained tool.

### Watch

- **No writer run has yet exercised the capture.** The author will read the first thinking file on
  his next psalm. Until then the feature is verified only by the standalone smoke test above.
- The `elif "display" in thinking_cfg` warning branch is **unexercised in the live pipeline**.
- The RULE 5 / Talmudic question is **diagnosed only when that file is read** — nothing about the
  writer's behaviour has changed this session, only the visibility into it.
- The prompt conflict audit is the open agenda item, alongside the carried-forward
  `NEXT_SESSION_PROMPT_session_372.md` items (affect work, B4's unread scorecard, Opus 5 vs 4.8).

---

## Session 375 (2026-08-05): Quoted poems rendered as prose — three renderer bugs, a dossier-driven lineation backfill, and the LXX budget (median 44% of verses)

### Trigger

The author read the Session-374 Psalm 1 output and raised three items, with screenshots: (1) three
passages whose argument is hard to follow; (2) *"the format of the English translation of poems could
definitely be better/easier to read/easier to see as poetry"*; (3) *"the Yiddish poem's typeface was
too small. Hebrew letters should always be 13 pt."* Then, separately: *"there's a LOT of LXX. I like
its use, esp when it differs or adds nuance… but it's too much! maybe no LXX in more than 2/5 of
verses, and then the writer chooses the most interesting examples?"*

Instruction was explicit: fix (2) and (3) and rerender, then give thoughts on (1).

### 1. HEBREW IN BLOCK QUOTES HAS ALWAYS BEEN A POINT TOO SMALL

`_add_inline_runs` passed the **Latin** point size into `_mark_run_hebrew`, which writes it to
`w:szCs`. Everywhere else in the document Hebrew is set 1pt over the Latin body (13 vs 12) — the
convention `_set_style_complex_size` applies to the `Normal` and `BodySans` styles, because Times New
Roman Hebrew reads visually smaller than Aptos at the same size. But the two `set_font=True` callers
are **bullets and block quotes**, and block quotes are exactly where poems live.

Audit of the Ps 1 DOCX: 4 Hebrew runs at `szCs=24`, all four the Manger quatrain; everything else 26
or inheriting 26. Fixed to `font_size + 1`, which preserves the deliberate 9pt/10pt methods-section
pair. **Reported to the author**: the bibliography's Hebrew stays at 10pt by design and is the one
place "always 13pt" does not hold.

### 2. THE TRANSLATION OF A POEM WAS BEING RENDERED AS BODY PROSE

Two different shapes in the corpus, and the renderer mishandled both:

- **Translation inside the block** (21 of 60 multi-line quote blocks — Ps 53's Lorca, Akhmatova, and
  the Shabbat zemer): the writer separates original from translation with a bare `>`, which
  `_collect_quote_block` **dropped**, and then set the whole block italic. Original and translation
  ran together as one undifferentiated slab — 18 identical italic lines.
- **Translation left in the prose** (12 spans, incl. all three Ps 1 poems): rendered as body text
  glued to the commentary, so the reader never sees it as the poem's other half.

Three renderer changes, all in `document_generator.py`:

1. **`_lift_following_translation`** pulls a prose translation into the quote block. Narrow by
   design (multi-line block, no translation already present, quoted span ≥40 chars): over the 26
   finished guides it fires on **12 spans, all genuine translations**, never on the short quoted
   phrases ordinary commentary opens with.
2. **`_classify_quote_lines` / `_render_quote_block`** tag each line original / translation /
   attribution / break. The translation is set **UPRIGHT against the italic original**; the seam
   always gets a 6pt gap whether or not the writer marked it (some guides use a bare `>`, some a
   blank markdown line which is absorbed as invisible, some nothing). A block whose FIRST line is
   quoted is an ordinary English quotation, not a translation pair, and stays italic.
3. **` / ` renders as a real line break** inside quoted verse. This was the surprise: the writer
   already lineates with slashes, inherited from the echoes dossier, and **24 quote lines carry the
   mark** — they were printing literal slashes mid-verse. Guarded: 23 of the 24 are verse; the
   exception is Ps 43's chiasm DIAGRAM (`**A** — deceit / **B** — darkness`) whose pairing is the
   point, and the bold markers identify it, so `lineate` is withheld from any line containing `**`.

**Regression**: rendered all 40 finished guides under the pre-change and post-change generator and
diffed paragraph text plus per-run italic/`szCs`/indent — **7,540 paragraphs compared, 16 psalms
changed, every change one of the three above**. Ps 55's four translations are the largest win: they
had been unindented body prose with literal slashes.

### 3. LINEATION BACKFILL — the line breaks were recoverable, from the dossier

Ps 1's three translations had no slashes at all. But the echoes dossier lineates every translation it
supplies, and it held all three poems at **4 lines each**, matching the originals. The writer had
flattened *and* lightly reworded them (dossier "granted me at once" → guide "gave me at once"), so
the breaks could not be transplanted by string offset.

New `scripts/lineate_poem_translations.py` aligns the two token streams with difflib. The mapping
detail that matters: a break inside an EQUAL run carries its offset over exactly, and a break inside
a **rewritten** span is placed at the START of the rewrite rather than past it — a first attempt
using `get_matching_blocks` put the Borges break after "gave" instead of before it, and Parmenides
one token late. A second refinement pulls a break back past a comma or dash when it left a one- or
two-word fragment dangling.

**Safety**: every insertion is round-tripped — stripping the inserted marks must reproduce the
guide character for character — so the script can reflow a translation but cannot alter a word of
one. **Line breaks come from the dossier, never from a model.**

Ps 1: 3 translations, 4 lines each against 4-line originals. Corpus-wide it touches **nothing else**,
correctly: the others already carry the mark, or aren't in the dossier, or are prose quotations
(Ps 62's Simone Weil) that should not be lineated.

`RULE 12` gained a `HOW TO SET A QUOTED POEM` format spec with the Lorca shape as the worked example,
so new psalms emit the lineated form and this script stays a backfill.

### 4. THE LXX BUDGET — the RULE 8b problem in a second place

Measured before changing anything, splitting each guide on `**Verse N**` and counting a verse once if
it cites the Greek at all:

| | |
|---|---|
| median fraction of verses carrying the LXX | **44%** |
| psalms over the author's 2/5 line | **23 of 42** |
| worst | Pss 55, 134 at **100%**; 61 at 89%; 53 at 86%; **Ps 1 at 83%** (5 of 6) |
| lowest | Ps 72 at 5% |

**The mechanism is identical to the commentator problem RULE 8b was written for.** The Greek is
supplied on every verse of every psalm, so like the unranked commentator dossier it is always to hand
and always usable, and the "Textual Criticism" angle carried no budget and no selection criterion.

Crucially — and this is stated in the rule — **this is not a quality failure**. The author's own
reading was that the instances individually do differ or add nuance; that is exactly why the volume
grew, and why no admission test would have caught it. It is a failure of proportion.

The budget therefore lives inside RULE 8b as an explicit carve-out from its *"quotation of biblical
parallels remains generous"* clause: **at most 2 verses in 5**, a ceiling over the whole psalm, and a
RANKING instrument in the sense of RULE 8b's four steps — rank on (1) Vorlage evidence, (2) the Greek
settling what the Hebrew leaves open, (3) a word choice carrying a theology the Hebrew never states
(βουλῇ for both councils; μελετήσει for the murmuring); cut first the Greek that merely confirms, and
the second Greek observation on a verse that already has one. Ends with *"keep the insight, drop the
citation, and do NOT refill the room"* — **ceiling language only**, no "spend what you save", per the
Session-370 amendment that backfired. The angles list points at it.

New `scripts/check_lxx_density.py` scores any guide against it. Structural presence only, never
wording (§7 canary lesson).

### 5. ITEM 1 — analysed, implemented, then REVERTED at the author's request

The three flagged passages resolved into two mechanisms:

- **v.5's "the article says the readers know" and the Sanhedrin 109b gapped verb are the same
  failure**: the load-bearing feature is not on the page. `בְּ + הַ` collapses into `בַּ`, so the
  definite article is a vowel, not a letter; a gapped verb is an absence by definition. **RULE 3b-2
  exists for exactly this** ("point, don't name") but ranks **"bold the exact letters" first**, and
  in both cases there is nothing to bold — the technique ranking dead-ends and the model falls back
  to naming. Proposed fix was techniques 5 and 6 (*show the form the word would otherwise have had*;
  *print the gap*) — `בְּמִשְׁפָּט` set against `בַּמִּשְׁפָּט`, and `וְחַטָּאִים ______ בַּעֲדַת צַדִּיקִים`.
- **The אַשְׁרֵי line is a different animal**: *"The righteous get the middle; the wicked get the edges
  and the final syllable."* Not a missing step — a closing sentence that fuses three separate
  framings (first-and-last words; the רְשָׁעִים bracket, which sits *inside* both verses; the closing
  syllable) into a fourth assertion none of them supports. The author's own objection kills it:
  if the first word is אַשְׁרֵי, the wicked do not have that edge.

Both were implemented, then **removed at the author's call**: *"I don't think the extra characters
are worth it."* Prompt went 73,705 → 79,333 → **75,777** (+2.8% net: the LXX budget and RULE 12's
poem spec). The analysis is deliberately **not** preserved elsewhere — the author declined the offer.

**Recorded because it will recur**: RULE 3b-2's technique ranking assumes a locatable letter, and
this is now the second time (after Ps 71's "the conjunction is doing all the work") that an
author-reported failure has landed in that rule's blind spot.

### 6. A PHRASING LESSON — the prompt's own RULE 7b would have caught me

The RULE 5 addition originally closed on *"A closing line is a claim, not a cadence."* The author
asked what it meant. Checking it against the prompt: RULE 7b is titled "THE APHORISM THAT ONLY SOUNDS
LIKE ONE", already uses "cadence" three times in that sense, and already bans the "X, not Y"
manufactured frame — so the line was redundant, was an instance of the shape it warned against, and
**misfiled the failure**: RULE 7b's test is "strip the balance and ask what the reader now knows",
and the אַשְׁרֵי sentence *passes* it. The sentence is not empty. It is false. It was replaced with a
mechanism and a check before the whole block was reverted.

**Standing note**: apply RULE 7b's own test to prompt edits. Two aphorisms this session were doing
rhythm rather than work, one of them inside a rule about that exact failure.

### Files changed

- `src/utils/document_generator.py` — Hebrew size fix; `_collect_quote_block` keeps the bare `>`;
  new `_classify_quote_lines`, `_render_quote_block`, `_add_quote_text`, `_lift_following_translation`;
  both quote-block callers rewired to the shared renderer.
- `src/agents/master_editor.py` — RULE 12 poem format spec; RULE 8b Septuagint budget; angles item 7
  pointer. (RULE 3b-2 and RULE 5 additions were reverted; both rules are byte-identical to Session 373.)
- `scripts/lineate_poem_translations.py`, `scripts/check_lxx_density.py` — new.

### Watch

- **The LXX budget takes effect only on the next writer run.** Ps 1's 83% is baked into the existing
  text, as are the two item-1 passages. `check_lxx_density.py` is the gate.
- **Ps 1's guide text is unchanged** — this session fixed formatting only. A writer rerun on the
  existing dossier (~$2) is what would apply the budget and the item-1 material to Ps 1 itself.
- `_lift_following_translation`'s 40-char floor is tuned on 26 guides; a future guide could open a
  paragraph with a long non-translation quotation right after a poem.
- The RULE 12 poem spec is un-A/B'd, like every writer-prompt change since Session 373.

---

## Session 374 (2026-08-05): Literary echoes review — PASS 4 HAD BEEN DELETING 40-84% OF VERIFIED ECHOES; per-entry verification; corpus-wide author ledger; the second generator is measured and OFF

### Trigger

The author asked for a review of the literary-echoes components: *"we developed those a couple months
ago and the world of LLMs has changed since then. Is there a way we could get better results and/or
less expensive high-quality output?"* Then, after the findings: *"let's do all four"*, with the
refinement *"perhaps for the second pass 1 generator we could use one of the less expensive opus
models, like 4.8."* Then: run Psalm 1 and compare against the pre-change run.

### 1. PASS 4 WAS SILENTLY EATING FINISHED WORK — the headline

Counting `####` author blocks in and out of the old LLM "reconstruction" pass, across all 26 runs:

| Psalm | echoes in | rejected by Pass 3 | echoes out | kept | Pass-4 output ends |
|---|---|---|---|---|---|
| 69 | 25 | 1 | 4 | **16%** | `...ain't got no place to go. \n> ...` |
| 70 | 19 | 2 | 7 | **37%** | `...You got a lotta nerve \n> To say` |
| 71 | 19 | 1 | 9 | **47%** | `...And their eyes are` |
| 72 | 18 | 1 | 11 | **61%** | `...Wasting time in the unemployment lines \n> Sitting` |

Every one stops **mid-quotation**. None hit `max_completion_tokens=32000` — Ps 71 emitted 2,784
tokens of a 32,000 budget. The model self-terminated, which is exactly the gpt-5.1 behaviour the
module's own comment documented and assumed gpt-5.4/terra did not have. `finish_reason` was never
checked: `response.choices[0].message.content` was read unconditionally.

**Psalm 71 is the psalm every writer-prompt A/B since Session 370 has run on**, and its dossier was
missing half its verified echoes the whole time. Session 372's "arm E produced 49 quoted lines,
highest ever" was scored against a file with 9 of 19 echoes. Overall retention across all 26 runs
was 81%.

**Fix: Pass 4 is gone.** Pass 3 now returns a structured per-entry verdict and the document is
rebuilt by string manipulation in the new `src/agents/literary_echoes_parser.py`, which cannot stop
early. A second benefit: Pass 4's instruction 7 was *"do not substantively alter surviving ones"*,
unenforceable when a model regenerates the whole document. It is now enforced by construction —
analysis prose is copied byte-for-byte and only a heading or quotation block the verifier explicitly
corrected is ever substituted. Verified on the live Psalm 1 run: **20/20 analysis paragraphs
byte-identical** to their source pass.

### 2. Three more silent failures found in the same audit

- **Empty generations were swallowed.** `response.text or ""` turned a failed Gemini call into an
  empty string and the pipeline carried on. 3 of 26 runs lost a whole pass (Ps 1 and 68 lost Pass 1,
  Ps 55 lost Pass 2); Ps 1 shipped a 6,831-byte file against a ~15K norm. Every call now validates
  that it produced at least one author block, retries, then raises.
- **The pricing table was a stale duplicate.** The module carried its own copy with terra at
  $2.50/$15.00, six weeks after Session 373 corrected `cost_tracker.PRICING` to $2.00/$12.00 — the
  docstring said *"Keep in sync"* and it was not. Now reads `cost_tracker.PRICING`, the one table.
- **Reasoning tokens were double-counted and cached input was billed as fresh.** `src/utils/openai_usage.py`
  exists to document exactly this trap and literary echoes had never been migrated to it. Pass 3's
  prompt is ~11k tokens but billed ~125k input, because the web-search loop resends context each
  round and nearly all of it is cache hits. On a representative call the reported cost drops **53%**
  from the three fixes combined.

### 3. Per-entry verification (Pass 3)

One call per entry instead of one call per document, fanned out over 6 threads, returning
`{verdict, corrected_heading, corrected_quotation_block, reason}` keyed to a parser-assigned ID.
**Every ambiguous case fails safe toward KEEPING the entry** — a malformed verdict, an unparseable
response, or a dead verifier leaves the echo in place and logs it. That direction is deliberate: the
bug this rewrite exists to fix was silent content loss.

On Psalm 1 it caught a real fabrication — Anna Margolin, where the verifier established the cited
poem is real but *"its full text contains neither these Yiddish lines nor this translation"* — and
applied 7 precise textual corrections (a wrong Hebrew word in Ibn Ezra's line 2, an omitted Natan
Zach line, a Devanagari transcription fix). Wall clock **178s → 74s**.

**Honest cost note:** the fan-out is NOT cheaper per entry. Batched verification scaled sublinearly
(~6.2k input tokens/entry across the 23 healthy runs); per-entry is ~12.1k, because the fixed prompt
overhead is paid once per entry. 35% of that is served from cache. The savings come from Pass 4's
removal and the pricing fixes, not from the fan-out — which buys the speedup, the structured
verdicts, and the deterministic rebuild.

### 4. Corpus-wide author ledger

`EXCLUSION_WINDOW = 4` could only prevent *adjacent* repetition, but the Second Echo Principle is a
claim about the whole 150-psalm series. New `AuthorLedger` rebuilds from the canonical files every
run (so a hand-edited file can never leave it stale) and bans two ways: used in the last 4 psalms,
or used in ≥3 psalms ever. On Psalm 1 it saw **289 authors** and banned 100, where the old scan saw
31. Author keys are accent-folded, so Kamo no Chōmei matches an earlier "Chomei".

Worth recording: the current tier-override prompts are working well. Across the 24 API-pipeline
psalms there is **zero** banned-author leakage, only 4 psalms exceed the ≤2 canonical-slot cap (by
1–2), and max reuse is 4× over 230 unique authors. The ugly corpus numbers (Shakespeare 14×, Homer
and Dante present) are all from **legacy pre-tier-override files**. The ledger is insurance for
scale, not a fix for a present failure.

### 5. The second generator: built, measured, and OFF by default

The idea is sound and the merge worked — on Psalm 1, Sonnet 5 supplied **11 authors Gemini never
reached, with 2 overlaps out of 13**. But it does not work on any Anthropic model with the current
Pass-1 prompt:

| model | effort | max_tokens | result |
|---|---|---|---|
| opus-4-8 | high | 32k | content-filter block (×3, live run) |
| opus-4-8 | high | 32k | block (softened profanity section) |
| opus-4-8 | high | 32k | block (no-modern-lyrics restriction) |
| opus-4-8 | medium | 32k | block |
| opus-4-8 | medium/high | 64k | block, block |
| sonnet-5 | high | 32k | no block, but **0 visible chars** — all 32k spent thinking |
| sonnet-5 | medium | 64k | block |
| sonnet-5 | **low** | 64k | **runs**, but writes its deliberation into the document |

That last one produced `#### Gwendolyn Brooks — not eligible (American, but let me choose properly)`
followed by *"I'll replace with a verified fit:"*, and a quotation block whose attribution line read
*"Actually let me choose a securely recalled Waits passage instead."* Parsed naively that puts a
fabricated author into the writer's dossier, so `drop_malformed` now rejects any entry lacking a
quotation block or analysis — whatever model emitted it.

Two diagnostic errors worth recording so they are not repeated: probe 1 capped `max_tokens` at 4,000
and every variant returned 0 chars, which proved nothing (thinking ate the budget); and Sonnet 5's
first "PASS" was read as model-specific immunity when it had simply produced no output — it blocked
as soon as it had room to write. **Not attempted, and the obvious next step:** a non-Anthropic second
generator. `gpt-5.6-terra` is already wired for Pass 3, so the key and cost model exist.

`apply_effort` was also the wrong tool here — it is the single source of truth for the three
deep-reasoning agents, and inheriting their `high` is what starved Sonnet 5 of output room. Pass 1b
now sets effort explicitly.

### 6. Psalm 1: before vs after (the author's requested comparison)

Ps 1 was one of the three broken runs, so the old baseline is a crippled document.

| | before | after |
|---|---|---|
| echoes delivered | 6 | **20** |
| document bytes | 5,893 | 22,015 |
| verses covered | 4 of 6 | **6 of 6** |
| Pass 3 wall clock | 178s | **74s** |
| cost (re-priced correctly) | $0.65 | $1.14 |
| **cost per delivered echo** | $0.109 | **$0.057** |

Projected steady state on a healthy psalm, from re-pricing the 23 good runs: **$0.90 (−8%)** with the
second generator off, against ~19% more echoes surviving. Old artifacts preserved at
`output/psalm_1/literary_echoes_PRE_S374/`.

### Watch

Psalm 1 is **one psalm, and a broken baseline** — the −8% steady-state figure is a projection from
re-pricing, not a second live comparison; re-running a psalm that worked before (72) would settle it.
The four psalms whose dossiers were truncated (69-72) still hold their damaged files and would need
re-running to recover the lost echoes. `LIFETIME_BAN_AT = 3` is a guess that has never been exercised
at scale — if generators start failing quotas, raise it.

### Files

New: `src/agents/literary_echoes_parser.py`, `tests/test_literary_echoes_parser.py` (41 tests),
`docs/prompts_reference/literary echoes pass 3 - per entry.txt`. Rewritten:
`src/agents/literary_echoes_agent.py`, `scripts/run_literary_echoes.py`. Touched for the removed
Pass 4 / renamed methodology labels: both pipeline runners, `document_generator.py`,
`combined_document_generator.py`, `commentary_formatter.py`. 105 tests pass repo-wide.

---

## Session 373 (2026-08-02/03): Arm E to production; Hebrew bold never rendered in Word; the copy editor was eating quotation marks; commentators 7 → 6 → 11; PRODUCTION WAS NEVER ON OPUS 5; two pricing rows wrong

### Trigger

The author read `Psalm 71 (Arm E - translation slot).docx` and approved it for production, with four
follow-ups: (1) *"in the final DOCX there were no bolded letters. should there have been?"*,
(2) remove Metzudat David from the Sefaria request and every mention of it, recording for posterity
that *"this commentary is VERY rarely cited"*, (3) two spots where the English after a long Hebrew
quotation was missing a quotation mark or led with a stray apostrophe, (4) three places where an
explanation stopped one step short — with the standing instruction *"No need to fix any of these in
the existing document — I just want you to think about how to ensure that our pipeline produces more
clear explanations."*

### 1. Arm E is production

`variant_e(MASTER_WRITER_PROMPT_V4)` was verified **byte-identical** to
`output/psalm_71/_prompt_ab/E_translation/_prompt_template.txt` — the exact template that produced the
guide the author read — and then applied to `master_editor.py` as a single whole-string replacement
(−10,186 chars). The SI pipeline derives its prompt from V4, so it inherits the translation slot
automatically (checked). `variant_d` / `variant_e` are now no-ops **by construction**: both call
`_cut` on the two `VALIDATION CHECK` blocks, which no longer exist, so they raise during
`ab_writer_prompts.py`'s pre-flight build — before any writer call is paid for. Verified.

Production then diverges from the tested template by two deliberate, author-requested deltas: the
Metzudat David removal (−31 chars) and the new RULE 5 (+2,755). **Neither has been A/B'd.**

**Dangling reference, deliberately left:** RULE 8 and RULE 8b still say a handled phrase "satisfies
PHRASE COVERAGE", a rule arm E deleted. Those two sentences were present in the arm that measured
well, so removing them is an untested delta and was not taken. Worth cleaning next time the prompt
is varied.

### 2. THE BOLDED HEBREW LETTERS WERE ALWAYS THERE — WORD WAS IGNORING THEM

Answer to the author's question: **yes, there should have been nine.** The markdown had them, the
DOCX had them, python-docx reported `run.bold = True` on the right runs, and the runs were split
correctly (מִ | יַּ | ד). Word rendered none of them.

**Cause:** `w:b` applies to LATIN text only. Every Hebrew run this generator emits carries `w:rtl`,
and for a complex-script run Word takes bold from **`w:bCs`**, which the document did not contain
even once (`w:bCs` count: 0, `w:rtl` count: 298). This is the identical failure the codebase already
knew about for size — `_set_style_complex_size` exists precisely because `font.size` sets `w:sz` and
not `w:szCs` — and it had simply never been extended to bold.

**What is certain and what is not.** Certain: no delivered DOCX has ever contained a single `w:bCs`,
so no Hebrew bold has ever been specified the way OOXML specifies it for complex script. Not certain:
whether that is *why* the author saw no bold — some Word builds fall back to `w:b` for a
complex-script run, and after the fix shipped the author confirmed *"I DO see the bolded letters now"*
without our having established which file that was. Either way the markup is now correct rather than
relying on a fallback, and RULE 3b-2's technique 1 — which the rule ranks as *"the sharpest tool you
have"* and which Session 371 measured at 5–12 uses per arm — is no longer depending on one.

**Fix:** `_mirror_bold_to_complex_script()`, a post-pass beside `_join_rtl_runs_across_whitespace`.
Copies `w:b` → `w:bCs` (with `w:val`, so an explicit off stays off) on any run carrying `w:rtl` or
containing complex-script characters — the character test covers `_add_hebrew_block_paragraph`, whose
runs take direction from the paragraph's `w:bidi` and carry no `w:rtl`. A post-pass, not a change to
`_mark_run_hebrew`, because several code paths set `run.bold` *after* marking the run Hebrew and a
post-pass cannot be defeated by ordering.

**BOLD ONLY — italic is deliberately not mirrored.** The first implementation did both, and a check
of the output found 2 Hebrew runs that would newly render italic: the lines of a quoted piyyut inside
a block quote, which `_apply_quote_format` italicises wholesale. Hebrew has no italic form, so Word
synthesises an oblique. Leaving `w:iCs` unset keeps Hebrew upright, exactly as every guide to date has
rendered it. Verified in the regenerated file: `w:bCs` 203, `w:iCs` **0**, nine bolded letters all
carrying `bCs`.

Regression: psalms 41, 65, 68, 23 rebuilt — 0 empty bold runs, 0 italic Hebrew, no other change.
Runs whose `w:b` is *absent* are untouched, so style inheritance is unaffected.

### 3. THE COPY EDITOR HAS BEEN DELETING QUOTATION MARKS FOR MONTHS

The author's first formatting report — `hoping in You is not because "` with no opening quote — was
**not** a DOCX bug. `psalm_071_edited_verses_pre_copy_edit.md` reads `היא ג"כ מאתך, "hoping in You…`
and `psalm_071_edited_verses.md` reads `היא גכ מאתך, hoping in You…`. Two characters gone, and
**the copy editor's own change list does not mention it.**

**Cause:** `CopyEditor._strip_quotes_around_source_text` exists to remove quotes that *wrap* a pure
Hebrew/Greek span (they orphan visually when BiDi wraps the line). But rabbinic Hebrew writes geresh
and gershayim as bare ASCII `'` and `"` glued to a letter — ג"כ, מה', ר"י, הקב"ה, אע"פ. The `"`
inside ג"כ opened a "quoted span" that ran through the following Hebrew and closed on **the real
opening quote of the English translation**, deleting both.

**Fix:** two lookarounds — the opening quote must not be preceded by, and the closing quote must not
be followed by, a source-language character. An abbreviation mark always abuts its letter; a quote
wrapping a span never does, because a word boundary separates it.

**Scope of the damage, measured over all 114 pre-copy-edit files in `output/`:** the old code
performed **220** strips, of which **25 were not quotes** — Hebrew abbreviations in Psalms 53, 55, 57,
61, 68, 70, 71, 134 and others, plus **Sappho's Greek elisions** in Psalm 55 (`δ' ὀλίγω 'πιδεύης`
→ `δ ὀλίγω πιδεύης`), which the widened guard also catches. The guard covers the whole
Hebrew block **U+0590–U+05FF including nikud**, which was needed: Psalm 53's הַתִּי"ו and the
baseline arm's בְּסָמֶ"ךְ carry a vowel point immediately before the mark. Eight unit cases pass,
including the two behaviours the helper exists for (wrapped Hebrew and wrapped Greek still stripped).

### 4. And a second, unrelated bug at the same shape (this one WAS the DOCX generator)

The author's other report — `', "so Your righteousness` — has a different cause. In
`_split_long_hebrew_block`, `heb_word` spans `U+0590-U+05FF`, so an ASCII geresh closing the last
Hebrew word (כולם הם מה') falls outside the match and is pushed into the English continuation, where
the leading-punctuation strip cannot remove it because it no longer starts with a comma. Fixed by
absorbing trailing marks back into the Hebrew block, **guarded** so a span that is genuinely *wrapped*
in quotes keeps its closing quote outside and does not end unbalanced.

Regression over **28,675 paragraph lines** of production markdown: behaviour changes on **2**, both
improvements of the same artifact class (Ps 67 `", "for they will say` → `"for they will say`;
Ps 16 `” — because God` → `— because God`).

### 5. Metzudat David removed — and the author's intuition was right by 7x

Measured across the **71 production guides**, dossier entries supplied vs the commentator's name
appearing in the finished commentary:

| commentator | supplied | cited | rate |
|---|---|---|---|
| Radak | 636 | 444 | 70% |
| Rashi | 470 | 365 | 78% |
| Ibn Ezra | 627 | 241 | 38% |
| Malbim | 452 | 210 | 46% |
| Meiri | 622 | 107 | 17% |
| Torah Temimah | 163 | 72 | 44% |
| **Metzudat David** | **610** | **60** | **10%** |

**Third most supplied, least used, by a factor of seven** — under one citation per guide from a supply
the size of Ibn Ezra's. The reason is structural, not accidental: it is running paraphrase by design,
which is exactly what RULE 8b's admission test rejects. Removing it drops ~8.6 dead glosses per psalm
out of the unranked dossier and saves a Sefaria round-trip per verse.

Removed from: `commentary_librarian.py` (the actual request — `COMMENTATORS` is now 6, with the table
above recorded in a comment at the point of decision), `micro_analyst.py` (both commentary-mode
templates, "all 7" → "all 6"), `research_assembler.py` (module docstring + the dossier's own
bibliography line), `synthesis_writer.py` (×2), `beta_reader.py` §5b, `master_editor.py` (×4 — RULE
8b's "does it by design" sentence and the two FAILED exemplars now say "a commentator", and the
STAGE-4 read list), five pipeline runners' section-header patterns, `score_prompt_ab.py`'s count list,
and the four active docs — `DEVELOPER_GUIDE`, `CONTEXT`, `TECHNICAL_ARCHITECTURE_SUMMARY`,
`HOW_THE_PSALMS_COMMENTARY_PIPELINE_WORKS`, plus `Documents/How Psalms Readers Guide works`. Archives
and historical log entries left as the record they are.

**`writer_prompt_variants.py` was edited in lockstep with `master_editor.py`.** Not cosmetic: arm B's
blocks are no-ops only because `_insert_before` finds them *already present* in the prompt. Change one
copy and not the other and `variant_b` stops recognising the block and silently inserts a stale
duplicate — the exact hazard that file was written to prevent.

### 6. The clarity item: RULE 5 now asks for the STEP

The author's three examples share one shape, and it is not a shape any existing rule catches:

- **v.6** — "Sotah 45b… cites this verse for the head: *from my mother's innards You cut me*." Nothing
  in the quoted clause says *head*. A conclusion with no visible route to it.
- **v.8** — Berakhot 50b's three-way ruling reported in full, then the verse used to explain why a full
  mouth cannot bless. But the ruling lets *unpleasant* food stay in the mouth, and the guide never said
  why the verse doesn't rule that out too. A distinction explained on one side only.
- **v.19** — Malbim set up as contrasting natural deliverance against miraculous, and the commentary
  never said which one this verse is. A binary raised and left unresolved.

RULE 8 asks for a payoff and each paragraph *has* one. RULE 8b's admission test passes — all three
genuinely change the reading. RULE 3b-2 is about grammar terms. **Nothing in the prompt asked the
writer to show how an inference was reached.**

Fixed at RULE 5, which already owns "don't just cite, explain the connection" and was a single
unillustrated sentence — the weakest profile in the prompt by Session 371's finding. It now carries
the three real failures as worked BROKEN/FIXED pairs (the arm-B method, and the author caught all
three, which is the provenance that block asks for), points at the prompt's existing Ḥullin 60a
exemplar as the model of the move (*"And because 'horns' precede 'hooves' in the verse, they inferred
the primeval beast emerged from the earth head-first"*), and closes with a **cut** option so it is not
purely an instruction to add words: a derivation whose step you cannot show in a clause fails RULE
8b's admission test, because material that would change the reading *if only the reader could follow
it* does not change the reading.

**Arm E raises the stakes on this.** Freed from coverage duty, the writer now selects purely on
interest — and the interesting material is disproportionately the *inferential* material (rabbinic
derivations, commentator reasoning chains), which RULE 8b explicitly protects and tells the writer to
squeeze LAST. The guide is getting denser in exactly the content that needs a step shown.

**No metric for this one.** It is a semantic property, not a structural count, and inventing a regex
proxy would repeat the §7 canary mistake. The beta reader could judge it, but it is OFF and its
counters carry ±6 noise. The measurement is the author reading the next guide.

### 7. Five commentators added — the dossier goes from 6 sources to 11

Author's request, late in the session: add **Minchat Shai**, **Malbim Beur Hamilot**, **Chomat Anakh
(Chida)**, **Romemot El (Alshich)** and **Metzudat Zion**, with the Chida and the Alshich flagged
*"use with judiciousness for a different perspective"* — and *"make sure they are listed in the
methods section at the end of the DOCX."*

**Verified live before wiring anything.** All five resolve on Sefaria under exactly the names given.
Coverage measured over 36 real verses (all of Ps 71, plus Ps 23:1–6 and Ps 1:1–6):

| source | verses with text | avg Hebrew chars | English on Sefaria |
|---|---|---|---|
| Romemot El (Alshich) | **100%** | 763 | no |
| Minchat Shai (Norzi) | 58% | 598 | no |
| Metzudat Zion | 50% | 65 | no |
| Malbim Beur Hamilot | 36% | 119 | no |
| Chomat Anakh (Chida) | 19% | 838 | no |

Two things in that table drove the implementation. **None of the five carries an English
translation**, so the writer is reading and rendering them itself — worth knowing before anyone
debugs a missing gloss. And the two shapes are opposite: **Chomat Anakh and Minchat Shai are
naturally selective** (they speak only where they have something, so they cost little), while
**Romemot El is on every verse and long** — roughly 18K Hebrew chars per psalm on its own, which
makes it the single likeliest source to crowd out better material.

**Metzudat Zion is not a reversal of §5.** The Metzudot are two separate works by the same family:
Metzudat *David* is the running paraphrase that failed the admission test 90% of the time and was
dropped; Metzudat *Zion* is the glossary — one hard word, one definition, ~65 chars. A word gloss is
a different thing from a paraphrase and is cheap. Noted in a comment at the point of decision so a
future reader does not "fix" the apparent contradiction.

**RULE 8b now says what each source is FOR.** Ranking (step 1 of the budget) is impossible for a work
the model cannot identify, and five of eleven are now unfamiliar. Each got a characterisation tied to
its measured shape: Minchat Shai *"is not a commentary at all"* and is **added to the protected
category** beside Torah Temimah, on the same logic — when a spelling, accent or variant is at issue
it is the only source in the bundle that can settle it; Metzudat Zion is *"almost never worth a
citation — use it the way you would use a dictionary, silently"*; Malbim Beur Hamilot is the
near-synonym specialist; **Romemot El is held HARDER than instinct suggests, explicitly because
volume is not insight**; and the Chida's scarcity is named as a signal worth respecting. The author's
"judiciousness" instruction is rendered for both outsider voices as a test rather than a mood: quote
them **when they see the verse differently from everyone else on the page**, cut them first when they
merely elaborate what Radak already said. STAGE 4 closes the obvious loophole — *"adding five sources
did not raise the Tier-1 budget by one quotation; it widened the field you are ranking."*

**The DOCX methods section names the authors, not just the works.** The line is generated from
`commentary_counts`, so the new sources appear automatically — but as bare keys, and a reader who
meets "Chomat Anakh (5)" in a bibliography has no way to know that is the Chida. Added
`COMMENTATOR_DISPLAY` / `display_name()` in the librarian, used by both readers of that data
(`document_generator.py` and `commentary_formatter.py`) via a defensively-imported helper — the
methodological summary must never be the reason a document fails to build. Verified by rebuilding
Ps 71 with all eleven counts:

> Traditional Commentaries Reviewed: 167 (Chomat Anakh (Chida) (5); Ibn Ezra (24); Malbim (16);
> Malbim Beur Hamilot (9); Meiri (22); Metzudat Zion (Altschuler) (12); Minchat Shai (Norzi) (14);
> Radak (24); Rashi (13); Romemot El (Alshich) (24); Torah Temimah (Epstein) (4))

**A BUG THE ADDITION WOULD HAVE CREATED, caught before it shipped.** The runners counted commentators
with a hand-maintained list of unanchored patterns, and `r'### .*Malbim'` also matches
`### 71:5 — Malbim Beur Hamilot` — so every Malbim entry would have been counted twice and the
bibliography in every finished DOCX silently inflated. The patterns are now **derived from
`COMMENTATORS` itself and anchored to the end of the dossier's header line**, in all five runners,
which also removes the stale `Sforno` entry that had been in the list for years and is never fetched.
Verified against the real Ps 71 dossier: identical counts to the old code (103 entries), plus a
synthetic check proving the old pattern reports 3 where the new one correctly reports 2 + 1.

**Cost note, stated plainly:** §5 removed one source to reduce dilution and this adds five, so the
dossier grows — roughly +64 entries and ~32K Hebrew chars per psalm, most of it Romemot El. The
research bundle truncates any single entry at 400 chars, which caps the worst of it. Whether the
wider field improves the guide or just gives RULE 8b more to reject is an open question, and the
Alshich is the one to watch.

Also updated: `micro_analyst.py` (both commentary-mode templates now say all 11 and name them),
`research_assembler.py` (the dossier's own bibliography line now carries a one-clause role for each
of the eleven — the writer cannot rank what it cannot identify), `synthesis_writer.py`,
`beta_reader.py` §5b, `score_prompt_ab.py` (with "Malbim Beur Hamilot" deliberately excluded from the
count list, since it contains "Malbim" and would double-count), and the five active docs.

### 8. PRODUCTION HAD NEVER BEEN CUT OVER TO OPUS 5 — and two prices were wrong

The author ran Psalm 72, read the methods block, and asked: *"did it use Opus 5?"* It did not.
`--master-editor-model` defaulted to `claude-opus-4-8` in both runners, and had since the flag was
added.

**This is the Session-372 failure in a new place.** Every writer-prompt change from Session 370
onward — RULE 8b, RULE 3b-2, arm B's exemplars, arm E's translation slot, and this session's RULE 5 —
was designed and A/B'd on Opus 5, because `ab_writer_prompts.py` has `DEFAULT_MODEL = "claude-opus-5"`.
Production stayed on 4.8 the whole time. Session 368 recorded *"Opus 5 adoption still open
(recommendation stands: adopt)"* and nobody actioned it. So Ps 72 is arm E's prompt executed by the
model it was not written for, and every arm-E metric the author has seen came from a model production
wasn't running.

**Fixed** — writer default is now `claude-opus-5` in `run_enhanced_pipeline.py` and
`run_si_pipeline.py` (function default, argparse default, and help text), with a comment at the
argparse site recording why, so it is not "restored" later.

**THE WRITER ONLY — and that needed a code change, not just a different default.** The author's
correction: *"we only designed the changes for opus 5 for the writer agent. the synthesis agent
should still be 4.8 (for cost savings)."* But the runners read

```python
sd_model = master_editor_model if "claude" in master_editor_model.lower() else "claude-opus-4-8"
```

— synthesis discovery **followed the writer model**. Flipping the writer alone would have silently
dragged the discovery sidecar onto Opus 5 too, which is exactly the coupling the author ruled out.
Now pinned to `synthesis_discovery.DEFAULT_MODEL` with a new `--synthesis-discovery-model` escape
hatch, and a comment explaining the coupling that used to exist. Macro analysis was already
independent and stays on 4.8.

Net: **Opus 5 for the writer; Opus 4.8 for macro and synthesis discovery; everything else unchanged.**

### 9. Pricing audit — two of twelve rows were wrong

The author also asked to *"make sure the prices we use are current."* Checked every row in
`cost_tracker.PRICING` against the vendors' live pricing pages on 2026-08-03. Ten were right; two
were not, and **both had been wrong in production for a while**:

| model | table said | actual | effect |
|---|---|---|---|
| **Haiku 4.5** (`claude-haiku-4-5-20251001`) | $0.80 / $4.00 | **$1.00 / $5.00** | under-reported every citation-verifier run by 20% |
| **GPT-5.6 Terra** | $2.50 / $15.00 | **$2.00 / $12.00** | over-reported every Terra call by ~25% |

Terra is the heavier of the two — figurative curator, literary echoes passes 3–4, insight and
question curation. On the Ps 72 run it reported **$1.3273** where the true cost was **~$1.06**. The
stale comment beside it is instructive: *"Priced IDENTICALLY to gpt-5.4 ($2.50/$15), so the
Session-367 swap is cost-neutral by construction."* That was true at Terra's GA and quietly stopped
being true; the comment kept asserting it. Both rows now carry the correction, the date checked, and
the measured effect.

Verified correct and left alone: Opus 5 / 4.8 / 4.7 / 4.6 at $5/$25, Sonnet 4.6 / 4.5 at $3/$15,
GPT-5 and GPT-5.1 at $1.25/$10, GPT-5.4 at $2.50/$15, Gemini 3.1 Pro at $2/$12. Also added a
`claude-haiku-4-5` alias row so a call made under either ID is priced, and a caveat on the Gemini row:
**Google tiers that model by prompt length** ($2/$12 at ≤200k input, $4/$18 above), and we encode only
the cheap tier — correct for literary echoes at ~16k input tokens, but a Gemini call that ever crossed
200k would be under-reported 2× on input.

Cache multipliers were already right (read = 10% of input, write = 1.25× input for the 5-minute TTL).

**Every cost number in the Session 367–373 record was computed with the two wrong rows.** Historical
totals in this log are as-reported; they are not restated.


### 10. The Ps 72 rerun: Opus 5 wrote **2x** the words — and that exposes what arm E's subtraction really did

Writer stage only, identical dossier (same macro, micro, research bundle, synthesis discovery), same
arm-E prompt. `ab_writer_models.py 72 --models claude-opus-5`, then `ab_finish_arms.py --ab-dir
_writer_ab`. Production files untouched; the 4.8 guide is preserved for comparison.

| raw writer output (pre-copy-edit both sides) | Opus 4.8 | Opus 5 | ratio |
|---|---|---|---|
| intro words | 1,489 | 2,207 | 1.48x |
| verse words | 4,159 | 8,963 | **2.16x** |
| total | 5,648 | 11,170 | 1.98x |
| **words per verse** | **208** | **448** | |
| writer cost | (in the $6.11 run) | $1.9700 | |
| writer seconds | — | 707 | |

**This is bigger than the model gap Session 368 measured** (1.60x words on Ps 71, with the OLD
prompt), and the reason is arm E. Arm D/E deleted `300-500 words per verse` — Session 372 proved that
target was the length driver, binding across all seven Session-371 arms with the median verse section
never once below 330 words. Remove it and the two models diverge: **Opus 5 self-regulates to 448
words/verse (Ps 71 arm E was ~359); Opus 4.8 collapses to 208.**

So the guide the author read was not merely "the right prompt on the wrong model" — it was **roughly
half the length it should have been**, because a prompt calibrated on a model that needs no floor was
executed by a model that did. Arm E's subtraction is Opus-5-specific in a way nobody had measured,
and the 4.8 Ps 72 guide should not be read as evidence about arm E at all.

**Commentator use also splits the way Session 370 predicted.** Verse-commentary mentions: 4.8 = 18,
Opus 5 = 47. Almost all of the increase is the established sources (Rashi 8->20, Malbim 3->11, Radak
3->10), not the five new ones — the additions drew ~6 mentions between them, and **Romemot El drew
none by name** despite being supplied on 20 of 20 verses. That is the Alshich-crowding worry not
materialising on its first outing, and it is one psalm.

47 mentions on a 20-verse psalm is above the Ps 71 arm-E figure (32 on 24 verses), so RULE 8b's budget
is under more pressure on Opus 5 here than it was on Ps 71. Worth watching, not yet worth acting on.

**Deliverable:** `Documents/Psalm study guide/Psalm 72 (Opus 5).docx` — alongside the existing 4.8
guide, both from the same dossier. Verified: methodology block reads `Commentary (Master Writer):
claude-opus-5`; bibliography lists all eleven commentators with attributions (`Chomat Anakh (Chida)
(4) ... Romemot El (Alshich) (20)`, 146 entries); `w:bCs` present on 299 runs with `w:iCs` 0, and 5
bolded Hebrew letters that will actually render.

Finishing cost (copy edit + verification + DOCX): $0.7280. Writer: $1.9700.


### 11. What the cutover costs

Sticker price is identical — Opus 4.8 and Opus 5 are both $5 / input MTok and $25 / output MTok
(verified against the live models overview, 2026-08-03). The entire difference is **output volume**:
Anthropic folds thinking into billed output, and Opus 5 emits more of it.

Measured on the writer stage only, Psalm 72, identical dossier:

| | input tok | output tok | writer cost |
|---|---|---|---|
| Opus 4.8 | 200,441 | 22,544 | **$1.57** |
| Opus 5 | 201,221 | 38,556 | **$1.97** |
| delta | — | **1.71x** | **+$0.40** |

A full pipeline run therefore moves from **~$5.85 to ~$6.25** at corrected pricing — about **7%**.
(The 4.8 output figure is the pipeline's own token estimate; the Opus 5 figure is the API's actual,
and reconciles exactly to the $1.9700 the harness reported.)

Note this delta is **not a fixed model tax**: Session 368 measured +$0.59 on Ps 71 with 1.99x output
under the OLD prompt. Arm E's removal of the word floor changed how much each model writes, so the
gap moves with the prompt. Recorded in a comment on the `claude-opus-5` row in `cost_tracker.py`.

### Deliverable

`Documents/Psalm study guide/Psalm 71 (Arm E - translation slot) v2.docx` — same commentary, rebuilt at
$0 with all three formatting fixes. Written under a new name because Word held the original open. The
one quotation mark the copy editor had already eaten was restored by hand in `psalm_071_edited_verses.md`
and `psalm_071_copy_edited.md` (a mechanical undo of a tool deletion, verified against the
pre-copy-edit text; it was the only damaged site in the arm).

Verified in the rebuilt file: 9 bolded Hebrew letters carry `w:bCs`; `ג"כ` intact and `"hoping in You`
opens with its quote; `כולם הם מה'` keeps its geresh and `"so Your righteousness` opens clean.

### Watch

- **Whether bolded Hebrew letters actually READ well is still open.** RULE 3b-2 ranks the technique
  first, but it has had almost no human review — 9 instances in one guide. Worth a look on the next
  psalm before leaning on it harder.
- RULE 5 and the Metzudat David prompt edits are unvalidated deltas from the arm-E template.
- Arm E's margin still rests on Psalm 71 alone — ten arms have now run on that one psalm. One
  fresh-psalm confirmation is still owed.
- Existing guides keep their damaged quotation marks; the fix is forward-only. Re-rendering a DOCX
  costs $0 but cannot restore what the copy editor deleted from the markdown.
- **Ps 72 was written by Opus 4.8, not Opus 5** — it is arm E's prompt on the wrong model. A
  writer-only Opus 5 rerun on the same dossier is the 4.8-vs-5 comparison; read them side by side
  before drawing any conclusion about arm E on a fresh psalm.
- Macro analysis is still Opus 4.8 and has never been A/B'd against Opus 5. Deliberate (cost), not
  an oversight — but it means "we are on Opus 5" is true of the writer only.
- **The Alshich is the one to watch.** Romemot El is on ~100% of verses at ~763 chars and is the
  only new source that can crowd the dossier; RULE 8b holds it harder than the others, but that is a
  prompt instruction, not a measurement. Check its citation share on the next psalm.
- Five of eleven sources are now unfamiliar AND carry no English on Sefaria — the writer is
  translating them itself. Worth one look at how it renders Minchat Shai's Masoretic notes, which are
  terse, technical, and unlike anything else in the bundle.

---

## Session 372 (2026-08-02): The translation slot fixes over-citation; the beta reader is turned OFF after variance calibration invalidates most of its evidence (~$6.0)

### Trigger

*"in this session I'd like to address the worsening of our 'coverage' and 'over-citation' problems
from B4, and the affect issue. given how hard these issues have been to move the needle on we may
need to review our prompt(s) from scratch and think creatively. are we tripping ourselves up? are
we optimally prompting for a SOTA model?"*

Then, mid-session, the author's own design: *"what if we ask the verse by verse commentator to
include a translation of the verse in question right at the top (perhaps offset in some way) so that
we KNOW all the words will be covered and then what gets into the commentary is selected based on
quality of insights and how interesting it is?"*

Full analysis: **`docs/plans/SESSION_372_TRANSLATION_SLOT_AND_JUDGE_VARIANCE.md`**.

### Three things we were doing to ourselves

**1. Production was running the losing half of Session 371.** Arm B's six `WORKED EXAMPLES` blocks —
the arm that WON — lived only in `scripts/writer_prompt_variants.py` and were never merged into
`src/agents/master_editor.py`. B4's two edits, which failed both halves they targeted, *were*
shipped. Production was therefore in a configuration no arm had ever run. Fixed and verified
byte-identical to the saved `B3_final` template. `variant_b` now raises rather than double-inserting.

**2. `300-500 words per verse` was the length driver, and had never been an A/B variable.**
`git log -S` dates the line to Session ~130 — written for models that UNDER-produced. It is binding:
across all seven Session-371 arms the median verse section is 330-437 words and never once falls
below 330. Deleting it gave **−918 words**; arm C's *instruction* to be concise gave **+373**. Arm C
backfired because it contradicted a word target sitting 15K chars further down the same prompt.

**3. The last thing the model read was a list of 24 things to add.** Anthropic's current Opus 5
guidance recommends deleting verification scaffolding outright ("a delete, not a rewrite") and notes
that self-check phrasing inverts standard practice on this model — while our prompt's final ~6K chars
were the FINAL VALIDATION CHECKLIST.

### Arms D and E

Both delete the 24-item checklist, both VALIDATION CHECK blocks, and the word target; both loosen the
affective-landing cap from "exactly one" to "one built passage, plain human sentences unrationed."
**E adds the author's translation slot** and, because the slot discharges coverage structurally,
deletes the PHRASE COVERAGE paragraph, the WORD-AND-PHRASE FLOOR, and arm B's "whole verse swept"
example. Identical otherwise — a clean single-variable comparison.

| | D (no slot) | **E (slot)** | best prior |
|---|---|---|---|
| commentator mentions | 50 | **32** | 35 |
| Tier-1 / verse | 1.96 | **1.21** | 1.00 |
| commentators / 1k | 5.8 | **3.7** | 3.3 |
| grammar terms named | 16 | **9** | 7 |
| redundancy markers | 4 | **0** | 0 |
| verse words | 8,589 | 8,628 (0.91×) | 8,413 |
| quoted echo lines | 23 | **49** | 36 |
| translation guarantee | — | **24/24** | — |

**32 commentator mentions is the lowest ever recorded**, at near-shortest length, with every verse
carrying a full translation. Freed room went to literary echoes, not paraphrase. This confirms
Session 370's coverage→citation mechanism and explains B4's failure: the channel is structural, so
B4's *words* ("a commentator is never the instrument of coverage") could never close it.

Arm D on its own is a warning: shortest-ever prompt, worst-ever citations. Deleting the scaffolding
without replacing what it structurally guaranteed makes things worse.

**No pipeline changes required.** `document_generator.py` already routes `>` into indented italic
quote blocks and renders only `verse["commentary"]` (its per-verse `english` field is dead code).
Grouped verses keep the guarantee: E grouped once (`Verses 10-11`) and interleaved correctly —
Hebrew 10 → English 10 → Hebrew 11 → English 11 → shared commentary.

**A pre-flight check paid for itself.** `ab_writer_prompts.py --dry-run` caught an arm-E span
deletion whose end anchor pointed at the *next* exemplar block, which would have silently removed
the whole of RULE 8b — admission test, ranking instrument, Tier-1 budget, protected-rabbinic clause —
from a $2 run.

### The measurement was not measuring

New `scripts/beta_reader_variance.py` re-reads ONE FIXED TEXT N times. Nobody had ever done this.
Four reads per arm, Psalm 71:

| metric | base | E_translation | A_no_scaffolding |
|---|---|---|---|
| Wit | 4, 6, 3, 4 | 5, 3, 4, 4 | 7, 7, 6 |
| Emotional impact | 8, 6, 6, 7 | 6, 6, 7, 7 | 7, 7, 7 |
| INERT CITATIONS | 8, 9, 6, 6 | 7, 6, 4, 7 | 6, 6, 8, 7 |
| UNEXPLAINED GRAMMAR | 6, 6, 1, 5 | 7, 9, 4, 7 | 14, 9, 11, 15 |
| POET'S FEELING | 1, 0, 1, 1 | 1, 0, 1, 2 | 0, 0, 1, 1 |

- Every between-arm gap of 1-3 on these rows in the Session 370-372 record is inside the noise.
- **Session 371's arm-A finding is INVERTED**: recorded "UNEXPLAINED GRAMMAR 11 → 9, no capability
  regression" — actually base **4.5**, arm A **12.25**. Deleting the checklist really does hurt
  grammar explanation; both single samples happened to be off in opposite directions.
- `POET'S FEELING`, added this session before any intervention, shows no discrimination (0-2).
- **Wit is the one affect signal that survives**: A 6.7 vs ~4.1 for base and E.

**Author's call: turn the beta reader off** rather than pay 3× to median a judge he doesn't trust.
`skip_beta_reader` now defaults True in `run_enhanced_pipeline.py` and `run_si_pipeline.py`;
`--beta-reader` opts back in; `--skip-beta-reader` retained as a no-op so existing invocations work.
`score_prompt_ab.py` marks beta-sourced rows `†` with their measured noise band.

### Affect: the reported regression did not exist

D and E scored `Emotional impact` 6 against a universal 7, and `Wit` 3 — the finding that prompted
the author to ask whether the scores could be trusted. They can't: base re-reads gave Emotional
impact 6 twice and Wit 3-6 on its own text. Reading all three guides end to end confirms it — E has
seven dry-deadpan moments to base's five, and repairs two of base's own jokes. Base *announces* one
("there is something faintly comic in the literalism"), which RULE 13 explicitly forbids; E's
replacement is "Smart's cat needs only a spine." The prompt was working and the score couldn't see it.

### Deliverable and state

`Documents/Psalm study guide/Psalm 71 (Arm E - translation slot).docx`. **Arm E's prompt changes are
NOT in production** — production sits at the restored B3 configuration pending the author's read.

### Open

- Ship E once the DOCX is read; then validate on a **fresh psalm** — nine arms have now run on Ps 71
  alone and E's margin may be partly fitted to a doublet-heavy, commentator-dense text.
- Wonder / the poet's own feeling unaddressed. No exemplars were mined because the register genuinely
  isn't present in the Pss 65-70 corpus, and fabricating them would break the method that made arm B
  work. Best available brief, from the new §5d readout: *"a courtroom argument is the form a person
  uses to manage an overwhelming emotion, not the emotion itself."*
- Arm A's newly-visible grammar regression is unexplained. E deletes the same checklist but keeps
  arm B's RULE 3b-2 worked examples and lands near base — the exemplars appear to do the job the
  checklist item was doing. The deterministic `grammar terms named` count agrees (base 8, A 12, E 9).

---

## Session 371 (2026-08-02): Opus-5 writer-prompt A/B/C on Ps 71 — six arms, $20.5. Positive exemplars WIN, conciseness instruction BACKFIRES, scaffolding-delete is a trade. Word-and-phrase floor shipped; affect audit

### Trigger

The author called in the Session-370 agenda: *"please run ps 71 through an opus 5 A/B/C test. mine
the outputs of recent (outputs from the past month or so) for good examples. please run the good
examples by me first."* Deliverable format specified: *"please output each of A/B/C in a full docx,
which is how I like to consume the outputs."*

Full analysis lives in **`docs/plans/SESSION_371_AB_RESULTS.md`**; the exemplar pool and the mining
method in **`docs/plans/WRITER_PROMPT_POSITIVE_EXEMPLARS.md`**. This entry records what happened and
what it cost.

### Design — and why a fourth arm was added

The agenda specified three arms. A **baseline** was added because A/B/C are deltas from a prompt
carrying the third RULE 8b revision, which had **never been executed**; without it every delta would
have been measured against run 2 on disk — a *different* prompt (the permissive RULE 8b that
backfired in Session 370). The author approved the extra ~$2.6.

That baseline also **settled Session 370's carried item (c)**: RULE 8b rev3 is directionally right
but weak — 9,507 verse words against run 2's 9,846, recovering ~3.4% of the 19% the permissive
amendment had given away. It did not undo the rebound.

### Exemplar mining (item a)

Source pool: seven beta-read files (Pss 65–71), using their §3 "Moments that landed" AHA / FELT / WIT
tags as an **independently-judged** candidate set rather than my own taste, per the agenda's sourcing
note. Every candidate was verified present in the **copy-edited** text, not just writer output.

Two method points worth reusing:

- **RULE 7b exemplars must carry their setup.** A true epigram and a false one are indistinguishable
  in isolation; the difference is entirely whether the preceding sentences paid for it. Quoting
  *"Character here is appetite plus voice"* alone would teach the opposite of the rule — so each was
  quoted with the demonstration that earns it.
- **Never mine exemplars from the psalm you are testing on.** I initially reported "four of ~20" from
  Ps 71; a recount gave **nine of twenty** (2 in RULE 8, 3 in RULE 8b, 3 in RULE 3b-2, 1 landing).
  Arm B reproduced two of them verbatim. All nine were replaced from Pss 65/67/69 before the
  deliverable run. Cross-psalm exemplars showed **zero** verbatim reuse in any arm — the RULE 13
  anti-pastiche guard held.

### Results — six arms, all Opus 5, one dossier, writer stage only

| metric | base | A | B | C | B2 | B3 |
|---|---|---|---|---|---|---|
| prompt Δchars | 0 | −7,101 | +7,325 | +728 | +7,606 | +10,890 |
| verse words | 9,507 | 10,759 | **8,507** | 9,880 | 9,853 | 9,101 |
| word coverage | 77.6% | 79.2% | 69.9% | 82.0% | 78.1% | **85.2%** |
| INERT CITATIONS | 7 | **6** | 7 | 7 | 7 | 8 |
| UNEXPLAINED GRAMMAR | 11 | 9 | 6 | 9 | **5** | 11 |
| Tier-1 quotes / verse | 1.00 | 1.21 | 1.00 | 1.17 | 1.42 | 1.33 |
| LANDING | found | found | found | found | found | found |
| cost | $2.18 | $2.17 | $2.08 | $2.28 | $2.48 | $2.17 |

**Arm C — the conciseness instruction — BACKFIRED.** +373 verse words, +8% output tokens, slowest
run, and the MOST commentator mentions (40) and quoted lines (35) of the first four arms. The
documented ~20% reduction did not replicate. Root cause is mine: the instruction carried a protective
clause, *"cut words, never material,"* structurally identical to Session 370's *"spend what you
save."* **This makes five instances of the same failure** (S368 copy editor, S370 RULE 8b, S371 C /
B2 / B3): on this prompt, added text intended to produce restraint reliably produces its opposite.
The narrow conclusion is *reject this C*, not "conciseness instructions cannot work" — a version
without the protective clause, or one that demonstrates rather than exhorts, is still untested.

**Arm A — deleting the verification scaffolding — is a TRADE.** The documented Opus-5-specific claim
("no capability regression") held: INERT 7→6, UNEXPLAINED GRAMMAR 11→9, LANDING found, and the beta
reader scored **wit 3→6 despite the WIT checklist item being one of the 24 deleted**. The cost was
+13% length and a Tier-1 budget breach to 1.21/verse (the item enforcing that budget was also
deleted). Scoping was deliberate: RULE 11, PHRASE COVERAGE and RULE 8b's flat-gloss test were KEPT,
because they are rules phrased as questions rather than re-read passes.

**Arm B — positive exemplars — WON, by making the prompt LONGER.** Only arm to shorten the guide
(−10.5%), only one to move UNEXPLAINED GRAMMAR (11→6), Tier-1 exactly on budget, cheapest, fastest.
Six `WORKED EXAMPLES` blocks attached in-place to the rules that taught by prohibition alone (RULE 7,
7b, 8, 8b, 3b-2, affective landing), add-only so as not to conflate with arm A.

**The mechanism worth remembering: prohibitions are discharged by ADDING.** "No orphaned facts" is
most safely satisfied by attaching a payoff to everything; "define every technical term" by adding a
gloss. Under prohibition-only instruction the risk-minimising move is always more words. A worked
instance of "one honest clause" is what licenses *stopping*.

### The coverage regression, and two biases in my own metric

`scripts/check_phrase_coverage.py` was written to audit the author's standing requirement that every
word be treated at least briefly — the gate any length-reducing change must pass. It caught arm B at
**69.9%, the worst of eight arms measured**, against baseline's 77.6%. Cause: every RULE 8 exemplar
demonstrated *brevity* and none demonstrated the *floor*.

Two biases were found by inspection and fixed mid-audit, both of which had penalised B specifically:

1. **Markdown bold split words.** `**בְּ**צִדְקָתְךָ` broke the token, so RULE 3b-2's primary
   technique — bolding a prefix — scored as a coverage miss, hardest on whichever arm bolds most.
2. **Prefixed forms were required.** A guide discussing בְכִנּוֹר at length under the bare noun
   כִּנּוֹר scored a miss. Inseparable prefixes are now stripped from the target.

B moved 61.7 → 63.9 → 69.9% across the two corrections. The residual limitation is that the metric
measures **Hebrew re-quotation, not conceptual treatment**, so absolute values understate every arm
equally — the *ranking* is the finding.

### WORD-AND-PHRASE FLOOR (shipped to production)

Author request: *"let's do something to ensure that all words in a verse are explained and/or
translated, even if briefly."* Added to `master_editor.py` as both a rule and a checklist item.

The phrase is the unit of *analysis*; **the word is the unit of obligation**. Every word either
translated or accounted for inside a translated phrase. It names the three places words go dark,
ranked by frequency: the verse's **last clause**; a **word repeated** from an earlier verse (a gloss
at v.5 does not cover v.17 — the reader is reading v.17; a four-word back-reference discharges it);
and words **swallowed by a long quotation or literary echo**. Guarded against re-inflation ("the fix
costs a clause, never a paragraph"; a dull word "gets its English and nothing else") and against
being traded away ("if you are over length, cut analysis, not glosses").

The piece that made it work was a **worked example of a whole verse swept** — Ps 71:21, four words,
four handled: one paragraph, one sentence plus a quotation, one translation plus a cross-reference.
Unequal time, but no silence. Coverage went **69.9 → 78.1 → 85.2%**, the best recorded, while coming
in *shorter* than baseline (0.96×).

### Coverage and citation-restraint pull against each other

B3 hit the coverage target but drove citations to their worst ever: INERT 8, 44 commentator mentions,
4.8 per 1k words. The channel had already been documented in `WRITER_PROMPT_RULE_8B_FINDINGS.md` §3 —
*"PHRASE COVERAGE creates demand, and the cheapest way to make a dull phrase visible is to quote the
commentator who paraphrases it."* The beta reader's own top finding fits: Radak on v.2, where *"the
introduction stole this commentator's best moment; by the time we reach v.2 he's repeating what the
reader already knows."*

**Fix shipped as B4** (both halves in production, **scorecard not yet read**):
- Floor: *"COVER IN YOUR OWN WORDS — a commentator is never the instrument of coverage… Coverage is a
  translation duty, not a research duty."*
- RULE 8b: *"COVERAGE IS NEVER AN ADMISSION TICKET… If the only reason a gloss is in front of you is
  that its word needed covering, it fails this test by construction."*

Also added to the B block, from the beta reader's own findings, the sharpest single citation rule we
have: on v.2 the guide quoted Metzudat David **having already written in its own prose that there is
nothing more to be had from it.** Hence — *if you find yourself writing that a gloss adds little, you
have already completed the admission test. Delete the quotation. Do not print the verdict and the
evidence together.*

### Why Opus 5 never writes the anthology essay

The author's favourite Ps 71 insight — that the psalm is an old poet's anthology, and that v.14's vow
*"I will add upon all Your praise"* is **enacted by that method of composition** — appears in the 4.8
essay and not in Opus 5's.

It did not originate with 4.8. It is in the dossier three times: the macro's genre line
(*"anthological composition"*), its poetic-device entry (*"anthological allusion… late-composition
mosaic"*), and synthesis-discovery **Observation 4**, which states the v.14 connection outright.

Two prompt guards suppressed it, and both were fixed:
- The observations splice read *"do NOT structure your commentary around them"* → now *"promote the
  best one if it earns it,"* with the anti-checklist guard kept. An intermediate version capped this
  at "at most ONE observation" — a suppressor reintroduced while removing one; the author challenged
  it, and it was replaced with a spine/evidence distinction (only one idea can be the *spine*, which
  STAGE 1 already governs; there is no quota on how much of the material the essay may use). That run
  was killed ~3 minutes in and re-run.
- `Confidence: CONJECTURE` triggered blanket hedging → now marks **the inference, not the facts under
  it**, with *"a conjectural reading is NOT disqualified from carrying an essay."*

**It still did not work.** Opus 5 left the idea in a hedged verse note, and its essay actively frames
the borrowing as a deficit — *"more than a collection of borrowed pieties"* — where 4.8 treated it as
the design. **Five Opus 5 runs, zero compositional theses.** This is a model preference, not a
suppressed instruction. The honest fix is a split-model run (4.8 essay + Opus 5 verses), untested,
and it matches Sessions 367/368's independent conclusion.

### Bolding bug — fixed forward (author-reported)

The author spotted Ps 71 v.13 bolding the *stressed* syllable (`yē-**VŌ**-shū`) while arguing about
the **-ū** rhyme. Not the model and not the prompt. `psalm_071_micro_v2.json` is dated 2026-07-26,
predating **both** Session 369's stress rewrite and Session 370's CAPS-only change, and holds **350
`**` markers** that flow straight into the writer prompt — directly contradicting RULE 2's *"bold
inside a transcription is YOURS."*

`phonetic_analyst.py` was already CAPS-only, so fresh runs were clean; the leak is stale artifacts,
and ~150 psalms have them. The fix therefore went **at the point of use**: `_format_phonetic_section`
strips legacy stress-bold and logs how many verses it touched, making artifact age irrelevant. Author
declined to regenerate old outputs.

### Affect audit (author-prompted, at session close)

*"Do we say enough in the prompt about finding the pathos, wonder, humor, etc in the poem?"*

| | Wit | Emotional impact |
|---|---|---|
| Opus 5 arms base / B / B2 / B3 / C | 3 / 5 / 3 / 3 / 3 | 7 / 8 / 7 / 7 / 7 |
| Opus 5 arm A | **6** | 7 |
| 4.8-era production Pss 65–68, 70 | 7, 7, 7, 7, 7 | 7, 7, 6, 6, 7 |

- **Pathos capped, not broken.** `LANDING: found` in all six arms; `Emotional impact` is 7/10 in
  every one. A number that never moves is measuring the ceiling the "exactly one landing" rule sets.
  The author is explicitly sceptical of that cap.
- **Wit broken, and Opus-5-specific.** Same RULE 13: 4.8 scores 7, Opus 5 scores 3. Not absence but
  register — the beta reader calls it *"eloquent and warm rather than deadpan."* Arm A scored 6 with
  the WIT checklist item deleted: a second signal that asking "is there wit?" produces eloquence.
- **Wonder unnamed.** The author's correction defines this precisely: **the POET's** sense of wonder
  or other powerful emotion, NOT the reader's AHA — which he separately calls *"the #1 most essential
  thing I'm looking for."* No rule, exemplar, or checklist item exists for the former.

### Tooling

- **`scripts/ab_writer_prompts.py`** — sibling of `ab_writer_models.py`: model fixed, prompt varies.
  Monkeypatches the module constant for the call and restores it in `finally`. Builds and validates
  **every arm before any spend**, so a stale anchor fails for free; `ab_summary.json` merges across
  invocations.
- **`scripts/writer_prompt_variants.py`** — arms as pure `str -> str` transforms, each asserting its
  anchors are present and unique. A silent no-op would cost a real $2.1 call and masquerade as a null
  result.
- **`scripts/score_prompt_ab.py`** — scores the RAW writer output (`_full.md`), never
  `_edited_verses.md`, which after finishing holds copy-edited text. All metrics structural, never
  wording matches (the §7 canary lesson).
- **`scripts/check_phrase_coverage.py`** — the coverage audit described above.
- **`ab_finish_arms.py`** gained `--ab-dir` and `--writer-model`. Without the latter every
  prompt-arm DOCX would credit the commentary to an arm id — the Session-368 methodology bug in a new
  form. Verified on all six DOCX.

### Deliverables

Six DOCX in `Documents/Psalm study guide/`: `Psalm 71 (Baseline).docx`, `(Arm A - no verification
scaffolding)`, `(Arm B - positive exemplars)`, `(Arm C - conciseness instruction)`, `(Arm B2 -
exemplars + word floor + essay promotion)`, and **`Psalm 71 (final).docx`** (B3). All verified:
methodology block credits `claude-opus-5`, zero empty bold runs.

**Cost: ~$20.5** — 7 writer runs (one killed early) ≈ $13.2, 6 beta reads ≈ $0.5, 6 finishing passes
≈ $5.2, one abandoned run.

### Open

- **B4's scorecard is unread.** Success = coverage holds near 85% AND INERT drops below 7.
- The affect work (pathos cap / wit register / poet's wonder) is next session's headline item.
- An Opus 5 vs 4.8 A/B with all the B changes, and whether the answer is a split-model run.

See `docs/plans/NEXT_SESSION_PROMPT_session_372.md`.

---

## Session 370 (2026-08-02): Opus 5's weak content traced to commentator quoting — RULE 8b + RULE 3b-2, 3 DOCX formatting bugs, stress bolding freed (~$4.6)

### Trigger

The author read the Ps 70 and Ps 71 Opus-5 guides and reported a consistent pattern: *"perhaps 5
points that are made, 3 of which are good, one of which is fine, and then one of which leaves me
going 'why did you include this — it's obvious, boring, pointless.' Often but not always these
humdrum points involve mechanically quoting a commentary that really adds nothing to a simple
translation."* With an explicit constraint: **"I DO want the verse by verse commentary to treat each
word/phrase at least briefly"** — no fix may buy concision by dropping coverage.

### Diagnosis — the excess is not uniform, it is commentator quotation

Verse commentary only, Opus 5 vs Opus 4.8, same dossier, writer stage only:

| metric | Ps 71 | Ps 70 |
|---|---|---|
| words | 1.67× | 1.78× |
| **commentator citations** | **2.21×** | **2.62×** |
| LXX / Greek | 0.93× | 0.00× |
| Talmud / midrash | 1.17× | — |
| biblical cross-refs | 2.14× | 1.50× |

Commentator citation is the only category outgrowing overall expansion in **both** psalms, and a
density rise (7.5 vs 5.7 per 1k words). Opus 5 used 47% of the dossier's 158 commentator entries,
4.8 used 22%. Paragraph stacking: Opus 5 had 16 paragraphs with 2+ distinct commentators, 4.8 had 7.

Hand audit of all 60 citation-sentences in the Ps 71 Opus-5 arm: ~12–13 duds (≈1 in 5, matching the
author's impression), in three shapes — **paraphrase-grade** (Rashi at v.14 restating the verse
verbatim; also vv. 5, 6, 19, 22, 23), **consensus stacking** (three commentators for one point at
v.15; the guide literally writes "Radak the same" and "Meiri says the same"), and **trailing
ballast** (the quote arrives after the paragraph has landed).

**Opus 5 is not choosing worse — it is choosing more.** At v.14 it keeps Malbim's excellent
hope-in-tranquility reading *and* adds Rashi's paraphrase. The good content is intact; the filler is
additive.

### Mechanism

1. **Unranked dump.** `commentary_mode="all"` (`micro_analyst.py:414`) requests all 7 commentators on
   all verses — ~130 entries for Ps 71, 5.4/verse — rendered uniformly by `research_assembler.py:561`
   with no quality signal. Much is running paraphrase *by design*; that is what a peshat commentary is.
2. **The prompt said take it and never said leave it.** `master_editor.py:343` "Quote liberally… from
   all sources (biblical parallels, liturgy, **traditional commentaries**)"; line 413 "Engage Rashi,
   Ibn Ezra, Radak… review and **incorporate** these materials"; line 382 even names "a different
   commentator" as the go-to way to vary a verse. No selection criterion anywhere in 49.6K chars.
3. **Every anti-padding rule is scoped to the writer's own prose.** RULE 7b hunts *sentences*;
   RULE 8 governs "observations" (a quotation doesn't read as one); RULE 11's translation test is
   trivially passed ("they wouldn't know Radak said it"); the checklist version is a **per-verse
   floor**, never a per-point filter. Meanwhile PHRASE COVERAGE creates demand — the cheapest way to
   make a dull phrase *visible* is the commentator who paraphrases it.

Nothing downstream can catch it: the copy editor's 19 changes on this text were jargon-glossing,
overclaim-scaling and one citation fix — zero commentary cuts, because it has no such mandate. The
beta reader half-saw it ("a move being performed rather than thinking happening in real time") but is
measurement-only.

### RULE 8b — The Commentator's Burden

Placed directly after RULE 8 (same logic applied to quoted material). Design went through three
iterations because the first two were wrong in instructive ways:

- **v1 (five gates).** A rubric — disagrees / supplies / risks / compresses / interestingly-wrong.
  The author then supplied two counter-examples (Ibn Ezra at v.1, Malbim at v.5) that were *true and
  attributable but inert*, and the rubric admitted them: gate 2 ("supplies what the verse withholds")
  absorbs almost anything, since a commentator always supplies *some* words.
- **v2 (single admission test).** *Does the reader read the verse differently than they did thirty
  seconds ago?* — **cut by default**, five categories demoted to illustrations. This separates the
  author's four examples cleanly (Meiri's syntactic re-attachment in, the other three out).
- Plus: **apply the test to the gloss, not your framing verb** (the over-billing verbs "turns it
  upside down", "reads it as the dawn of theological consciousness" were doing the work the content
  couldn't); **RULE 7b extended over the sentences around a quote** (both author examples close on a
  named 7b pattern — "not the psalmist's stamina but God's", "One verse, both directions");
  **never two commentators for one point**; **two tiers where failing the test is silence, not
  demotion** (the author's push-back: demoting every dud to a clause yields 60 boring clauses instead
  of 30 boring block quotes — worse); and a **~1 Tier-1 quote per verse budget**.

The budget is the un-arguable lever: it converts an absolute-quality judgment ("is this interesting
enough?") into a **ranking** judgment ("is this among the best 24?"), which is a far easier call and
is self-enforcing.

A **format** finding drove the tiering: any Hebrew gloss of length is promoted to its own RTL block
paragraph in the DOCX (`document_generator.py:588`), the guide's most expensive format. Both of the
author's examples were **Tier-2 material given Tier-1 treatment** — the packaging over-billed the
content, which is precisely the "why did you bother" feeling.

### RULE 3b-2 — Point, Don't Name

Author-reported: Ps 71 says *"What the poet does control is the conjunction"* (v.7) and *"The
conjunction is doing all the work"* (essay, load-bearing), with no way for the reader to see **which
letter** of וְאַתָּה is meant. Naming the category fails **twice** — the term is unknown *and* the
referent unlocatable.

Root cause of the existing rule's failure: the checklist required glossing "every grammar/rhetoric
term a non-specialist might not know" with examples *vocative, asyndeton, apposition, ellipsis,
litotes* — all exotic. The model calibrates its threshold off that list, so *conjunction, particle,
preposition, perfect* read as too basic to qualify. Audit of the Ps 71 arm found 27 grammar-term uses
including "חָסִיתִי is perfect" (reads as *praise* to a non-specialist) and four empty uses of
"grammatical".

Techniques ranked: **bold the exact letters** → name the letter in plain words → demonstrate by
contrast → define-by-showing (the model's own best habit: *"זְרוֹעַ is the standard metonym… the body
part standing in for what it does"*). Bare-predicate grammar banned. A second pass added **"bolding
does not license the term"** after run 1 showed the model bolding enthusiastically *and* keeping the
jargon ("the **בְּ** … is the 'by means of' preposition").

Bolding was render-tested before being recommended: `**וְ**אַתָּה` produces two adjacent RTL runs
(bold ו carrying its shva, unbolded remainder) in correct order.

### Beta reader — free measurement

New `5b` / `5c` sections, measurement-only, no extra API call: `INERT CITATIONS: N` (with the three
least worth their space, **judged on what the commentator says, not how the guide introduces it**)
and `UNEXPLAINED GRAMMAR: N`. Deliberately *not* put in the copy editor — Session 368 documents that
giving any copy editor deletion latitude cost us Lorca, Walcott, Lauryn Hill and one of the two
arguments justifying Opus 5.

### Two A/B runs (Ps 71, same dossier, writer stage only)

| | baseline | run 1 | run 2 |
|---|---|---|---|
| verse words | 9,994 | 8,251 (−17%) | 9,846 |
| commentator mentions | 75 | 34 | 42 |
| Tier-1 quotes / verse | 3.09 | 1.41 | 1.45 |
| redundancy markers | 8 | 2 | 2 |
| bolded Hebrew | 0 | 7 | 8 |
| `INERT CITATIONS` | — | 4 | **7** |
| `UNEXPLAINED GRAMMAR` | — | 10 | **6** |
| `LANDING` | near-miss | found | found |
| cost | — | $2.0774 | $2.1095 |

All four author-flagged duds gone in both runs. The −17% also delivers most of the standing "make
Opus 5 shorter" agenda item without touching the `###` headers or literary echoes.

**Run 2's RULE 8b amendment backfired.** Two clauses — *"Losing it to stay under budget is a worse
outcome than going over"* and *"Spend what you save"* — read as permission: length rebounded 19% and
inert citations rose 4→7. Same shape as Session 368's copy-editor prompt fix. The RULE 3b-2 amendment
in the same run **worked** (grammar 10→6). Third revision now in the prompt, **unvalidated**: keeps
ranking and protected rabbinic material, but *"The budget is a ceiling. Nothing in this rule licenses
exceeding it"* and *"do NOT refill the room — the verse gets SHORTER."*

**Methodology lesson.** My canary regexes, keyed to the baseline's wording, cried "LOST" **four
times** on content that had survived reworded — including v.4, where Malbim's citation was dropped
but the insight kept and improved (`מִ**כַּ**ף, with the מ of "from" prefixed to כַּף…` plus a new
Ps 18 parallel), which is the **ideal** outcome scoring as a loss. Match on the insight, not the
attribution; trust the beta reader's independent count.

### Three DOCX formatting bugs — two pre-existing, one shipped

1. **Quote spacing** (author-reported, with a screenshot). Three code paths set the 0.5″ indent, none
   touched spacing, so `Normal`'s 8pt `space_after` opened a gap between *every line* of a quoted
   poem. New `_apply_quote_format`: single line spacing, 0pt within a block, 8pt only after the last
   line. **The trap**: markdown separates poem lines with blank lines, which the old collectors read
   as separate one-line blocks — the naive fix would have changed nothing. `_collect_quote_block`
   absorbs a blank line when the next non-blank line continues the quote.
2. **`\$\$` where `\*\*.*?\*\*` belonged** in `_add_paragraph_with_soft_breaks`. `**bold**` fell
   through to the single-asterisk italic alternative, which matched the bare `**`, split at the right
   places, and set bold **nowhere**. Dead in all verse-commentary prose (English as well as Hebrew) —
   latent only because no content had ever bolded there. Fixing it exposed a second latent bug:
   `'**x**'.startswith('*')` is true, so bold spans came out bold *and* italic.
3. **Bare `**` delimiter split** in both `_add_nested_formatting*`. Each captured part is the asterisks
   themselves, and `'**'` satisfies `startswith('**') and endswith('**')` — so bold landed on
   `part[2:-2] == ''`. **This one shipped**: Psalm 41's DOCX has **12 empty bold runs and 0 bolded
   stress syllables**; `**BĒR**`, `**SHŪ**`, `**MIY**` all rendered flat. Every guide quoting a
   phonetic transcription lost its stress emphasis — directly undercutting Session 369's stress work.
   Re-rendering costs $0.

Final document verified: 10 bolded Hebrew runs, 0 empty bold runs, 27 quote paragraphs all
single-spaced (22 at 0pt within blocks, 5 at 8pt at block ends = 5 poem blocks). Suite green (33).

### Stress bolding removed (author request)

`phonetic_analyst.py` now emits **CAPS only** (`yā-SHŪ-vū`, `'e-lō-HIYM`, `lə-hith-hal-LĒKH`),
freeing bold for the writer's own sound arguments. Rationale: bold marking *stress* and bold marking
*the sound being argued about* would be indistinguishable on the page; caps still carry all of
Session 369's stress work. Prompt gained worked examples (`**SH**ā-mar`, `**S**ə-thā-riym`,
`**Ṣ**ad-diyq` — three letters, one sound), with instruction to bold only the letters carrying the
point. `tests/test_phonetic_analyst.py` updated — the `**` markers *were* the assertion mechanism, so
50 were removed; caps assert the same placement. 33 pass. **Takes effect on the next micro run**;
existing `micro_v2.json` still carry `**`.

### Opus 5 prompt-length research (author question)

Checked against current guidance via the `claude-api` skill rather than memory. **The
"over-prescriptive prompts reduce quality" warning is documented for Fable 5, not Opus 5** —
Session 367 recorded it correctly, and it is not a reason to shorten our prompt. For Opus 5 the
guidance runs the *other* way on instruction-following: it "responds well to explicit guidance on how
to communicate", and every documented fix for its known behaviors is an *added* prompt block.

Three findings that do land, all measured against our prompt:

- **(a) Delete the verification scaffolding.** The one Opus-5-specific *delete*: "verifies its own
  work without being asked… Removing them reduces over-verification **with no capability
  regression** — this is a delete, not a rewrite," explicitly **inverting** standard practice. We
  carry **16 FINAL VALIDATION CHECKLIST items, 3 VALIDATION CHECK blocks, 6 "before finalizing"
  instructions** — and this session *added* two checklist items.
- **(b) Examples are 2:1 negative** — 24 (WEAK/BLOATED/AVOID/NEVER/DON'T) vs 13
  (STRONG/CLEAN/FIXED/TARGET). Positive examples documented to outperform "don't" instructions.
- **(c) Conciseness is a prompting lever, not `effort`** (~20% measured, and the guidance is explicit
  that effort does *not* reliably shorten visible output). Cheaper than anything tried for the
  standing "make Opus 5 shorter" item.

### Files changed

- `src/agents/master_editor.py` — RULE 8b, RULE 3b-2, phonetic-bolding guidance; line 343 and the
  toolkit's item 4 rescoped; 2 checklist items added. 49,589 → 63,367 chars (~15.8K tokens).
  Inheritance into `master_editor_si.py` verified; all 9 format placeholders intact.
- `src/agents/beta_reader.py` — sections `5b` / `5c` with machine-readable counters.
- `src/agents/phonetic_analyst.py` — stress marking CAPS-only (both formatters).
- `src/utils/document_generator.py` — `_apply_quote_format`, `_collect_quote_block`, the `$$` split
  fix, the bold/italic collision fix, both `_add_nested_formatting*` fixes.
- `tests/test_phonetic_analyst.py` — expectations updated to CAPS-only.
- `docs/plans/WRITER_PROMPT_RULE_8B_FINDINGS.md`, `docs/plans/NEXT_SESSION_PROMPT_session_371.md` — new.

### Deliverable

`Documents/Psalm study guide/Psalm 71 (Opus 5) rev2.docx` — **run 2's** text, i.e. the permissive end
of the range; the third revision has never been run. Named rev2 because the prior file was locked
open in Word. Comparison arms preserved on disk: `_baseline_pre_rule8b/`, `_run1_rule8b/`,
`claude-opus-5/`.

### Next

`docs/plans/NEXT_SESSION_PROMPT_session_371.md` — the author's stated plan: **(a) mine recent guides
for great positive examples, (b) run an A/B/C test** on the three findings above. Then (c) validate
the untested third RULE 8b revision, (d) carried-forward Session-369 items.

---

## Session 369 (2026-07-27): Phonetic analyst rewrite — 16 bugs, stress placement 96.85% → 99.54% ($0, deterministic)

**Trigger**: reading the Ps 70 Opus-5 guide, the author flagged two transcriptions as having the stress on the wrong syllable: `yā-shū-**VŪ**` and `**YĀ**-siy-sū` (Ps 70:4 יָ֭שׁוּבוּ, 70:5 יָ֘שִׂ֤ישׂוּ). Both were wrong; both should be penultimate. Correct: `yā-**SHŪ**-vū`, `yā-**SIY**-sū`. The author's ear was calibrated — the same sentence lists five forms and the other three (`yē-**VŌ**-shū`, `yis-**SŌ**-ghū`, `wə-yis-**MḤŪ**`) were right. **Not a model error**: transcriptions are deterministic output of `src/agents/phonetic_analyst.py`, land in `micro_v2.json` as `phonetic_transcription`, and the writer quoted them faithfully.

**Spend: $0.** Everything here is rule-based and validated against `database/tanakh.db` (312,479 verse rows, 262,799 word tokens).

### Root causes of the two reported cases — different bugs, same false premise

The module assumed **accent glyph position = stressed syllable**. True for impositive accents, false for a whole class.

- **Ps 70:4 יָ֭שׁוּבוּ** carries only **dehi** (U+05AD), which is *prepositive* — written on the first letter whatever the stress. The old table excluded it (with a comment reasoning from הָ֭אָדָם, which happens to be ultima-stressed), so no accent was recognised and it fell through to the "default = ultima" branch. But hollow verbs (ע״ו/ע״י) in the imperfect plural are penultimate: all 10 other Tanakh occurrences of יָשׁוּבוּ with a position-reliable accent put it on the shin (Gen 15:16 יָשׁ֣וּבוּ etc.). Same for the class — יָקוּמוּ (6), יָשִׂימוּ (11), יָבִינוּ (9).
- **Ps 70:5 יָ֘שִׂ֤ישׂוּ** carries U+0598 on the yod plus **mahpakh** (U+05A4) on the sin. The mahpakh is the accent. Unicode names U+0598 "ZARQA" and the table believed it — rated 2 against mahpakh's 1, so `max()` let it win. **Proof of self-inconsistency**: the same word at Job 3:22 יָ֝שִׂ֗ישׂוּ (revia) transcribed correctly as `yā-**SIY**-sū`.

### Accents reclassified from measurement, not from names

Ground truth: the stressed letter of a pointed form, taken from occurrences carrying a single unambiguous impositive accent (~192K accented words, 36,806 seeded forms). Then **every** mark was scored. This overturned two the old table had backwards and would have got wrong from memory:

| class | marks (measured glyph == stressed letter) |
|---|---|
| position-reliable | etnahta 99.9%, shalshelet 100%, zaqef qaton 99.8%, zaqef gadol 99.7%, tifcha 99.8%, revia 99.7%, **yetiv 99.4%**, tevir 100%, geresh 99.9%, gershayim 99.5%, qarney para 100%, telisha gedola 97.2%, pazer 99.6%, atnah hafukh 98.2%, munah 97.3%, mahpakh 99.0%, merkha 99.0%, merkha kefula 100%, darga 99.6%, qadma 97.1%, yerach ben yomo 92.5%, iluy 97.0% |
| postpositive (last letter) | segolta 0.2%, pashta 2.2%, telisha qetana 0.3%, zinor 1.6% — **doubled: inner copy is the stress** (100% / 99.8% / 98.5%) |
| prepositive (first letter) | **geresh muqdam 8.8%**, **ole 7.0%**, dehi 11.2% — no doubling; position is noise |
| context-dependent | U+05BD meteg 1.1% (but silluq on the verse-final word); U+0598 49% overall |

- **Geresh muqdam and ole were rated reliable** in the old table (levels 2 and 1). Both are prepositive. Measured 8.8% and 7.0%.
- **Six marks were absent from the table entirely** and fell through silently: segolta (1,126), qarney para (16), atnah hafukh (195), merkha kefula (14), dehi (2,679), zinor (1,239).
- **U+05BD rated as a primary accent was the single biggest error source**: in **4,313** Tanakh words it is a meteg sitting away from the main stress, and outranking the real accent it stole the stress; only 48 coincide. Now: meteg is never the stress *except* as the last U+05BD in a word containing sof pasuq, where it is the silluq.
- **U+0598's 49% was a bimodal mixture**, resolved by inspection: with a **zinor** partner (prose) it is the zarqa and *does* mark the stress (Gen 2:23 וַיֹּ֘אמֶר֮, 22/22 examples); with **mahpakh/merkha** (poetic) it is the tsinnorit helper and marks nothing (129 + 11 of 157 in Psalms). Ranking it below the reliable accents resolves both cases without a books-based special case.
- **Doubled accents**: the old `cantillation_level >= stress_level` let a later mark at equal level overwrite an earlier one, so a doubled pashta always landed on the postpositive edge copy — guaranteed wrong whenever the doubling existed *because* the stress is not final.

### Algorithm

`_stress_letter()` returns a letter and a provenance tag: **doubled** (inner copy) → **reliable accent** (rightmost; silluq counts) → **tsinnorit** (only when nothing reliable is present) → **lone postpositive** → ultima *by convention* (no second copy was needed because the stress IS final) → otherwise no positional evidence. Validated at letter level before being wired in: accent 99.50%, doubled 99.61%, tsinnorit 99.17%.

`_find_syllable_for_letter()` resolves letter → syllable through the letter's **last** phoneme. The old code guessed a phoneme index as `len(phonemes) + 1`, assuming every letter emits consonant + vowel — wrong for a geminated consonant (two), a mater (one) and a silent shewa (none). The last-phoneme rule is what makes `rab-**BIYM**` land on the second copy of the doubled bet rather than on `RAB`.

### Stress lexicon — the residual, resolved from the MT itself

Prepositive-only words have no recoverable position. Rather than guess, `scripts/build_stress_lexicon.py` reads the stressed letter of every pointed form from verses where its accent *is* unambiguous, giving `src/agents/stress_lexicon.json.gz` (48,721 entries, 0.29 MB). Consulted **only** when the cantillation gives no position, so it can never override a real accent. Stores **letter** indices, not syllable indices, so it survives changes to the syllabifier. Records only stresses read off a real accent (no guess feeds back in) and drops the 122 forms whose readings disagree below 60% agreement — genuine pausal retraction, left to the local accent.

**Hold-out validation** (the in-sample 99.99% is partly circular, since lexicon and ground truth share verses): built from **non-Psalms books only**, scored on Psalms against Psalms-internal ground truth → **125 fixes, 1 regression** (ultima-default 106:1, ultima-by-convention 19:0).

### Eleven more bugs found while working

**Phantom final syllables** — each one unpronounceable, and each able to attract the ultima default onto itself:

| bug | was | now |
|---|---|---|
| hiriq/tsere/segol + yod not a mater | `'e-lō-hiy-**M**`, `tā-miy-**DH**` | `'e-lō-**HIYM**`, `tā-**MIYDH**` |
| word-final consonant cluster | `rō'-sh`, `'ē-lāy-w` | `rō'sh`, `'ē-lāyw` |
| word-final shewa voiced | `lə-hith-hal-lē-**KHƏ**` | `lə-hith-hal-**LĒKH**` |
| mappiq geminated | `hal-lū-yāh-h` | `hal-lū-yāh` |

**Gemination** — `is_geminated` for begadkefat was **dead code**: the guard read `if prev_had_vowel and k >= 0 and chars[k] in self.consonant_map`, but the loop that sets `prev_had_vowel` breaks with `chars[k]` on a *vowel*, so the conjunction was never true. Hence `'a-tāh`, `sha-bāth`, `su-kāh`, `tsa-diy-qiym`. Replaced by `_is_dagesh_forte()` (forte unless word-initial, a non-geminating letter א/ה/ח/ע/ר, or a begadkefat not preceded by a voiced vowel — so `mish-pāt` keeps its dagesh lene). Word-initial dagesh no longer doubles (`zzō'th` → `zō'th`; conjunctive dagesh does open words).

**`_is_vocal_shewa` rule order** — rule 3 (short vowel → silent) returned before rule 4 (dagesh forte → vocal), making rule 4 unreachable: `tid-**FEN**-nū` for tid-də-FEN-nū. Reordered, and the missing **"second of two shewas is vocal"** rule added (`wə-yis-**MḤŪ**` → `wə-yis-mə-**ḤŪ**`).

**Vav** — any vav with dagesh was read as a shureq, so a *doubled consonantal* waw collapsed: `ḥa-ūh` for חַוָּה (823 occurrences). Shureq now requires no vowel of its own.

**Verse level** — `{פ}`/`{ס}` section markers became a word and transcribed as a phantom `**F**` (3,552 tokens); the paseq `׀` produced empty word entries, which is what put the stray double spaces in Ps 70 vv.4-6. Both dropped; sof pasuq deliberately kept, since it is how silluq is told from meteg. Also: furtive patah can never be stressed, so the ultima default steps back over it (`rū-**AḤ**` → `**RŪ**-aḥ`); dead `is_qamets_he` removed; `_transcribe_maqqef_compound` used the raw last index, so a compound ending in a stray maqqef got no stress at all — now the last *non-empty* component; the `__main__` demo had a Latin `l` inside לְעוֹlָם and unaccented text (so it exercised nothing), replaced with real accented Ps 145:1 and Ps 70:4-5.

### Results

| | before | after |
|---|---|---|
| stress correct vs MT (192,364 scored words) | 96.85% | **99.54%** |
| stress errors removed | — | **5,173** |
| word transcriptions changed | — | 79,919 of 262,775 (**30.4%**) — 4,436 in Psalms |
| exceptions over the whole Tanakh | — | **0** |

Psalms provenance after the fix: `accent` 90.5%, `lexicon` 8.0%, `doubled` 0.1% — **98.6% read off the Masoretic text**, 1.4% (251 words) still on the ultima guess (forms appearing nowhere else with a clear accent).

Ps 70 end to end:

```
v4  yā-shū-**VŪ** … hā-'ō-mə-**RIY**-m **HE**-'āḥ  he-**'ĀḤ**
 →  yā-**SHŪ**-vū … hā-'ō-mə-**RIYM** he-**'ĀḤ** he-**'ĀḤ**
v5  **YĀ**-siy-sū wə-yis-**MḤŪ**  … thā-miy-**DH** … 'e-lō-**HIY**-m
 →  yā-**SIY**-sū wə-yis-mə-**ḤŪ** … thā-**MIYDH** … 'e-lō-**HIYM**
v6  … 'e-lō-hiy-**M** ḥū-shāh-**LLIY** … **'A**-tāh … 'al-tə-'a-**ḤAR** **F**
 →  … 'e-lō-**HIYM** ḥū-shāh-**LIY** … **'AT**-tāh … 'al-tə-'a-**ḤAR**
```

**Note `**'AT**-tāh`**: the atnach in `אַ֑תָּה` genuinely sits on the alef — pausal stress retraction, confirmed across the corpus (אתה with etnahta: 25 on letter 0 vs 13 on letter 1). The old output's stressed syllable was right; only the gemination was missing.

### Honest limits

- **The residual 0.5% on the `accent` path is mostly not error.** Gen 1:5 קָ֣רָא, Gen 1:11 עֹ֤שֶׂה, Gen 3:6 וַתֹּאכַ֑ל are contextual retraction: the module follows the local MT accent, which is correct, while a majority-vote ground truth cannot model context. True accuracy is somewhat above 99.54%.
- **`stress_source`** on every word says whether the stress was read off an accent, recovered from a doubled accent/tsinnorit, looked up, or guessed — so an inferred stress is never mistaken for one the Masoretes wrote. `stress_level` redefined accordingly (2 / 1 / 0); nothing outside the module reads it.
- **No psalm outputs regenerated.** Transcriptions are baked into each `micro_v2.json` and quoted verbatim in finished prose, so existing guides keep the old values until re-run — and since 30% of transcriptions changed, any re-run shows visible phonetic differences. Ps 70's two flagged words remain wrong in the shipped markdown; the author explicitly did not want that text patched.

### Files

- `src/agents/phonetic_analyst.py` — +517/−274. New: `_scan_word` (phoneme generation split from packaging, so the letter→phoneme map is testable), `_stress_letter`, `_find_syllable_for_letter`, `_is_dagesh_forte`, `_previous_consonant`, `_vowel_of`, `_char_index_of_letter`, `lexicon_key`, `_load_stress_lexicon`, `_lexicon_stress_letter`. `PhoneticAnalyst(stress_lexicon=...)` accepts an override; a missing lexicon file degrades to the ultima default rather than raising.
- `src/agents/stress_lexicon.json.gz` — NEW data, 48,721 entries. (`data/` is wholly gitignored, hence the location beside the module.)
- `scripts/build_stress_lexicon.py` — NEW, regenerates the above from `tanakh.db`; `--check` reports without writing; verifies the round-trip through the analyst's loader.
- `tests/test_phonetic_analyst.py` — NEW, 30 assertions, one per bug class. The archived `archive/development_scripts/tests/test_phonetic_analyst.py` had no assertions at all (it printed a JSON dump for eyeballing); it still passes.

**Watch**: the next psalm run is the first with corrected phonetics — check that the writer's sound-play arguments still hold up, since ~30% of the transcriptions it reads have changed.

---

## Session 368 (2026-07-26): Terra overreaches as copy editor — pinned back to gpt-5.4; Ps 71 Opus 4.8/5 A/B

**Objective**: Session 367 item (a) — is the Terra copy editor overstepping? — answered before spending on the Ps 71 writer A/B. Investigation spend: **$1.23**.

**Full findings: [`docs/plans/COPY_EDITOR_TERRA_FINDINGS.md`](../plans/COPY_EDITOR_TERRA_FINDINGS.md) — marked SETTLED; do not re-run this A/B.**

### Method

Four copy-editor runs over one identical input (`output/psalm_70/_writer_ab/claude-opus-5/psalm_070_print_ready.md`, 6,875 words), varying only model and prompt.

| Run | changes | cat-7 | Herbert | fortress figure | closing figure | Ps 40:17 waw |
|---|---|---|---|---|---|---|
| `gpt-5.4` | 16 | 6 | untouched | kept | kept | kept |
| `gpt-5.6-terra` (production) | 25 | — | false rewrite | flattened | flattened | kept |
| `gpt-5.6-terra` (re-run) | 28 | 8 | minor edit | **deleted** | flattened | kept |
| `gpt-5.6-terra` + burden-of-proof rules | 28 | **11** | false rewrite | kept | flattened | **falsely deleted** |

### Verdict — Terra is overstepping, but the prompt gap is real and older

**Terra makes ~1.7× the edits of gpt-5.4 on identical input**, concentrated in two classes: (1) **literalizing figurative prose** — the re-run replaced *"a man who needs a fortress can wait inside it; a man who needs extraction cannot wait at all"* (one of the two first-rate arguments justifying Opus 5) with *"suits a psalm whose repeated request is haste"*; every Terra run flattened *"stop asking mid-sentence"*; gpt-5.4 left both intact. (2) **Asserting about outside works with no source in hand** — Terra touched the Herbert paragraph in **3 of 3** runs, gpt-5.4 in 0 of 1.

Two things are **not** Terra's fault: **echo deletion is pre-existing** (under gpt-5.4 the editor removed Lauryn Hill and reframed Vallejo in Ps 62, removed Lorca and Walcott in Ps 67 — sanctioned by category 6); and **the prompt has no scope rule** — category 7 is scoped to *biblical* texts, but the CRITICAL READING STANCE and hedge-hardening pass invite exactly this, and Terra is better at accepting an invitation gpt-5.4 declined.

### The prompt fix that BACKFIRED (documented so it is not retried)

A three-rule "BURDEN OF PROOF ON THE EDITOR" block was added and tested: (a) an outside-world **specificity test**, (b) **never substitute a vaguer contrary claim**, (c) **figures are not claims**. Rule (c) worked. Rules (a) and (b) failed:

- **The specificity test is gameable by confabulation** — Terra satisfied it by inventing *more* specific detail, replacing *chime* answering *rhyme* with "piles up *-ing* rhymes before ending on *chime*." There are no *-ing* rhymes in that stanza and it ends on *ryme*.
- **The framing raised category-7 aggression** (6 → 8 → 11). *"If you are sure enough to overwrite, you are sure enough to be specific"* reads as a licence to assert.
- **It caused the worst error observed** — that run deleted Opus 5's *correct* claim that Ps 40:17 lacks the connecting waw, asserting "it has וְיֹאמְרוּ." Per `database/tanakh.db`, Ps 40:17 = `יֹאמְר֣וּ` (no waw), Ps 70:5 = `וְיֹאמְר֣וּ`. That was one of the four doublet variants justifying Opus 5's adoption, destroyed by a fabricated Hebrew reading — inside category 7's real scope, where ground truth is one SQL query away. All three other runs left it alone.

A **materials-only** rule was designed and discarded before testing: it would have been *actively harmful* here, since `literary_echoes/pass_4_final.txt` supplies only *Denial*'s stanzas 1–2 and says Herbert "lets perceived delay shatter meter and rhyme" — which would have **licensed** Terra's false correction. The *chime*/*ryme* observation was Opus 5's own knowledge, and correct.

### Shipped

1. **`FIGURES ARE NOT CLAIMS`** block in `COPY_EDITOR_SYSTEM_PROMPT` (`src/agents/copy_editor.py`), after the hedge-hardening check; rules (a) and (b) reverted. Prompt now 15,542 chars.
2. **`CopyEditor.DEFAULT_MODEL` → `gpt-5.4`** with an inline pointer comment. Both runners' `copy_mdl` now read `CopyEditor.DEFAULT_MODEL` instead of hardcoding `"gpt-5.6-terra"`, so the pin cannot drift. gpt-5.4 was the only run that damaged none of the four probe cases while still catching real errors (Cranmer's BCP versicle is plural *"make speed to save us"*). Costs ~$0.4 more per psalm ($0.52 vs $0.35) — negligible against a ~$15 run. **Copy-editor only**; Terra stays in production for insight, question curation, figurative curation and echoes 3–4.
3. **`scripts/ab_finish_arms.py --copy-editor-model`** — it constructed `CopyEditor(cost_tracker=tracker)` with no model, silently pinning both A/B arms to `DEFAULT_MODEL` regardless of the pipeline flag.

### Also noted

- The copy editor's run summary **under-counts changes** (reported 10/11/13 where the change files list 16/28/28). Cosmetic, in the category tally.
- **The real structural fix is deferred**: the scripture citation verifier runs *before* the copy editor (STEP 5a½) and feeds it as `supplementary_prompt`, but never after — so the editor's own factual assertions are checked by nothing. A post-copy-edit pass (~$0.15/run) would have caught the fabricated waw deterministically.

---

## Psalm 71 — production run + Opus 4.8/5 writer A/B

Production run **$6.6397** (24 verses), citations all verified, `LANDING: found`. `gpt-5.4` shows exactly **1 call** in the cost breakdown, confirming the copy-editor pin took and nothing else moved off Terra. Deliverables: `Documents/Psalm study guide/Psalm 71 (Opus 4.8).docx` and `Psalm 71 (Opus 5).docx`.

### The copy-editor fix validated at full length — 3 texts, 0 regressions

| text | changes | per 1k words | cat-6 echo removals | substantial deletions |
|---|---|---|---|---|
| production (4.8 writer) | 18 / 7,472 w | 2.41 | 0 | 0 |
| A/B arm — Opus 4.8 | 29 / 7,801 w | 3.72 | 0 | 0 |
| A/B arm — Opus 5 | 19 / 12,494 w | 1.52 | 0 | 0 |

All within the historical gpt-5.4 band (1.7–3.2/1k) against Terra's ~7/1k on Ps 70. **Every edit was in-line — no passage was cut in any of the three.** Category profile is dominated by [8] grammar bloat and [10] jargon glosses: the low-risk, high-value work. Real catches included an internal contradiction (claiming Isa 8:18 is "the one place" a person is a מוֹפֵת while the same paragraph cites Ezek 24:24), an LXX misreading at v.3, an incoherent Taḥanun/Shabbat omission rule, 1 Sam 30's Amalekite slave described as "aging" when the text says only sick, a corrected Talmudic attribution, and a citation fix (Song 8:14 → Song 2:17). The "densest fortress cluster in the Psalter" overclaim was caught **independently in two arms**.

### A/B result — Ps 70's verdict replicates almost exactly

| | Ps 70 | Ps 71 |
|---|---|---|
| output tokens | 1.97× | **1.99×** |
| words | 1.55× | **1.60×** |
| wall time | 1.87× | **1.86×** |

Opus 5: 12,495 w / $2.1869 / 878s. Opus 4.8: 7,802 w / $1.5993 / 471s. Writer-stage delta **+$0.59**; finishing both arms $1.6906.

**Opus 5 is the better GUIDE.** The librarian failed to flag the Ps 71↔31 relationship (below), yet from the identical dossier Opus 5 engaged every verse-level variant and 4.8 engaged none:

| | 4.8 | Opus 5 |
|---|---|---|
| `מָעוֹז` (Ps 31:3's reading) | 0 | 2 |
| `מְהֵרָה` (dropped in Ps 71) | 0 | 2 |
| `לְבֵית מְצוּדוֹת` | 0 | 1 |
| "Psalm 31" mentions | 3 | 11 |

**Zero hallucination, again** — every new cross-reference verified against `tanakh.db`: Deut 26:15, Jer 9:10, Ps 90:1 all verbatim correct, plus *"Psalm 71 drops the מְהֵרָה. It will be back, as חוּשָׁה, in verse 12"* — right, and it reads through a ketiv/qere site to get there (71:12 ketiv `חישה`, qere `[חֽוּשָׁה]`). All four variants **survived the copy edit** in the finished arm.

**4.8 is still the better ESSAY.** `LANDING: found` vs `near-miss`. 4.8's landing: *"This is why an old man wants to live. Not to keep breathing, but to keep the chain unbroken."* The beta reader on Opus 5: both candidates *"approach feeling and then stay on the near side of it — the reader is moved by the precision of the description rather than by the thing itself breaking through."* It also flagged more template feel (Rashi→Radak→Malbim survey). **The `###` intro-header style drift recurred** (2 in Opus 5, 0 in 4.8) — now 2 for 2, so systematic and a concrete target for agenda item (b).

### NEW BUG — doublet detector misses Ps 71 ↔ Ps 31

Ps 71:1–3 is Ps 31:2–4a **redistributed across different verse divisions** (31:2a = 71:1; 31:2b = 71:2a; 31:3a = 71:2b; 31:3b = 71:3a; 31:4a = 71:3b, identical). Ps 31 scored **370.46** — the highest of any related psalm, with a 5-word contiguous phrase — and the section still rendered as the atomized match-lists Session 365 diagnosed on Ps 60↔108.

Measured Jaccard of consonantal token sets (`_find_shared_verse_pairs`):

```
71:1 vs 31:2 = 0.75   <- clears DOUBLET_VERSE_SIMILARITY (0.70)
71:2 vs 31:3 = 0.19
71:3 vs 31:4 = 0.25
```

Exactly **one** pair clears 0.70, so `len(pairs) == 1` falls to the single-verse branch requiring `SINGLE_VERSE_SIMILARITY = 0.8` — **it misses by 0.05 and is dropped entirely**. No second pair can form because the half-verse offset puts the neighbours far below the `GAP_FILL_SIMILARITY = 0.4` bar, and gap-fill assumes a *constant* offset, which drifts here.

**Root cause is the unit, not the threshold**: the shared material spans 3 verses of Ps 71 but ~2.2 of Ps 31, so whole-verse alignment cannot represent it. Colon/hemistich-level or sliding-window alignment over the token stream would catch it. Do not simply lower `SINGLE_VERSE_SIMILARITY` — 0.8 guards against false positives.

Opus 4.8 recovered anyway at thesis level, making it the guide's spine (*"its opening is Psalm 31, its taunt echoes Psalm 22, its closing line reproduces the end of Psalm 35 … The anthology* is *the offering"*) — but never reached the variants, which is precisely what the flag exists to surface.

### BUG FIXED — A/B arms misattributed the Master Writer in the methodology block

Author spotted it: the last page of *Psalm 71 (Opus 5).docx* read **"Commentary (Master Writer): claude-opus-4-8."** It is generated programmatically, which is exactly why it was wrong.

**Cause**: `ab_finish_arms.py` passed the **production** run's `psalm_NNN_pipeline_stats.json` to both arms. Its `model_usage.master_writer` names whichever model ran in production, so every arm credited its commentary to that model regardless of which one actually wrote it. Two independent readers of that file had to be fixed — `commentary_formatter.py:270` (print-ready methodology) and `document_generator.py:1632` (the DOCX block, which rebuilds it from `model_usage` itself rather than from the markdown). Only the second reaches the Word document.

**Fix**: new `_arm_stats_file()` writes a per-arm copy of the stats with `master_writer` set to the arm's model (and `copy_editor` when `--copy-editor-model` is used), falling back to the production file if anything is unreadable — a wrong methodology line must never cost the arm its document. Both call sites now take the patched copy.

**Blast radius — it also affected Session 367's shipped Ps 70 documents.** All four A/B DOCX were regenerated from existing artifacts at **zero AI cost** (`DocumentGenerator` + corrected stats; no re-run of the writer, verifier or copy editor). Verified by reading `word/document.xml` directly:

| deliverable | writer line | Herbert fix |
|---|---|---|
| `Psalm 70 (Opus 4.8).docx` | claude-opus-4-8 | n/a |
| `Psalm 70 (Opus 5) CORRECTED.docx` | **claude-opus-5** | present |
| `Psalm 71 (Opus 4.8).docx` | claude-opus-4-8 | n/a |
| `Psalm 71 (Opus 5).docx` | **claude-opus-5** | n/a |

Session 367's hand-fix to the Herbert passage had been applied to the arm's **markdown**, not only to the DOCX, so regenerating preserved it — checked before overwriting.

Note the two Ps 71 arm DOCX under `output/psalm_71/_writer_ab/` were locked by Word during the fix and remain stale; the `Documents/Psalm study guide/` copies (the actual deliverables) are correct. `Documents/Psalm study guide/Psalm 70 (Opus 5).docx` is the superseded pre-correction copy — false Herbert claim *and* wrong attribution — kept only because deleting an author deliverable is the author's call.

### Session spend

$13.54 — $1.23 investigation, $6.64 Ps 71 pipeline, $3.79 A/B writers, $0.19 beta reads, $1.69 finishing. The DOCX regeneration added $0.

---

## Session 367 (2026-07-25): Model refresh — GPT-5.6 Terra swap, Opus 5 writer A/B, Terra-for-micro probe, two latent bugs

**Objective**: Author asked whether any newer models (Opus 5, GPT-5.5, Gemini 3.6 Flash) were worth adopting — either to cut cost by ≥$1–2/run or to improve quality. Research → one swap shipped, one A/B run with a recommendation, one candidate rejected on evidence, two pre-existing bugs fixed. Spend: **~$9.4** (of which $5.00 was the Ps 70 production run the author was doing anyway).

---

### Baseline: where the money actually goes

Averaged over the last three production runs (Pss 65/67/68) — **$7.41/run**:

| Model | Steps | $/run | Share |
|---|---|---|---|
| `claude-opus-4-8` (3 calls) | macro, synthesis discovery, master writer | $3.18 | 43% |
| `gpt-5.4` (5 calls) | insight, question curator, copy editor, echoes 3–4 | $2.37 | 32% |
| `claude-sonnet-4-6` (2–3) | micro ×2, beta reader | $0.84 | 11% |
| `gpt-5.1` (13–30) | scripture verifier | $0.66 | 9% |
| `gemini-3.1-pro-preview` (2) | echoes 1–2 | $0.36 | 5% |

Ps 65 and 67 ran without the beta reader, so their Sonnet line isolates micro exactly: **output is 88–89% of micro's cost**, which means only output *rate* and output *volume* matter there — input pricing is nearly irrelevant.

---

### SHIPPED: gpt-5.4 → gpt-5.6-terra

GPT-5.6 went GA 2026-07-09 as three "durable capability tiers": **Sol** $5/$30, **Terra** $2.50/$15, **Luna** $1/$6. Terra is priced *identically to gpt-5.4* and is one generation newer, so the swap is **cost-neutral by construction** — replaying Ps 68's exact GPT token volume through both prices gives $2.5334 either way.

Verified before swapping: Terra works with both call shapes the code uses — `chat.completions` + `reasoning_effort="high"` + `max_completion_tokens=65536` (copy editor, insight, question curator) and `responses` + `reasoning={"effort":...}` (echoes pass 3). All `"gpt-5" in model.lower()` routing predicates still match `gpt-5.6-terra`.

Changed: `copy_editor.DEFAULT_MODEL`, `insight_extractor`, `question_curator`, `figurative_curator` (now a `MODEL` class constant instead of four hardcoded literals), `literary_echoes_agent.GPT_VERIFY_MODEL` / `GPT_RECONSTRUCT_MODEL`, and both runners' `insight_model`/`question_model`/`copy_model` defaults. `cost_tracker` gained `gpt-5.6-terra` and `claude-opus-5` entries.

Two deliberate design choices:

- **`--gpt-5-4-*` flags keep their names** and now act as *pin-back-to-gpt-5.4* escape hatches. Before the swap `insight_mdl = "gpt-5.4" if flag else "gpt-5.4"` was a no-op on both branches; now the flag means something and the CLI doesn't break.
- **Runner step-tracking imports the model constants** from `literary_echoes_agent` rather than repeating string literals, so `track_model_for_step` cannot drift from the models actually used.

`literary_echoes_agent._compute_cost_gpt` returns **0.0 for unknown models** — a silent failure mode. gpt-5.4 is still priced there, and a comment now records that a pass reporting $0.00 means a model constant moved without its price. Pass 4 is the regression risk: the code comments record that gpt-5.1 self-terminated early on the ~30K-char Pass-4 prompt, so if truncation reappears, pin `GPT_RECONSTRUCT_MODEL` back to `"gpt-5.4"` first.

**First production run (Ps 70) clean**: 7 Terra calls, `$4.9954` total.

### Rejected on evidence

- **GPT-5.5** — $5/$30, double gpt-5.4, and already superseded by 5.6.
- **Sol** — $5/$30, same objection.
- **Fable 5** — $10/$50 (2× Opus 5), and its migration guide explicitly warns that over-prescriptive prompts *reduce* its output quality. The writer prompt is 49.6K chars of exactly that.
- **Gemini 3.6 Flash** for echoes 1–2 — $1.50/$7.50 vs 3.1 Pro's $2/$12, but only **−$0.12/run**. Verified working at the existing `thinking_budget=24000`. Deferred as cleanup, not a cost program. (`gemini-3.6-pro` does not exist; Flash is the newest tier available.)
- **Luna for the scripture verifier** — ~−$0.25/run on paper, but a smoke test showed Luna emitting **374 output tokens vs Terra's 176** on an identical prompt at `reasoning_effort="high"`: a weaker model that reasons longer, which erodes the saving.

**Conclusion: no $1–2/run saving exists via model substitution.** The money is ~$1.98/run of un-cached Opus input tokens (`cache_read_tokens: 0` on every run to date) — i.e. the shelved `DOSSIER_CACHE_KEEPALIVE_PLAN`, now marginally more attractive because Opus 5 halves the cacheable-prefix minimum from 1024 to 512 tokens.

---

### Opus 5 writer A/B (Psalm 70)

Opus 5 carries **the same sticker price as Opus 4.8** ($5/$25), which makes it look free. It is not. A pre-A/B probe on the real Ps 68 synthesis-discovery dossier (write verses 5–8, `effort=high`) measured **2.2× output tokens and 1.53× visible prose** — Anthropic folds thinking into billed output. The full A/B reproduced it almost exactly.

New harness `scripts/ab_writer_models.py` re-reads a completed run's macro / micro / dossier / synthesis-discovery artifacts and runs **only** `write_commentary` once per model, so the model is the sole variable:

| model | effort | cost | out tok | words | secs |
|---|---|---|---|---|---|
| claude-opus-4-8 | high | $1.1134 | 15,069 | 4,216 | 281 |
| claude-opus-5 | high | $1.4796 | 29,716 | 6,527 | 526 |

**1.97× output tokens, 1.55× words, 1.87× latency, +$0.37 on this stage** — roughly **+$1.5/run** if macro and synthesis discovery follow. Both arms ran at `effort=high` deliberately, so the A/B isolates the model rather than the effort setting.

#### Verdict: Opus 5 is the better guide; Opus 4.8 is the better essay

Both independently landed the same core reading (the Ps 40 doublet, the מְבַקְשֵׁי/מְבַקְשֶׁיךָ pun, no divine name in the curse verses, the יִגְדַּל אֱלֹהִים → *Yigdal* redaction fingerprint). Above that floor:

**Opus 5 recovered four doublet variants 4.8 missed** — all confirmed against `tanakh.db`:
- Ps 35:4 reads **חֹשְׁבֵי** רָעָתִי vs our חֲפֵצֵי → "Psalm 35's enemies calculate. Ours crave." 4.8 quoted 35:4 but truncated before the phrase and mistranslated the line's end.
- Ps 40:16 has הָאֹמְרִים **לִי** הֶאָח; Ps 70 drops the לִי → "the taunt loses its target and becomes ambient."
- Ps 40:17 has יֹאמְרוּ (no waw) and **תְּ**שׁוּעָתֶךָ vs our **יְ**שׁוּעָתֶךָ.
- Ps 40:18 has **עֶזְרָתִי** vs our **עֶזְרִי**. (Opus 5's "agent noun / my *helper*" gloss on this was overreach and the copy editor correctly knocked it down; the variant itself is real.)

**Two first-rate arguments 4.8 lacks entirely**: אַל־תְּאַחַר is *legal* vocabulary reversed (Deut 23:22 vows, Exod 22:28 firstfruits — "the verb for a human being who owes God something and is slow about it… the psalm forbids God to be late"); and the argument from absence — "it never once asks for shelter… a man who needs a fortress can wait inside it; a man who needs extraction cannot wait at all."

**Utilization, not padding**: every addition was checked against the 145K-char dossier — Cassian, Monteverdi, Benedict, Cranmer, Agpeya, Britten, Midrash Tehillim, Malbim all present; all five literary authors were in the echoes file. Opus 5 used **4 of 5** literary echoes vs 4.8's **2**. Zero hallucination. Opus 4.8 left paid-for research on the table.

**4.8 wins on**: compression ("the boldest compositional act in this psalm is a pair of scissors, not a pen" — best sentence in either), the "sorting machine" organizing frame, one sharper catch (Ps 38:23's חוּשָׁה לְעֶזְרָתִי is Ps 70:2's words *in reverse* — a chiasm Opus 5 only noted as a shared formula), and a clearer affective landing.

**Accuracy — correcting an in-session error**: a 14-citation hand-sample suggested Opus 5 was clean and 4.8 had two defects. The exhaustive verifier says otherwise: **4.8 = 1 flagged issue** (1 Chr 16:4 with וּלְהַלֵּל silently dropped), **Opus 5 = 2** (Prov 20:27 quoted with אֱלֹהִים where the verse has יְהוָה; Mic 5:3 with וְעַתָּה for כִּי־עַתָּה). The copy editor caught more in both, including a real Hebrew error in 4.8 the hand-review missed — **עוּשָׁה** for Ps 22:20's **חוּשָׁה**. Both models slip at a comparable low rate; the sampling conclusion was wrong.

**Recommendation: adopt Opus 5 for the writer**, add the migration guide's conciseness instruction, and cap literary echoes at 2–3. 6,527 words for a five-verse psalm is a lot, and Opus 5 also introduced two `###` body headers the production intros do not use.

---

### REJECTED: Terra for the Micro Analyst

Micro is the only Sonnet 4.6 consumer of consequence and the most quality-critical agent in the pipeline, so "is Terra smarter at the same price?" was worth testing — but `micro_analyst.py` is **Anthropic-only** (two `self.client.messages.stream()` sites; the docstring mentions OpenAI, the code never implements it). Rather than build that branch on spec, `scripts/EXPERIMENT_micro_terra_probe.py` rebuilds the **exact** Stage 1 prompt and sends it to Terra, diffing against the saved Sonnet output. **$0.54, 441s, no truncation.**

Comparison is apples-to-apples: `analyze_psalm` builds `micro_v2.json` from Stage 1 discoveries + phonetic data only — Stage 2/3 never feed back into it.

| | Sonnet 4.6 | Terra @ xhigh |
|---|---|---|
| verses covered | 37 | 37 |
| lexical insights | 81 | 78 |
| figurative elements | 59 | 50 |
| interesting questions | 10 | 16 |
| **chars per verse** | 328 | **158** |
| **chars per lexical insight** | 477 | **333** |

Terra finds nearly as many things and says about half as much about each. Reading the output, the shortfall is *facts*, not verbosity compliance: on v.3 it misses the מׇעֳמָד↔מַעֲמַקֵּי sound-play and the שִׁבֹּלֶת double meaning; on v.22 it hedges the botanical identification and refers to "later passion interpretation" with **no verse citations**, where Sonnet gives Matt 27:34 / Mark 15:23 / John 19:28-30, LXX βρῶμα and χολή, and the 2 Sam 13:5 cognate. Those specifics are exactly what the Synthesis Scholar and Master Writer mine.

**Cost per unit of scholarship is a wash** — 63% of the content for ~60–72% of the cost. This reproduces Session 362's "cheaper = thinner" finding exactly. **Micro stays on Sonnet 4.6 and the OpenAI branch was never built** — $0.54 spent to avoid roughly half a day of plumbing.

Config note for any future attempt: micro runs `thinking={"type":"enabled","budget_tokens":32768}` + `effort="max"` (the Session-294 exhaustion guard). Terra accepts `xhigh` but **rejects `max`**, and GPT has no thinking-budget knob at all — reasoning counts against `max_completion_tokens` with no separate ceiling.

> **Probe gotcha recorded**: `MicroAnalystV2`'s default `db_path` is `"data/tanakh.db"`, a **69KB stub**. The pipeline always overrides it with `database/tanakh.db` (86MB). Using the class default yields a bare "Psalm N not found in database".

---

### Two latent bugs fixed

**1. Reasoning tokens were never recorded.** Six sites read `getattr(response.usage, 'reasoning_tokens', 0)`, which exists on **neither** OpenAI API — it is nested under `usage.completion_tokens_details.reasoning_tokens` (chat.completions) or `usage.output_tokens_details.reasoning_tokens` (responses). Because `getattr` swallowed the miss, every GPT agent logged `thinking_tokens: 0` while `literary_echoes_agent` — the one module reading the nested path — correctly reported ~10.9K reasoning tokens per Ps 68 run.

**The naive fix double-bills.** `completion_tokens` already *contains* the reasoning tokens, and `CostTracker.calculate_cost` **sums** `output_cost + thinking_cost`. Passing the raw completion count as `output_tokens` alongside the reasoning count inflates every GPT figure — on Ps 68's volume, $2.3702 → $2.5334 (+6.9%). New `src/utils/openai_usage.py` therefore exposes `split_output_tokens(usage) -> (non_thinking, reasoning)` whose two values sum to the original count, keeping totals **bit-identical** while making the split correct. Verified: old $2.3702 = new $2.3702, naive $2.5334. Applied to `copy_editor`, `insight_extractor`, `question_curator`, `figurative_curator`, `macro_analyst`, `liturgical_librarian` (×2). `scripture_verifier` already read the nested path and was left alone.

**Historical cost totals were always correct** — only the reported output-vs-thinking split was wrong. Ps 70 is the first run to log real GPT `thinking_tokens` (8,944 on Terra, 325 on gpt-5.1).

**2. Effort-gate drift.** Three copy-pasted `if "opus-4-7" … elif "opus-4-8" …` ladders (`macro_analyst`, `synthesis_discovery`, archived `master_editor_v2._call_claude_writer`). `claude-opus-5` matches none of them and would fall through with **no `output_config` at all**, silently running at the API default with nothing in the logs. Replaced by `src/utils/model_effort.py` (`effort_for` / `apply_effort`), which logs when a model matches no tier. Mapping: 4.7 → `max`, 4.8 → `high`, opus-5 → `high` (deliberately matched to 4.8 so the A/B isolates the model), anything else → omit the parameter (Opus 4.6 and earlier 400 on `output_config`).

`claude-opus-5` was also blocked at the CLI — `--master-editor-model` had `choices=["claude-opus-4-8","claude-opus-4-7","claude-opus-4-6"]` in both runners. Now includes it.

---

### Watch item: the Terra copy editor is overstepping

Finishing both A/B arms through the production path (`scripts/ab_finish_arms.py` — print-ready → citation verification → copy editor → section merge → DOCX) surfaced a **factual regression introduced by the copy editor**.

Opus 5 wrote that Herbert's *Denial* withholds its rhyme in every stanza but the last, then "grants the rhyme at last: *chime* answering *rhyme*." **That is correct** (verified externally: "They and my minde may chime, / And mend my ryme"). Terra overwrote it with *"the final stanza still withholds a final rhyme. Psalm 70 does not use rhyme"* — false — and flattened "a shattered vessel that repairs itself in the last line" into "marks the strain in broken rhymes." Reverted by hand; Opus 5 DOCX rebuilt as `Psalm 70 (Opus 5) CORRECTED.docx`.

It also **deleted 4.8's Anna Akhmatova comparison outright**, taking that arm from two literary echoes to one. Change counts: **26 edits to 4.8, 25 to Opus 5** — many legitimate (real overclaims, unglossed technical terms, the 1 Chr 16:4 and Ps 22:20 citation fixes), but it is confidently "correcting" literary and formal claims outside its competence. This is a live risk in the swap shipped today and is item (a) for Session 368.

---

### Deliverables

- `Documents/Psalm study guide/Psalm 70 (Opus 4.8).docx` — 4,044 words
- `Documents/Psalm study guide/Psalm 70 (Opus 5) CORRECTED.docx` — 6,344 words
- Both taken through the identical production path incl. the Session-366 divine-names conversion (`DocumentGenerator` constructs a `DivineNamesModifier` internally).
- Arms preserve `*_pre_copy_edit.md`, so raw writer output remains inspectable.

### Spend

| Item | $ |
|---|---|
| Ps 70 production run (first Terra run) | 4.9954 |
| Opus 5 vs 4.8 writer A/B (incl. beta reads) | 2.7244 |
| Finishing both arms through DOCX | 0.6824 |
| Terra micro probe (Ps 69) | 0.5364 |
| Opus 5 vs 4.8 pre-A/B verbosity probe | 0.3910 |
| Smoke tests, token counts, model listings | ~0.05 |
| **Total** | **~9.38** |

### Verification

Compile check on every touched file; `--help` on all seven CLI entry points; full agent-module import sweep; existing test suite (3 passed). The A/B harness was self-tested end-to-end with a stubbed writer (file I/O, cost plumbing, summary math, and the one-arm-fails path) before any paid call. `openai_usage` has 8 unit cases plus a live `gpt-5.6-terra` check (old code reported 0, fixed code 30).

---

## Session 366 (2026-07-19): Divine-names converter — prefixed אֵל and three sibling misses

**Objective**: Author read the Ps 68 output and suspected the divine-names converter had missed instances of אֵל. Confirmed, root-caused, fixed four defects in the same family, and verified against the whole corpus. Spend: **$0** (deterministic; no model calls).

---

### The report, confirmed

Ps 68 shipped with **7 unconverted `הָאֵל`** — in `psalm_068_copy_edited.md`, `psalm_068_commentary.docx`, and both `Psalm 68 (OLD/NEW pipeline).docx`. The giveaway is v.21, where a single clause converts one El and not the other:

> הָאֵל לָנוּ **קֵל** לְמוֹשָׁעוֹת

Plus **1 unconverted `שַׁדַּי`** (v.15 discussion, in `אֲנִי־קֵל שַׁדַּי)` — El converted, Shaddai not, in the same phrase).

Corpus-wide scan: **44 prefixed-El misses across 17 psalm outputs** (Ps 42 ×8, Ps 68 ×7, Ps 57 ×5, Ps 69 ×4, then a tail of 1–2).

### Root cause (`src/utils/divine_names_modifier.py`)

`_modify_el_tzere` required whitespace/punctuation **immediately** before אֵ:

```
r'(^|[\s\-\u05BE*_.,;:!?...])אֵ([\u0591-\u05C7]*)ל(?=...)'
```

Any attached prefix letter therefore killed the match. Elohim has had a prefixed-forms rule since Session ~200 (Pattern 2b, `[ובכלמ]`); El never got the equivalent. `יִשְׂרָאֵל` was correctly untouched, which is why the gap survived so long — the pattern looked deliberately conservative.

### Four fixes

1. **Prefixed El** — new module-level `_PREFIX` allows up to two stacked prefix letters (ה/ו/ל/ב/כ/מ) with their own vowel/dagesh marks. The prefix must itself sit on a word boundary, so `יִשְׂרָאֵל`, `יוֹאֵל`, `מִיכָאֵל`, `גַּבְרִיאֵל`, `גֹּאֵל` stay untouched. Applied to both the base and the Eli (`אֵלִי`) patterns.
2. **Shaddai boundary class** — was `[\s\-־.,;:!?]` while El's included parens/quotes/markdown, so `שַׁדַּי)` never converted. Both now share one `_BOUNDARY` constant (also applied to the two doc comments and the `has_divine_names` detection patterns, which had drifted the same way).
3. **Trailing cantillation on the final letter** blocked the boundary lookahead — `אֶל־אֵל֮` (Ps 43:4), `גַּם־אֵל֮` (Ps 52:7). Lookahead now tolerates marks before the boundary; safe because real letters still block, and regex backtracking preserves the maqaf case.
4. **Two-letter prefixes** — `וְלָאֵל` (Ps 53).

Fixes 3–4 surfaced while verifying 1–2 and are the same defect the author reported, so they were folded in rather than deferred.

### Demonstrative guard (judgment call — flagged to author)

The corpus A/B caught a **real false positive the prefix fix would have introduced**, in Ps 30:

> וַיַּהֲפֹךְ אֶת הֶעָרִים **הָאֵל**, "He overturned those cities" (Gen 19:25)

That `הָאֵל` is the archaic plural demonstrative *"those"*, not the divine name — same consonants and vowels, no regex can separate them lexically. In **every** biblical instance (Gen 19:8, 19:25; Lev 18:27; Deut 4:42, 7:22, 19:11; 1 Chr 20:8) it follows the definite plural noun it modifies, which makes it guardable: `_is_archaic_demonstrative` skips conversion when the immediately preceding word is a definite plural noun (`ה…ים` / `ה…ות`, optionally carrying its own vav). "Immediately preceding" matters — checking anywhere earlier in the line misreads Hebrew quoted after English prose (verified against the Ps 30 line that quotes Ps 18:33 after a colon, which must still convert).

This is a heuristic on a genuinely ambiguous form. Revisit if it ever suppresses a real name.

### Verification

- **46-case suite** (scratch): all pass. Must-preserve cases include `אֵלַי`, `פְּנֵה־אֵלַי`, `אֵלֵךְ`, `הָאֵלֶּה`, `הַדְּבָרִים הָאֵלֶּה`, the angel names, `שָׂדָֽי` (SIN) and `שְׁדּי` (breasts).
- **Archived `test_divine_names_shin_sin.py`**: green. One expectation was stale — it asserted `וְאֵל שַׁדַּי` → `וְאֵל שַׁקַּי`, i.e. it encoded the bug. Updated to `וְקֵל שַׁקַּי`. (Run with `PYTHONPATH=.`.)
- **Corpus A/B**: loaded the HEAD modifier and the patched one side by side, ran both over all `output/psalm_*/psalm_*_copy_edited.md`. **37 word-level changes, all genuine divine names**; the Gen 19:25 demonstrative correctly preserved. Diffing against HEAD (not against the files) was necessary — older psalm finals predate the modifier being applied at this stage, so a naive file-vs-output diff conflates pre-existing behavior with the change.

### Deferred by author

**יָהּ** — the modifier has **no Yah rule at all**. 4 occurrences in Ps 68 alone, including `בְּיָהּ שְׁמוֹ` (v.5) and v.19. This is a design call rather than a regex bug: convention would be `קָהּ` or `י־ה`, and `הַלְלוּיָהּ` needs its own answer. Author chose to leave it.

### Not done — outputs not regenerated

The modifier runs at **DOCX-build time** on the edited markdown (`document_generator.py:1589`, plus the paragraph/table helpers), not at pipeline time. So Ps 68 and the 16 other affected psalms can be corrected by **re-rendering the DOCX at zero AI spend** — no pipeline re-run. Not yet done; offered to the author.

**Files changed**: `src/utils/divine_names_modifier.py` (+81/−24), `archive/development_scripts/root/test_divine_names_shin_sin.py` (1 stale expectation).

---

## Session 365 (2026-07-06): Related Psalms section — value audit, then doublet detection + noise-floor fixes

**Objective**: Author asked whether the "similar psalms" analysis (the `## Related Psalms Analysis` dossier section from `related_psalms_librarian.py`) is net raising or lowering final-guide quality. Audited 13 recent runs (Pss 55–68), then implemented the three approved fixes. Spend: **$0** (all deterministic + prompt edit).

**Audit findings (evidence in outputs/)**:
- **Section cost**: 0–23% of dossier chars (median ~8%; Ps 60 was 50.8K chars = 23.4%, truncated at the 50K cap; Ps 67 has no connections entry at all). Read by three paid models per run (GPT-5.4 synthesis, Opus SD sidecar, Opus writer).
- **Verdict: net positive but inefficient.** Of 38 librarian-suggested psalms, ~13 got any final-guide mention, and only some of those are librarian-attributable. All traced wins came from *distinctive* material (verbatim phrases, rare-root clusters); the low-IDF shared-root tail (קרא, שמע, אם, ולא…) — the bulk of every section — was used exactly zero times in 13 runs. No harm found: no guide ever adopted a spurious connection.
- **Gold case (Ps 66→81)**: librarian's cluster (רוע אל phrase, שמע…בקול skipgram, roots יכחש+בחן) → SD OBSERVATION 10 ("hearing vector reversed", anchored on "related-psalms section") → writer's v.19 paragraph → beta reader "LEANED IN… exactly the kind of intra-Psalter connection I can't get from footnotes" + cited in Freshness 9/10. Unavailable from any other source. Also real: 64→140 ("Psalm 140 supplies the snake"), 62→49; 65→74/36 produced two excellent SD observations the writer dropped.
- **Catastrophic miss (Ps 60→108)**: Ps 108 = Ps 57:8-12 + 60:7-14 nearly verbatim. The section spent 50.8K chars on this one connection (score 7454, eleven 6-word verbatim phrases) and **the production guide contains zero mention of Psalm 108** — no "doublet", no "reused", nothing; SD missed it too. Root cause: the format atomizes verse-level duplication into thousands of trivially-true matches and never states the conclusion. Same lesson as distributional facts: state computed conclusions, don't dump atoms.

**Fix 1 — deterministic doublet detection** (`related_psalms_librarian.py`): per related psalm, verses are aligned by consonantal token-set Jaccard (≥0.7; tokenizer splits maqaf, reads qere/drops ketiv per the distributional_facts convention; verses <4 tokens excluded so generic superscriptions can't match), then an iterative gap-fill extends runs to same-offset neighbors at ≥0.4 (mid-run redaction variants — e.g. 57:10//108:4 where אדני→יהוה — score 0.43–0.63 and are the *most* interesting verses). ≥2 pairs = **DOUBLET**: alert line in the preamble + a headline block with per-verse status and word-level diffs (difflib on consonantal keys, pointed text displayed), and the atom listings for that pair are suppressed entirely. A lone pair ≥0.8 gets a "Near-verbatim shared verse" flag above normal listings.
- **Verified**: 60↔108 full 8-verse run w/ variants surfaced (וְלִי↔לִי, הִתְרוֹעָעִי↔אֶתְרוֹעָע person shift, מָצוֹר↔מִבְצָר, dropped אַתָּה + plene בְּצִבְאוֹתֵינוּ↔בְּצִבְאֹתֵינוּ); 57↔108 offset run 57:8–12//108:2–6 incl. the Elohistic אדני↔יהוה diff; 53↔14 and 70↔40:14–18 caught bidirectionally; bonus legit catch 70:3//35:4. Zero false flags on 55/56/58/59/61/62/63/64/65/66/68.
- Ps 60's section: **50,758 → 3,451 chars (−93%)**.

**Fix 2 — noise floor**: shared roots keep full verse contexts only for the top `MAX_DETAILED_ROOTS = 10` by IDF; the common tail is named in one line ("*Also shared (17 more common roots, contexts omitted): …*") so clusters stay visible at ~2% of the cost. Skipgrams deliberately untouched — the audit initially proposed cutting 2-word skipgrams, but the 66→81 gold case *used* one (שמע…בקול); they're few and cheap. Section sizes across Pss 55–68: median −24% (57: −66%, 68: −60%, 55: −43%, 66: −34%); 66→81 cluster verified intact post-change. CLI `main()` also got the UTF-8 stdout fix (same as distributional_facts).

**Fix 3 — writer prompt** (`master_editor.py` item 9, Comparative Biblical Usage): psalm-level relationships (doublet / sustained mirror from distinctive shared vocabulary) declared first-rank material — name the psalm, quote the shared Hebrew, make the difference mean something; "a doublet flagged in the research but absent from the guide is a scholarship gap any reviewer would catch." Prompt 49,075 → 49,589 chars (+1.0%); SI inheritance verified (derives via `.replace` on an untouched anchor).

**Verification**: py_compile both files; e2e on the exact production call path (`format_for_research_bundle(psalm, matches, max_size_chars=50000)`) plus full-text mode for Pss 60/66 — doublet block present in both modes, no exceptions. No unit-test file exists for the librarian (none did before).

**Watch next production psalm**: whether SD/writer actually engage a doublet when one fires (next doublet psalms upcoming: 70/40 pair is far off; the flag also benefits reruns of 53/57/60/108), and whether the root-cap tail line ever needs to grow back to 12–15 if SD starts citing capped roots by name.

---

## Session 364 (2026-07-05): Local validation of Session-363 features — distributional facts vs real DB, wit-exemplar completion, beta-reader meta-evaluation

**Objective**: Execute `docs/plans/NEXT_SESSION_PROMPT_session_364_local_validation.md` (written by the Session-363 cloud instance): (1) smoke-test `distributional_facts.py` against the real tanakh.db; (2) read the last 7 finals and finish `voice_exemplars.md`; (3) run the beta reader on recent outputs and evaluate THE AGENT as an instrument. Spend: **$0.76** (9 beta reads); Tasks 1–2 free.

**Prompt-era map (established from git + mtimes; underpins everything below)**: The Session-359 wit/gloss prompt was committed 2026-06-21 09:39 (`4fb8da4`). Local production finals exist for Pss 61–67 (the cloud brief thought 61/62 existed only as compare outputs). **Pre-359 productions**: 67 (6/03), 61 (6/17), 62 (6/19). **Post-359 productions**: 63 (run started 09:42 on 6/21 — three minutes after the commit), 64 (6/23), 65 (6/27), 66 (7/03). The author-praised 61/62 wit lives in gitignored `output/psalm_6X/_writer_compare_new/`. ALL outputs predate the Session-363 affective-landing prompt → all are valid "before" baselines.

**Task 1 — Distributional facts: WORKS (+ two small fixes shipped)**:
- `database/tanakh.db` is the real DB (312,479 concordance rows); `data/tanakh.db` is the empty stub. Auto-search order finds the right one.
- Runs in **<1s per psalm** (vs the 60s worry threshold); blocks ~4.0K chars (in the 3–6K target).
- **Known facts confirmed**: פצמתה (Ps 60:4) and שבלול (Ps 58:9) flagged as unique forms; Ps 58 divine tally correctly catches the single YHWH in v.7; Ps 60 shows 0 YHWH (Elohistic). Ps 60:12's doubled אלהים explains the 5x-across-4-verses tally.
- **Signal check: real, not noise.** Ps 60's rare-form table lights up the Ps 108 doublet (6+ rows pointing at Ps 108); זנחתנו 2x (vv. 3, 12) is the published seal-verse catch; Ps 58 shows its famous hapax cluster (14 unique forms) and כמו 6x = the simile chain. These would have fed real published insights.
- **Fix 1 (cp1252)**: the CLI crashed printing Hebrew/≤ on Windows consoles — `__main__` now reconfigures stdout to UTF-8.
- **Fix 2 (ketiv/qere)**: the DB stores ketiv/qere as two adjacent bracketed tokens (`(ועננו)` `[וענני]`; 2,138 DB-wide), producing spurious "unique form" rows, fake ketiv→qere adjacent pairs, and undercounts. The module now reads the qere (drops the ketiv token, unwraps brackets) and corpus counts match plain + `[bracketed]` spellings together. Verified: Ps 60:7's qere וענני correctly rises to 6x and exits the rare table; אלהים 680→681 (a qere occurrence); freed cap seats surfaced 3 legit rare rows (יחלצון, ליראיך, מחקקי).
- Notes: the first/last-verse inclusio section rarely fires on superscripted psalms (v.1 = superscription; the repeated-forms table catches those cases, e.g. זנחתנו); superscription bigrams dominate Ps 60's pair table (header licenses discarding); no unit-test file for the module exists locally (the Session-363 test was a cloud-side throwaway). Sidecar splice activates automatically next pipeline run.

**Task 2 — voice_exemplars.md completed (all 5 known candidates verified verbatim + 12 new Tier-1 entries)**:
- All five Session-359 author-praised passages verified in situ in the compare outputs, quoted exactly with locations (Tier-1 #11–15): "Rank does not add a single gram"; "the lexicons throw up their hands ('text dubious,' says BDB)"; "Sanctuary-access is the estate God deeds to the landless"; "tomorrow, and the day after that"; + new find "Horace's emperor shines; the psalmist's king is merely kept."
- Post-359 productions 63–66 harvested (Tier-1 #16–22), best of session: **"There is no battle here, no equal cosmic rival, no narrative of war. There is a participle."** (Ps 65 v.8); "You cannot photograph an answered prayer. You can only be told." (Ps 66); "The shark at least shows its teeth. The slanderer, like Macheath, smiles." (Ps 64).
- **Wit density post-359 ≈ 4–7 genuine moments/guide vs ~1–2 in pre-359 productions 61/62** (67 is pre-359 but wit-positive — RULE 13 predates 359; the 359 complaint was specifically 61/62). **The "One does not…" mold appears in ZERO of the 61–67 outputs — the Session-359 deletion killed it.** New anti-pattern family flagged: essay-opening deadpan setup now has 4 members; a sampler should include at most one.
- The Amichai poem persists in compare-61 v.9 (baked into research_v2.md, exactly as Session 359 predicted — clears only when literary echoes regenerate).
- **Affective-landing near-miss baseline** (informal "before" data): 65 has the closest thing to a landing ("the relief of watching a force that has been crushing you change sides"); 61/63/66 close (Amichai close; Shamlou/Arendt close; Rachel Bluwstein "what is spent when suffering is made into shareable speech?"); 64/62 medium; **67 none** (cerebral throughout).

**Task 3 — Beta reader meta-evaluation (9 reads: Pss 61–67 productions + Ps 65 repeat + compare-62 via `--input-file`)**:

Baseline score table (the "before" numbers for the affective-landing feature):

| Psalm | Era | Engage | Clarity | Fresh | Wit | Emotional |
|---|---|---|---|---|---|---|
| 61 | pre-359 | 8 | 8 | 9 | 7 | 7 |
| 62 | pre-359 | 8 | 7 | 9 | 6 | 7 |
| 63 | post-359 | 8 | 8 | 9 | 6 | 7 |
| 64 | post-359 | 7 | 8 | 8 | 6 | 7 |
| 65 run1 | post-359 | 8 | 8 | 9 | 7 | 7 |
| 65 run2 | post-359 | 8 | 7 | 9 | 7 | 7 |
| 66 | post-359 | 8 | 8 | 9 | 7 | 7 |
| 67 | pre-359 | 8 | 8 | 9 | 7 | 6 |
| 62-compare | post-359 A/B | 8 | 9 | 9 | 6 | 7 |

Check-by-check against the brief's table:
- **Quote fidelity: PASS** (~30 quotes spot-verified across 7 reports; all verbatim except two word-level morphs — Ps 63 "asks"→"asked", Ps 62 "self"→"soul" inside quotation marks. No fabricated quotes).
- **Discrimination: FAIL at the score level.** Nine reads span Engagement 7–8, Clarity 7–9, Freshness 8–9, Wit 6–7, Emotional 6–7 — the classic clump. The "competent but forgettable = 5-6" anchor is not being used.
- **Known-contrast calibration: FAIL.** Pre-359 Wit (7, 6, 7) vs post-359 (6, 6, 7, 7) — no gap, if anything inverted. Decisive same-psalm test: **compare-62 (containing the author's favorite wit) scored Wit 6, identical to pre-359 production 62.** The reader's wit-quoting also diverges from the author's taste: it favors comparison-payoff lines and missed the flagship deadpans ("Rank does not add a single gram" unquoted in its own report; "You cannot photograph an answered prayer" unquoted) though it did catch "There is a participle" and "same eye, opposite emotional charge."
- **Affective-landing honesty: MIXED, threshold too permissive — but the detector tracks real material.** Found a "landing" in 8/9 reads; never used the licensed "Nothing moved me" (67 hedged: "close enough to count" — and 67 is exactly the guide my own read scored as having none; its EI 6 is also the only sub-7). Strong validity signal: **both readings of Psalm 62 — production and compare, different texts — independently picked the same insight as the landing** ("certainty migrates from outcome to ground"), and its picks match my own near-miss baseline in ~5/7 guides.
- **Sag-point plausibility: PASS.** Ps 61 v.6 re-treads-the-intro (agree); Ps 63 v.11 "traffic-jam of parallels" (agree); Ps 66 vv.11–15 "four literary comparisons in five verses" (exact and true); both Ps 65 runs agree on the v.6-area template feel + Purim Krovetz padding. It also caught real defects the pipeline missed: dangling JPS footnote markers "-a"/"-c" in Ps 64's psalm text, unglossed "precative perfect" (Ps 67 — a copy-editor category-10 leak), unglossed "Ugaritic" (Ps 61).
- **Stays in role: PASS with hairline exceptions** ("belongs in the introduction rather than buried here", "the setup could be tighter" — edit-flavored but framed as experience; no fix proposals).
- **Noise: PASS on scores** (repeat run: 4/5 dimensions identical, Clarity ±1). **Qualitative content is noisier**: the two Ps 65 runs picked different affective landings, and directly contradict each other on which literary comparison is weakest (run 1: Kafka weak/Du Fu good; run 2: Du Fu weak/Kafka good). Consistent with the Session-358 judge-noise finding: trust only what reproduces across runs/psalms.

**VERDICT: usable as-is as a PROSE instrument; do not use the scores to measure prompt-change deltas.** The reports' sag calls, confusion catches, and defect catches are specific, mostly reproducible, and match an independent close read; the five scores clump too tightly and failed the wit known-contrast, so they can serve only as a floor-alarm (a guide scoring 5s would mean something). For the affective-landing before/after, read the reports qualitatively: what passage it quotes and with what intensity language — require sign-consistency across two runs before trusting a delta. If the author wants to tighten the prompt (small edits, not growth): (i) harden the score anchor (e.g. "the median guide scores 5; justify every point above"); (ii) define Wit as RULE-13 deadpan (argument-carrying) vs warmth, ideally with 1–2 approved exemplars; (iii) require a machine-readable `LANDING: found / near-miss / none` line; (iv) explicitly ban edit-flavored phrasing. These are advisory — the agent already feeds nothing downstream.

**Files modified**: `src/concordance/distributional_facts.py` (UTF-8 CLI, ketiv/qere normalization + combined counting), `docs/prompts_reference/voice_exemplars.md` (Tier-1 #11–22, texture additions, anti-pattern status, provenance update). **Files created**: `output/psalm_6*/psalm_*_beta_read.md` (61–67). **Brief archived** to `docs/plans/archive/`. Minor observation for a future session: Ps 66's methodological summary shows "Psalm Verses Analyzed: 0 / LXX: 0 / Concordance: N/A" — a stats artifact worth a look.

**Part 2 (same day, author decisions): voice sampler WIRED + live writer A/B on Ps 66 ($1.47 + $0.09 beta read)**

- **Voice sampler wired** (`master_editor.py` RULE 13): the single Ps 48 "real-estate listing" gold example DELETED (one example = one mold to over-copy — the same failure mode as the Ps 52 example Session 359 removed) and replaced with six Tier-1 exemplars from the pipeline's own output, each annotated with its move, capped by an explicit anti-copy clause ("if a sentence of yours could be mistaken for a variation on one of these, cut it"). Net +621 chars (+1.3%, 48,082 → 48,703); propagates automatically to the SI prompt (verified by import). Final set: "keeps good books" (Ps 58) / "single gram" (62) / "There is a participle" (65) / "lexicons throw up their hands" (62) / "shark…Macheath smiles" (64) / "emperor shines…merely kept" (61).
- **Writer-only A/B on Ps 66** (via a corrected wrapper for the archived `compare_writer.py` — its self-computed ROOT broke after archiving; wrapper lives in the session scratchpad, not the repo). Opus 4.8, $1.47, output in gitignored `output/psalm_66/_writer_compare_new/`. Results:
  - **Affective landing: FIRED.** Both stages built the same landing (essay ¶: "the prayer bounce off the ceiling… Everything grand in the first half hangs on whether that one flat sentence is true"; v.19: "Strip away the craft for a moment… the fear that the room was empty, that no one was on the other end… The poet has spent nineteen verses earning the right to say it simply, and then says it simply."). Mild dilution artifact: the landing is duplicated across intro and v.19 with recycled imagery ("bounce off the ceiling" / "bounce back unheard") — Stage 1/Stage 2 don't see each other's prose. Watch whether the duplication recurs.
  - **Beta-reader cross-check ($0.09)**: its landing pick on the new guide = the engineered v.19 landing, quoted verbatim, with stronger intensity language than its production-66 report ("I felt recognized rather than instructed" vs "for a moment it felt like it mattered"). Feature fired AND the instrument detected it. Scores stayed flat (E8 C8 F9 W6 EI7) — re-confirming scores are deaf, prose is the readout.
  - **Human-mouth scene: inconclusive** — no new concrete use-scene appeared, but Ps 66's dossier appears to contain none to narrate (the feature is conditional on research content). Needs a psalm with known use-history for a real test.
  - **Sampler effects**: fresh wit in NEW molds ("This is liturgy quoting its own libretto"; "The musical rest is a runway"; "the psalm stages the maximalist gesture first, and lets the ethics catch up"; "a threat or a comfort depending entirely on whether you are a rebel or a sparrow"); zeugma glossed inline (RULE 3 visibly firing); no "One does not…". **Two phrase-level exemplar echoes**: (1) "You cannot see an answered prayer…" + v.16 "cannot be photographed… can only be *reported*" — exemplar #17's shape, but CONFOUNDED (that exemplar was mined from production 66 itself; the insight belongs to this psalm); (2) intro "no cosmic combat here, no equal rival" borrows #16's wording in service of a genuinely NEW observation (the enemies never receive a completed verb — no adversary finishes a verb in the whole psalm). Mitigation applied: **swapped exemplar #17 → the Ps 64 shark/Macheath line** — the photograph exemplar is topically about prayer, which recurs in most psalms, making it structurally the most parrot-prone of the six.
  - **Length**: verses −23% vs production (34.1KB vs 44.0KB). The cut fell almost entirely on literary echoes (≈10 → 5: Boito, Clytemnestra, McKay, Rachel Bluwstein, Lea Goldberg gone; Faiz Ahmad Faiz's *Subh-e-Azadi* and Nelly Sachs new). It thinned exactly the vv.11–15 comparison pile-up the beta reader flagged in production 66 — but also lost Rachel Bluwstein, production 66's affective highlight. Whether this is the texture rule working, the landing crowding out echoes, or run noise cannot be attributed from n=1. Watch length/echo-count on the next production psalm.
- **Beta-reader Q&A (author asked)**: it improves the writing only via the author (measurement-only by design — no revision loop); its per-run cost stays ~$0.08/psalm regardless of any prompt tightening, and any writer-prompt rewrites it motivates are ~free at run time.
- **State going forward**: the next production psalm runs with affective landing + human-mouth (363) + corrected distributional facts (364) + voice sampler (364 pt 2). Watch list: landing duplication across stages, exemplar echoes on non-66 psalms, echo-count/length drop.

**Part 3 (same day, author request): head-to-head OLD vs NEW pipeline on Psalm 68 (~$14.2 total)**

- **Design**: shared stages ran ONCE with current code (macro → 4-pass literary echoes → micro/research, 20:24–21:29, 36 verses, 386KB bundle — code for these stages unchanged between versions). OLD branch = git worktree at `6fd428f` (last pre-fable commit; the exact tree that produced Ps 66), seeded with the shared artifacts + echoes file, run with `--resume`; needed `.env` + `database/tanakh.db` copied in (untracked). Both branches ran their divergent halves in parallel (own sidecar → own writer → copy editor → citation check → DOCX; beta reader in NEW only). Costs: NEW full run $9.35 (incl. shared upstream), OLD branch $4.79, + $0.08 old-guide beta read. The archived `compare_writer.py` gotcha recurred in a new form: worktree needs untracked assets copied in; resume seeding works exactly as designed.
- **Deliverables**: `Documents/Psalm study guide/Psalm 68 (NEW pipeline).docx` + `Psalm 68 (OLD pipeline).docx` (from each branch's `psalm_068_commentary.docx`).
- **Findings (watch-list items from Part 2, now at n=2)**:
  - **Affective landing: FIRED, once, no duplication** (unlike the 66 A/B) — essay close: "If you have ever been the person without a place at anyone's table, this verse is doing something the storm cannot: it is turning the whole apparatus of cosmic power toward the one who has no one." Beta reader picked it verbatim: "The guide moved me here, and almost nowhere else — but once is enough to matter." OLD guide has no plain-landing equivalent (its most affective moment per its beta read: the Frances Harper reframe at v.32, analysis-embedded).
  - **Sampler echoes: ZERO on a non-66 psalm** — the anti-copy clause held; no "One does not…"; fresh wit in new molds ("The victory anthem ends by arming the congregation"; "Albright counted incipits; he missed the through-line"; "the size of a courtroom and a nursery"). Note: OLD guide independently wrote Albright "threw up his hands" — that idiom is native house style predating the sampler, but it is now ALSO in the prompt (exemplar #12), so it's double-primed; watch for over-use.
  - **Human-mouth: UNDER-FIRED (the one miss).** NEW renders Harper/Rastafari as reception analysis, and DROPPED the Huguenots-singing-at-Poitiers detail that the OLD writer used in its intro — scene-material was in the dossier and the feature didn't seize it. Neither guide narrates a full who/when/stakes scene. n=2 verdict on this feature: not yet observed firing; consider strengthening the #11 instruction or testing on a psalm with richer documented use-scenes.
  - **Distributional facts: visibly flowed through** — NEW sidecar makes exact-count claims ("occurs 2x in all Tanakh, both in this verse — a unique doubled form"); OLD sidecar argues from memory/tradition.
  - **Length**: NEW copy_edited 77.7KB vs OLD 85.9KB (−9.5% — within run noise; the 66 A/B's −23% did not recur).
  - **Beta scores**: OLD E8 C7 F9 W7 EI7 vs NEW E8 C7 F9 W7 **EI6** — identical except Emotional, where NEW scored LOWER despite its detected-and-praised landing. Final confirmation the score axis is unusable for deltas; the prose sections are the instrument.
  - **Both guides converge on the same thesis** (power redistributed downward; R. Yohanan's greatness/humility paradox; the עז arc) — the dossier drives the argument, the prompt drives the rendering. Both are strong; the differences are register-level, exactly where the features aim.
- **Cleanup pending author verdict**: worktree `../psalms_old_pipeline` retained for inspection (remove later with `git worktree remove ../psalms_old_pipeline --force`).

**Part 4 (session close, author-approved): three lessons-to-edits before finalizing the new pipeline**

1. **Landing dedup guard** (`master_editor.py`, One-affective-landing ¶, +~40 words): the writer is a SINGLE call producing essay+verses, so the Ps 66 duplication was an instruction gap, not architecture. Added: "One means one across the WHOLE guide: if the essay carries the landing, the corresponding verse's commentary may point at it in a single plain sentence with different imagery — never rebuild it."
2. **Human-mouth made a planning step** (`master_editor.py` items-of-interest #11, reworded): was passive ("when the research records…"), never fired in two live tests, and missed real material on Ps 68 (Huguenots/Poitiers in dossier, dropped). Now: "while planning, scan the liturgical and reception material for the single best documented scene… If one exists, narrate it… a passing clause ('the Huguenots sang it') is a missed scene, not a told one. If the research records none, skip without substitute."
3. **Beta reader tightened** (`beta_reader.py`, two edits): section 4 must end with a machine-readable `LANDING: found / near-miss / none` line ("found" reserved for genuinely moved; "interesting and well-made" = near-miss); Wit score redefined as DRY DEADPAN that carries the argument — warmth/eloquence/vivid images explicitly don't count (root cause of the failed wit known-contrast).

Writer prompt net across the whole session: 48,082 → 49,075 chars (+2.1%; sampler + dedup guard + #11 rewording). SI prompt inherits all edits (verified by import). Deliberately NOT changed: sampler set (2 clean live tests), distributional-facts tunables, anything length-related (variance is noise at n=2). Session total spend: ~$16.5 (meta-eval $0.76 + 66 A/B $1.56 + 68 head-to-head ~$14.2).

---

## Session 363 (2026-07-05): Engagement/insight upgrades — affective landing + human-mouth scenes (writer), computed distributional facts (sidecar), beta-reader agent, wit-exemplar mining

**Objective**: Follow-up to a quality review of the pipeline ("is the writing missing spark? are we fully exploiting LLMs for new insight? can guides be more engaging, insightful, moving?"). The author approved five items: (1) designate one affective landing per guide; (2) mine reception history for "the psalm in a human mouth"; (3) let the database do the counting the LLM does in its head; (4) a beta-reader evaluation (measurement, not another editor; <$0.30/psalm); (5) mine the most recent final outputs for wit exemplars. Explicitly REJECTED (author decision): the cross-psalm "insights ledger / book-ness" proposal — many readers read a single psalm's guide, not the collection, so guides must stay self-contained.

**1+2 — Writer prompt (`src/agents/master_editor.py`, `MASTER_WRITER_PROMPT_V4`, net +1,455 chars / +3.2%)**:
- **One affective landing** (new STYLISTIC GUIDANCE paragraph + one checklist line + CLOSING amendment): while planning, locate the psalm's emotional center of gravity; build ONE passage there where analysis stops carrying the sentences and the human point lands plainly — two or three sentences with no device named, no source cited, no cleverness — then return to work. RULE 7b still governs (no manufactured profundity); exactly one per guide ("spread it thinner and nothing lands"; checklist: "zero is a miss; two is a dilution"). The essay CLOSING now licenses the affective landing as the final takeaway where the material supports it (human recognition instead of scholarly point).
- **The Psalm in a Human Mouth** — items-of-interest #11 ("Historical & Cultural points of interest", a vague one-liner with typos) rewritten: when the research records a concrete scene of the psalm being *used* — a specific person/community praying, singing, quoting these words at a specific moment (deathbed, siege, Continental Congress, civil-rights march, German lied, R&B recording) — treat that scene as first-rank material, ahead of one more lexical parallel, and tell it AS a scene (who, when, what was at stake, the psalm's words quoted at the moment of use). Rationale: the liturgical/Deep-Research inputs already carry this material but it was being rendered as placement facts; narrated use is the most reliably moving material in the genre.
- Verified: SI prompt (`master_editor_si.py`) derives via `.replace` on the untouched "YOUR INPUTS" header, so both edits propagate; imports clean; all placeholders intact.

**3 — Computed distributional facts (`src/concordance/distributional_facts.py`, NEW, zero API cost)**: the sidecar's distributional sweep asked Opus to tabulate occurrences mentally — the one task where the LLM is weakest and the concordance table is exact. New deterministic module computes per psalm (consonantal level, read-only SQL over `tanakh.db`'s `concordance` table): (a) **rare forms** (≤5x in Tanakh, all other refs listed; "unique to this psalm" flagged); (b) **repeated forms** within the psalm with verse lists + Psalms/Tanakh counts (keyword/cluster candidates); (c) **first/last-verse shared forms** (computed inclusio candidates); (d) **rare adjacent word-pairs** (≤3x in Tanakh, other refs listed); (e) **divine-name tally** (YHWH vs Elohim forms by verse). Output is a compact markdown block (~3-6K chars, capped) with an honesty header: counts are exact for **forms**, not lemmas — "nowhere else" means unique consonantal string, verify against lexicon before claiming lexical hapax. Spliced into the Synthesis Scholar as a new input section `### COMPUTED DISTRIBUTIONAL FACTS` (`synthesis_discovery.py` gains a `computed_facts` param; the distributional-sweep bullet now says: start from this block, trust its counts over your memory, spend reasoning on which rows are load-bearing). Integration point: `MasterEditor.discover_cross_verse_observations` (covers both production runners). **Degrades gracefully**: returns "" when no populated tanakh.db exists (the cloud clone ships a stub — module was unit-tested against a synthetic DB exercising all five tables; NOT yet smoke-tested against the real local DB — do that next local run and eyeball the block for one psalm).

**4 — Beta Reader (`src/agents/beta_reader.py` + `scripts/run_beta_reader.py`, NEW; pipeline STEP 5d in both `run_enhanced_pipeline.py` and `run_si_pipeline.py`, ON by default, `--skip-beta-reader` / `--beta-model` flags)**: simulates the guide's target audience reading the FINISHED guide (copy_edited, fallback print_ready; methodological tail stripped) once, start to finish, and reports the reader **experience** in 8 fixed sections: reading experience narrative; engagement curve (LEANED IN / STEADY / SKIMMED per stretch); moments that landed (quoted, tagged AHA/WIT/FELT); the affective landing (did anything make you FEEL — "Nothing in this guide moved me" is explicitly licensed); sag points & template feel; confusion (only actual stumbles); 5 scores with calibration anchor ("competent but forgettable = 5-6"; parsed into `{dimension: int}` for future cross-psalm aggregation); verdict. **Measurement-only BY DESIGN**: proposes no edits, feeds no revision pass (revision loops flatten voice) — it exists to (a) tell the author whether goals 1-2 actually land and (b) surface systematic patterns (e.g. back-half sag) across psalms. Model: `claude-sonnet-4-6`, ~$0.08/psalm (~45K chars in / ~3K tokens out), non-fatal on failure. Output: `psalm_NNN_beta_read.md`.

**5 — Wit exemplars (`docs/prompts_reference/voice_exemplars.md`, NEW)**: mined every final guide reachable from the cloud session — Pss 58/59/60 production + all three Session-358 A/B rounds (12 documents, branch `claude/sweet-fermat-pje3t7`); Pss 61/62 (post-359 wit rule) exist only on the author's machine and should be added by hand. Yield: **10 Tier-1 sampler candidates** (each mapped to its RULE-13 move), e.g. "Psalm 58 carries, in its very first line, an instruction it spends the next eleven verses cheerfully ignoring"; "The oddly redundant 'in their mouth' — where else would teeth be?"; "Evil here is meticulous. It keeps good books."; "quietly files Saul's surveillance squad under the same heading as a global rebellion"; "A corpse instructs no one."; 6 Tier-2 voice/texture passages; and **anti-patterns**: the "One does not…" syntactic template recurs across independent runs (same mold Session 359 caught and deleted from the prompt — any future sampler must exclude it or the model re-anchors), the self-announcing pun ("war-song / war-*wound*"), cadence-exceeds-claim epigrams. The file is raw material for a possible future "voice sampler" prompt block (replace RULE-13 descriptive text, don't grow the prompt) — NOT wired into any prompt this session.

**Files created**: `src/concordance/distributional_facts.py`, `src/agents/beta_reader.py`, `scripts/run_beta_reader.py`, `docs/prompts_reference/voice_exemplars.md`. **Files modified**: `src/agents/master_editor.py` (prompt edits + distributional-facts splice in `discover_cross_verse_observations`), `src/agents/synthesis_discovery.py` (new input section + param), `scripts/run_enhanced_pipeline.py` + `scripts/run_si_pipeline.py` (STEP 5d + flags). All compile; unit tests passed (synthetic-DB distributional facts incl. degradation paths; beta-reader score parsing + file resolution; prompt formatting round-trips). Per-psalm cost delta: +~$0.08 (beta reader only; distributional facts are free).

**Next-session pointers**: (a) smoke-test `python -m src.concordance.distributional_facts 60` locally against the real tanakh.db (timing + eyeball the block); (b) run the beta reader retrospectively on already-published psalms to get a baseline score distribution before the affective-landing change ships output; (c) after Pss 61/62 passages are added, decide whether to wire the voice sampler into the writer prompt (as replacement, not growth); (d) the affective-landing + human-mouth edits are un-A/B'd — a writer-only rerun via `archive/development_scripts/compare_writer.py` on one psalm (~$1.3) would show whether they fire.

---

## Session 362 (2026-07-01): Sonnet 5 vs Sonnet 4.6 for the micro agent — investigated, live A/B on Ps 65, NOT adopted

**Objective**: Evaluate the cost (and, after a user concern, the quality) implications of moving the micro analyst (`src/agents/micro_analyst.py` — the pipeline's only Sonnet user; 2 LLM calls/psalm: Stage 1 discovery + Stage 2 research-request generation) from Sonnet 4.6 to the newly released Sonnet 5, assuming "high or greater" thinking.

**Pricing / API facts established**:
- Sonnet 5 = **$3/$15 per 1M standard**, but **$2/$10 intro through 2026-08-31**. Sonnet 4.6 = $3/$15.
- Sonnet 5's new tokenizer nominally emits ~30% more tokens for the same text, but this is an average — **empirically input was flat** (+0%) on Ps 65's Hebrew/Greek/structured-text prompt.
- **Two required migration breaks** (a bare model-string swap fails): (1) Stage 1's `thinking={"type":"enabled","budget_tokens":N}` (Session-294 "reserve 50% for JSON" safeguard) **400s on Sonnet 5** — must go `adaptive` + `output_config.effort`, with **no way to hard-cap thinking**; give extra `max_tokens` (used 128K) so thinking + JSON fit. (2) Stage 2 sends **no** `thinking` config → on 4.6 that means OFF, but on **Sonnet 5 omitting `thinking` defaults to adaptive-ON** (silent output-token cost) — must set `{"type":"disabled"}` explicitly.
- `effort` levels `low/medium/high/xhigh/max` are **coarse** — nothing between `xhigh` and `max`.

**A/B methodology**: Throwaway runner reused `output/psalm_65/psalm_065_macro.json` (only the micro stage differs), ran Stages 1–2 only (Stage 3 research assembly is not a Sonnet call — ~16 min + non-Sonnet cost, skipped), `commentary_mode="all"` to match the pipeline default, priced via a temporary `claude-sonnet-5` entry in `cost_tracker.py`. Baseline = the Sonnet 4.6 production run for Ps 65 (`psalm_065_cost.json` → `claude-sonnet-4-6`: 2 calls, 27,888 in / 45,758 out, **$0.770**).

**Results** (Ps 65 micro, cost intro / standard):
| | 4.6 (max, thinking capped 50%) | S5 `xhigh` | S5 `max` |
|---|--:|--:|--:|
| Output tokens | 45,758 | 27,753 (−39%) | 92,619 (+102%) |
| Cost | $0.770 | $0.333 / $0.500 (−57% / −35%) | $0.990 / $1.485 (+29% / +93%) |
| Lexical insights | 41 | 34 | 51 |
| Figurative / questions | 13 / 11 | – / 12 | 27 / 15 |
| Chars per insight | 510 | 288 | 269 |

- **`effort` is a 3.3× output-token lever** (mostly uncapped adaptive thinking): `xhigh` is cheaper but **genuinely thinner** than 4.6 (the user's concern); `max` restores/exceeds breadth (51 insights) but costs **more** than 4.6. **No setting is both cheaper and richer** — the session-start "Sonnet 5 is cheaper" thesis reverses at the density-preserving effort.

**Quality judgment** (manual, verses 2/4/10, S5 `max` vs 4.6): comparable; different profiles. Sonnet 5 **sharper on cross-verse connective insight** — the pipeline's highest-value axis — catching items 4.6 missed (v2 תְּהִלָּה/תְפִלָּה ה↔פ near-rhyme; v4→v7 גָּבְרוּ→גְּבוּרָה contrastive echo; v4 כפר-with-direct-object anomaly; v10 פֶּלֶג אֱלֹהִים superlative construction w/ Ps 80:11, 36:7). 4.6 **deeper per item** — more enumerated interpretive options (3 readings of דֻּמִיָּה vs 1), longer cross-ref chains (Ps 22/66/116). S5 = better *scout*, weaker *essayist*.

**Decision**: **NOT adopted.** No clean win. The `max` premium is tiny in absolute terms (+$0.22/psalm intro, +$0.71/psalm standard; ~$33–107 across all 150) and arguably feeds better raw material to the writer, but it is not the cost win that triggered the investigation. Untested levers for a future revisit: (a) a model-gated nudge to the shared `DISCOVERY_PASS_PROMPT` density block (Sonnet 5 follows length instructions literally, defaults terse) to get 4.6-level depth at `xhigh` cost; (b) full-pipeline DOCX diff + blind position-debiased judge (`evaluate_novelty_ab.py` pattern) instead of a manual read.

**Files**: `docs/plans/SONNET5_MICRO_AB_FINDINGS.md` created (full data + reproduction notes; pointer added to CLAUDE.md Reference Docs). **All code reverted from HEAD** — `src/agents/micro_analyst.py` and `src/utils/cost_tracker.py` byte-identical to session start (`MicroAnalystV2.DEFAULT_MODEL` still `claude-sonnet-4-6`); throwaway runner `archive/development_scripts/compare_micro_sonnet5.py` and A/B artifacts `output/psalm_65/_micro_compare_sonnet5/` removed. **No production code changed.**

**Reproduction gotcha**: `MicroAnalystV2` default `db_path="data/tanakh.db"` is wrong for standalone use — the populated DB is `database/tanakh.db` (87 MB). Passing the wrong path silently auto-creates an empty DB → "Psalm N not found."

---

## Session 361 (2026-06-28): Shimush Tehillim integration — systematic practical-Kabbalah coverage in liturgical section

**Objective**: Make Shimush Tehillim (שימוש תהלים) a standard part of the pipeline so every psalm's deep research covers its prescribed practical-Kabbalistic use and the Master Writer incorporates this into the liturgical section with speculation on why the psalm was selected for that purpose.

**Problems Identified**:
- Shimush Tehillim content was occasionally surfaced by Gemini Deep Research and incorporated beautifully by the Master Writer, but this was accidental — the deep research prompt didn't name the source, the writer didn't know the category existed, and zero of the 55 existing deep research files contained Shimush Tehillim content.

**Solutions Implemented**:
1. **Deep research prompt** (`docs/prompts_reference/deep_research_prompt.md`): Added ~22 words explicitly naming Shimush Tehillim in the "ritual and liturgical use" clause, asking what purpose the tradition assigns and why the psalm was selected. Zero cost impact (manual Gemini Deep Research mode).
2. **Master Writer prompt** (`src/agents/master_editor.py`, Stage 2 "Modern Jewish Liturgical Use"): Added 1 bullet (~55 words) instructing the writer to create a `#### Practical Kabbalah` subsection when Shimush Tehillim content is present in the research bundle. States the prescribed use, then speculates on WHY the psalm was selected — "what in its language, imagery, or traditional, creative or midrashic reading makes the association intelligible." Subsection omitted entirely when no content exists. Cost: ~$0.00075/psalm.
3. **Deep research README** (`data/deep_research/README.md`): Removed stale inline prompt copy (was divergent from the canonical `docs/prompts_reference/deep_research_prompt.md`), replaced with a pointer to the canonical file. Eliminates confusion from having two prompt versions.

**Design Decisions**:
- Shimush Tehillim placed within the existing "Modern Jewish Liturgical Use" section (not a new top-level section) because it's ritual use broadly and avoids structural changes to the DOCX output.
- Gets its own `#### Practical Kabbalah` subsection heading (not woven into prose) per user preference, but only when content exists.
- Tone left to writer's judgment — "speculate concisely on why" without prescribing a register. The writer has already handled this well when it discovered the material organically.
- Existing 55 deep research files left as-is — Shimush coverage will appear incrementally on future deep research runs.

**Files Modified**:
- `docs/prompts_reference/deep_research_prompt.md` — Added Shimush Tehillim to research areas (+22 words)
- `src/agents/master_editor.py` — Added Practical Kabbalah subsection guidance to Stage 2 (+1 bullet, ~55 words)
- `data/deep_research/README.md` — Removed stale inline prompt, pointed to canonical prompt file

**Files NOT Modified** (by design):
- No changes to Liturgical Librarian, macro/micro analysts, copy editor, synthesis writer, or DOCX generator
- No new agents, pipeline steps, scripts, or databases created

---

## Session 360 (2026-06-23): Pipeline cost-reduction review → "A1" dossier prompt-cache designed, cache-TTL blocker found, keepalive fix designed, SHELVED + documented

**Objective**: Review the production pipeline for ways to cut per-psalm cost without sacrificing quality (situations where a model generates output we don't use, or more input than we need to pay for); deliver a menu of options with savings and tradeoffs. User then picked "A1" (dossier prompt-caching) to implement.

**Findings (cost review, grounded in 3 recent cost JSONs — Pss 62/63/64)**:
- Per-psalm ~$6. Model split: **Opus 4.8 ~$2.61** (Macro + Synthesis Discovery + Master Writer, 3 calls), **GPT-5.4 ~$2.16** (Literary Echoes passes 3&4 + Copy Editor), **Sonnet 4.6 ~$0.64** (Micro), **Gemini 3.1 Pro ~$0.41** (Lit Echoes passes 1&2, thinking ≈ $0.3 of it), **GPT-5.1 ~$0.16** (citation false-positive filter).
- **Prime waste**: Synthesis Discovery and Master Writer each separately ingest the SAME ~130–180k-token dossier (psalm + macro + micro + ~215KB research bundle + phonetics + framework), and **prompt caching is entirely unused** (`cache_read_tokens`/`cache_write_tokens` = 0 in every cost file).
- Supporting facts: the `ResearchTrimmer` is a **no-op** (400k-char cap never trips on ~215k bundles → `research_v2.md` == `research_trimmed.md` byte-for-byte); the phonetic analyst is **algorithmic** (no API cost); insights/questions already skipped by default.
- Delivered a tiered menu: **A1** dossier caching (~$0.30–0.45); **A2** citation filter GPT-5.1→Haiku (~$0.05–0.15, ~16× cheaper, near-zero risk); **A3** reuse lit-echoes/synthesis on reruns (~$1.8/iteration); **B1** make trimmer bind / selective commentary; **B2** copy-editor 5.4→5.1; **B3** Gemini thinking-budget trim; **C1** Synthesis Discovery skip/downsize (~$1.0–1.3, measured-quality tradeoff).

**Problems Identified**:
- **A1 is EV-negative naively.** Anthropic prompt caching is prefix-based with a **300s (5-min) default TTL**; the cache is written at the *start* of Synthesis Discovery and read when the Master Writer *starts*, but the Writer only begins after Synthesis fully completes. Measured Synthesis durations (logs, last 8 production runs Pss 58–64) are **226–466s, with the current-prompt runs 61–64 consistently 303–330s — past the 300s TTL** → cache expires before the Writer reads it → Writer re-pays full price AND the 0.25× write premium is wasted (≈ break-even to −$0.16/psalm). 1-hour TTL also loses (2.0× write premium for a single read).

**Solutions Designed (NOT implemented — shelved by user)**:
1. **Keepalive fix (user's idea, validated against cache semantics)**: a cache *read* refreshes the TTL, so a cheap `max_tokens=1` "keepalive" ping of the dossier prefix, fired on a background thread *during* Synthesis (first ping ~120s in to avoid a double-write race, then ~every 250s), keeps the cache alive until the Writer reads it. Three calls (Synthesis = write, ping = read, Writer = read) share one byte-identical cached dossier block. Net **~$0.30–0.45/psalm**, reliable across 250–466s Synthesis durations.
2. **Shelved** over two user concerns, both documented: (a) prefix caching forces the dossier to LEAD the Master Writer prompt (a reorder of the heavily-tuned `MASTER_WRITER_PROMPT_V4` → small but real voice risk, would need a one-psalm A/B gate); (b) **model-swap fragility** — Anthropic caching only works when Synthesis and Writer run on the *same Claude model*; a future GPT writer (e.g. GPT-5.6) kills the mechanism entirely and leaves the reorder as dead weight. Recommended guard if revived: enable only when `sd_model == writer_model and is-Claude`, else fall back to today's path.

**Files Modified** (documentation only — no code touched):
- `docs/plans/DOSSIER_CACHE_KEEPALIVE_PLAN.md` — **NEW**: self-contained shelved plan (goal, the TTL blocker with measured durations, the keepalive fix + economics, implementation shape, validation gate, both shelving concerns, context snapshot).
- `CLAUDE.md` — session 359→360 + date; new Recent-Work entry at top (dropped Session 355); added a pointer to the plan doc in the "Reference Docs" list so it surfaces in the always-loaded index.
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — this entry.

---

## Session 359 (2026-06-21): Master-editor voice — grammar-term glossing + gentle scholarly wit + texture variation; Amichai poem banned from literary echoes; live writer A/B on Pss 61–62

**Objective**: The two most recent published commentaries (Pss 61, 62) were excellent but the user flagged four issues: (1) they lean on grammar/rhetoric terms an average adult wouldn't know or remember from college English (e.g. Ps 62 "this single **vocative**"; Ps 61 "the **asyndeton** enacts what it means") without teaching them; (2) the prompt's wit guidance illustrated its target with a Ps 52 example ("one does not easily worship in the mode of X") that the writer then **reused nearly verbatim across psalms** — and even so the recent outputs had no wit at all; (3) the prose reads uniformly section-to-section and psalm-to-psalm; (4) Amichai's *God Has Pity on Kindergarten Children* is overused and keeps getting selected. **Hard constraint from the user**: do NOT increase the net length of the master-editor prompt (long prompts → inferior output).

**Changes — `src/agents/master_editor.py` (`MASTER_WRITER_PROMPT_V4`)** — net **+741 chars / +119 words after the first round, +1.2 KB / +1.7%** after the second wit round, offsetting additions against deletions/compressions throughout:
- **RULE 3** "DEFINE EVERY TECHNICAL TERM" → "**DEFINE — AND ILLUSTRATE** EVERY TECHNICAL TERM": explicitly names the ordinary-looking grammar/rhetoric terms readers half-recall (vocative, asyndeton, apposition, ellipsis, anaphora, litotes, hendiadys, zeugma) — not just Hebrew/scholarly labels — and requires a plain-language gloss *in the same breath* ("the single vocative — David stops talking *about* God and turns to address Him directly"). Reinforced by appending a grammar-gloss clause to the existing DINNER-PARTY REGISTER checklist line (no new bullet).
- **RULE 13 (wit)** reworked to the user's supplied register ("gentle erudite irreverence" of Johnson/Gibbon/Housman/Lewis) across two rounds. Round 1 added a "wit must grow out of THIS psalm; never carry a frame psalm-to-psalm" rule; the user then had me **delete it** (the writer has no cross-psalm memory, so it's not actionable, and it re-quoted the banned phrase). Final RULE 13: opening states the core mechanic (flat serious register while content does something quietly absurd; always underplays; never winks/telegraphs) + **three transferable moves** (punch inward at the scholar's own guild, not at the text; one homely concrete word over elaboration — Housman's "dog hunting for fleas," Keynes's "defunct economist"; must carry the argument). The over-copied **Ps 52 gold example deleted**; **the word "joke" purged from the entire prompt** (4 occurrences → "witticism"/"quip"/"the deadpan accuracy is what makes it land"); frequency loosened from "one or two per essay" to "a few genuine moments… wherever the material itself turns dry-funny," guardrails (never forced, never two per paragraph, no stand-up voice, no exclamation-point jokes) kept.
- **STYLISTIC GUIDANCE** gains a compact "**Vary your texture**" paragraph: vary sentence length/shape and explanation mode (a blunt sentence after a winding one, a question where you'd assert, a concrete scene instead of another abstract gloss), don't let every verse paragraph run one template — but **every verse section still opens with the verse's full Hebrew text** (per the user's explicit requirement), only *what follows* varies; never at the cost of clarity.
- **Token offsets** (to honor the no-growth constraint): deleted the redundant CROSS-CULTURAL ECHOES "BASICS" checklist line (subsumed by the CONTEXT line), compressed the CONTEXT / NO-FALSE-PROFUNDITY / PHRASE-COVERAGE checklist restatements, and trimmed a florid sentence in the RULE 13 preamble. Verified after every round: prompt still `.format()`s with all 9 named placeholders intact and the file parses (`ast.parse`).

**Changes — literary echoes** (`docs/prompts_reference/literary echoes pass 1 - tier override.txt`, `…pass 2 - tier override.txt`): **work-level ban** on Yehuda Amichai's *God Has Pity on Kindergarten Children* — added to the main FULLY-BANNED statement in both passes and to every checklist that lists banned authors. Amichai himself **remains an Earned-Canonical-Slot author** for his other poems; only this single poem is off-limits. The ban acts at literary-echoes generation only.

**Live writer-only A/B (user-requested, paid)**: re-ran ONLY the master-editor stage for Pss 62 then 61 on byte-identical existing upstream dossiers (macro/micro/research_v2/synthesis_discovery sidecar), `claude-opus-4-8`, via throwaway `compare_writer.py` (archived to `archive/development_scripts/`). New writer output written to gitignored `output/psalm_6X/_writer_compare_new/`; compared against the pristine `*_edited_*_pre_copy_edit.md`. Cost ~$1.34 (Ps 62) + ~$1.22 (Ps 61). Confirmed the live prompt carried all edits and zero "joke"/old-frame.
- **Goal 1 (glossing)**: Ps 62 "vocative" sentence now leads with the plain meaning ("the poet turns and speaks *to* Him… this single moment of **direct address**") and demotes the term to a tag; "hapax" now glossed inline ("a hapax — it occurs nowhere else"); Ps 61 essay renders יוֹם יוֹם in pure plain English ("no conjunction, no preposition, the bare daily beat") and reserves "asyndetic"+gloss for the detailed verse note. **Residual**: "vocative" still appears unglossed in quick literary-echo asides (Ps 61, 2×) — the rule is a reliable nudge, not a guarantee.
- **Goal 3 (wit)**: real, dry, unforced wit appeared where the old had none — "Rank does not add a single gram," "a fact worth stating plainly rather than padding" (self-implicating/guild-aware), "the lexicons throw up their hands ('text dubious,' says BDB)," "Sanctuary-access is the estate God deeds to the landless," closing "the word for it is *tomorrow, and the day after that*." No stand-up voice, no exclamation jokes.
- **Goal 4 (variation)**: distinct intro architectures across the two psalms; varied section heads and imperatives ("Listen to the opening," "Notice the sound"); blunt fragments against long sentences; added an O'Jays "Back Stabbers" (1972 soul) echo on Ps 62 v5 and a Badr Shakir al-Sayyab (Arabic) echo on Ps 61 vv.2–3 for register diversity. Length is run-to-run **noise** (Ps 62 −10% words, Ps 61 +13%) — not a prompt effect.
- **Amichai ban — expected non-effect in this test**: the new Ps 61 still quoted the banned poem (3×) because it is already embedded in the existing `research_v2.md`; the writer-prompt edits cannot remove what is baked into its inputs. To actually purge it for a psalm: regenerate literary echoes (`run_literary_echoes.py 61`) → re-assemble research → re-run the writer.

**Follow-on — copy-editor backstop (`src/agents/copy_editor.py`)**: the writer-only A/B showed RULE 3 is a strong nudge but leaks bare terms in quick asides ("vocative" 2× in Ps 61), so glossing was made a **two-pass guarantee** rather than a single-pass rule. Added a new, independent **category 10 (UNEXPLAINED TECHNICAL TERMS)** to the copy-editor taxonomy: an undefined grammar/rhetoric/literary term (vocative, asyndeton, polysyndeton, apposition, ellipsis, anaphora, epistrophe, litotes, hendiadys, zeugma, deixis, parataxis, enjambment, …) must, on first use, be (a) glossed inline in plain words (preferred light fix) or (b) replaced with the plain description and the label dropped. Guardrails: keep the surrounding insight (never just delete it), don't double-gloss (skip if glossed nearby or explained earlier in the same psalm — consistent with the existing "preserve definitions" rule), Hebrew stem names stay governed by category 8. Made "adding a brief gloss is a sanctioned exception to 'do not add material'" explicit in two places so the new rule doesn't fight the copy editor's minimal-intervention stance. Bookkeeping updated so `[10]`-tagged edits are tallied/reported (docstring 9→10-category; `_count_changes` range 1→1-10; `_print_summary` label added). Verified: file parses; the change-counter handles a `[10]` tag.

**Files modified**: `src/agents/master_editor.py`; `src/agents/copy_editor.py`; `docs/prompts_reference/literary echoes pass 1 - tier override.txt`; `docs/prompts_reference/literary echoes pass 2 - tier override.txt`. **Archived** (reusable): `archive/development_scripts/compare_writer.py` (writer-only A/B runner: `python … compare_writer.py <psalm>`). No production scripts created/changed. Comparison outputs left in gitignored `output/psalm_6X/_writer_compare_new/` for review.

**Lessons recorded**: (1) a writer-only A/B isolates writer-prompt changes but cannot reflect upstream prompt changes (literary-echoes bans, etc.) — the research bundle is already fixed; (2) prompt rules that presuppose memory the model doesn't have ("never reuse across psalms") are not actionable — target the lever (prefer psalm-specific over portable) instead; (3) re-quoting a banned phrase even as a negative example risks latch-on and wastes tokens — delete it; (4) glossing rules nudge strongly on flagged/headline cases but leak on quick asides — expect ~90%, not 100%, from a single pass; (5) for a leak-prone style rule, enforce it in two independent passes — the writer (RULE 3, first line) plus the copy editor (category 10, backstop) — rather than over-tightening one prompt.

---

## Session 358 (2026-06-10): Pipeline-wide novelty review → 3-round A/B → adoption (R2-R6 + sidecar v2.1 + baseline writer); LLM-judge position bias discovered

**Objective**: Per the Session-357 handoff brief (`docs/plans/NEXT_SESSION_PROMPT_pipeline_novelty_review.md`), walk the entire pipeline end to end and identify modifications that would increase **novel AND convincing** insights in the final published output without increasing per-psalm cost. Deliverable only — no production code or prompts changed.

**Deliverable**: `docs/plans/PIPELINE_NOVELTY_REVIEW_FINDINGS.md` — stage-by-stage create/drop audit, verdicts on the brief's 7 hypotheses, 9 ranked recommendations (each with file:line evidence, SAVES/NEUTRAL/COSTS label, expected novelty-vs-convincingness effect, confidence, and a cheap test), and a recommended first move (one local A/B round, ~$16–22).

**Key findings** (all from code/prompt reading; cloud clone had no dossiers/DBs/DOCX):
1. **Master Writer is coverage-driven with no selection mandate** (hypothesis 1 CONFIRMED). `MASTER_WRITER_PROMPT_V4` enforces ~6 completeness mandates (cover ALL verses; per-verse phrase coverage "read this twice"; "EVERY specific liturgical reference"; per-verse figurative validation) but contains zero machinery to first rank the dossier's best finds and guarantee they get developed. The sidecar splice is deliberately passive ("use where they fit"). → R1 (rank 1): add a reasoning-phase "GOLD INVENTORY" step mirroring the Synthesis Scholar's surprise inventory; hook + closing "ONE thing" must come from it. NEUTRAL.
2. **Copy Editor has no flagged-conjecture concept and contradicts the writer's echo mandate** (hypothesis 2 half-confirmed). S357 licensed CONJECTURE-flagged claims end-to-end, but `copy_editor.py`'s categories 9(b)/(c) can read a hedged abductive claim as a non-sequitur to "fix," and category 6 calls the writer's *instructed* contrast-unfolding pattern ("but where X does Y, the psalmist does Z") "likely obscuring." Scripture Verifier is healthy — explicitly false-positive-aware (hypothesis killed for that stage). → R2 (rank 2): conjecture-protection + category-6 amendment, prompt-only. NEUTRAL.
3. **Deterministic plumbing drops paid-for gold** (hypothesis 4 confirmed, three instances): macro's `poetic_devices` + `working_notes` reach NO downstream agent (`_format_analysis_for_prompt` emits only thesis/genre/context/structure/questions; only consumer of devices is the retired synthesis_writer); macro's research questions steer no retrieval (`RESEARCH_REQUEST_PROMPT` receives only micro Stage-1 discoveries); the concordance renders a purpose-blind seeded-random 10-hit sample that can exclude the very intertext micro's `purpose` field named (e.g. "Cain's נוד, Gen 4:16"). → R3/R5/R6, all NEUTRAL.
4. **Trimmer kills bridging material first** (hypothesis 3 confirmed in design, frequency unmeasured): Related Psalms (statistical intertexts) is the first full-section sacrifice; figurative ratio-trim keeps Psalms-internal instances and drops cross-book (reaching-outward) ones, ignoring micro's `priority_ranking`. Untouched boilerplate (Sacks preamble, Related-Psalms instructional preamble, commentator-roster headers) rides every bundle. → R7: strip boilerplate first (SAVES), reorder sacrifices, priority-aware figurative trim; measure >350K trigger frequency locally first.
5. **Liturgical Librarian summaries are purely descriptive** (WHERE/WHEN/HOW) — never flag a *surprising* placement, though placement anomalies are exactly where the published gems came from. → R4: one-sentence "FLAG THE NON-OBVIOUS" requirement, same call. NEUTRAL.
6. Hypotheses 5/6 (reallocation, routing): mostly already done (insights/questions off since S280; synthesis_writer retired; no compelling model swaps — echoes Pass 3/4 GPT-5.4 was forced by tested GPT-5.1 failures). Remaining SAVES: literary-echoes regenerates (~$0.94) on every non-resume run even when the file exists (`skip_if_exists=False` — author decision needed), vestigial KEY-INSIGHTS scaffolding when insights are skipped. Hypothesis 7 (phonetics): mostly resolved by S357; residual gap = Copy Editor adjudicates sound claims with no transcription data (R9, ~$0.01/psalm, justifies itself).

**Cost baseline assembled** (from S339–352 logs): macro $0.36, echoes $0.94, sidecar ~$1.9, writer ~$3.2, copy editor ~$0.5, citation filter ~$0.04; Ps 59 full run $6.81.

**Recommended first move**: one local A/B round — B-arm = R1 writer prompt (+R5 macro enrichment) vs. current, byte-identical dossiers via the S357 harness pattern, Pss 67/60 + one never-run control (~$13–19); R2 copy-editor prompt diffed on both arms' outputs (~$3); blind judging via adapted `judge_synthesis_ab.py` rubric. R3/R4/R6/R7 are independently testable for ~zero LLM cost.

**Part 2 (same session, user-approved): A/B implementation.** Findings doc + a new **`scripts/evaluate_novelty_ab.py`** (blind full-commentary judge + deterministic diff; OLD arm falls back to the published DOCX) committed to **`main`**. On branch **`claude/sweet-fermat-pje3t7`** only: implemented **R1–R6** — R1 GOLD-INVENTORY mandate in `MASTER_WRITER_PROMPT_V4` (+checklist line; splice block now frames sidecar observations as gold-inventory candidates; SI splice gains the missing S357 CONJECTURE sentence), R2 copy-editor flagged-conjecture protection + category-6 contrast rewrite, R3 purpose-aware concordance pinning (`_sample_for_display` pins purpose-named refs, `†`-marked), R4 "FLAG THE NON-OBVIOUS PLACEMENT" in all four liturgical summary prompts (4→4-7 sentences; QC accepts ≤7), R5 macro `poetic_devices`+`working_notes` passed through `_format_analysis_for_prompt` to writer+sidecar, R6 macro research questions injected into micro Stage-2 within existing quotas. Plus **`scripts/run_novelty_ab.py`** (re-runs Pss 58/59/60 through the unchanged production harness into `output/ab_novelty/psalm_N`, macro held constant from baseline, echoes file reused) and **`docs/plans/NOVELTY_AB_TEST_RUNBOOK.md`** (commands, design rationale, caveats — incl. that the published 58/59 baselines predate sidecar v2, with an optional main-arm control procedure). Verified: all files compile; R3 pinning unit-tested (extracts "Gen 4:16"-style refs, pins matching results, no-pin path unchanged); R1/R5/R2 asserted on the assembled prompts via stubbed-SDK import; question-strip `.replace()` anchors confirmed intact; runner dry-run OK. **To run locally**: `python scripts/run_novelty_ab.py 58 59 60` (~$17) then `python scripts/evaluate_novelty_ab.py 58 59 60` (~$3).

**Part 3 (same session): three A/B rounds, the position-bias discovery, and adoption.**

- **Round 1** (full R1–R6 chain on Pss 58/59/60 vs. published baselines, judged blind): OLD won 3–0 (best-5 margins −1.0/−1.0/−0.2). Forensics: every R fired (R3 `†` pins fed sidecar anchors; the R4 "not self-evident" flag on Perek Shirah produced the test's best single insight — the snail-hapax explanation); but in all three new arms the essay's spine was the sidecar's GOVERNING OBSERVATION adopted uncritically, and every overreach complaint traced to it — Ps 59's "the phonetics confirm" was inherited **verbatim** from the sidecar's governing claim (the splice's "keep its phrasing strength as you find it" locked the overclaim in); Ps 60's bow-genre hedge hardened into fact by the close.
- **Round 2** (writer-empowerment patch: re-rank/adapt/ignore + one-way calibration; copy-editor hedge-hardening check; writer-only rerun ~$3.7/psalm via new `--reuse-synthesis-discovery` flag): OLD won 3–0 again; the writer still anchored on the governing pick; **R1 falsified across two variants**. Free judge-noise measurement: the byte-identical OLD text's scores moved up to ±1.0 best-5 / ±4 gold between rounds.
- **Round 3** (user-approved redesign): **R1 fully reverted** (writer prompt byte-identical to baseline; thesis selection entirely the writer's call) + **sidecar v2.1** — (a) flat UNRANKED output ordered by primary verse, no GOVERNING/CORE/ADDITIONAL tiers ("selecting and weighting is the Master Writer's job"; the agent demonstrably ranks badly — it had found the judges' favorite ־מוֹ-badge observation in round 1 and tiered it ADDITIONAL); (b) additive DISTRIBUTIONAL sweep — tabulate psalm-suggested axes incl. CONSPICUOUS ABSENCES, explicitly a generator not a gate (qualitative TYPE P patterns exempt, per author's anti-overfitting concern); honesty filters untouched; extraction markers unchanged. Result: Ps 58 became a statistical tie with the new arm owning the strongest single insight in either text (the withheld-"I" / "lawsuit with no plaintiff," a NOV-5 absence-sweep product); 59/60 narrow OLD wins; overreach gap eliminated; spines moved off the strained picks.
- **Position-bias control (THE methodological finding)**: re-judging the identical round-3 files with presentation order reversed flipped all three verdicts — **the judge picked the second-presented commentary in 12 of 12 judgments across all rounds** (a fixed-seed shuffle had presented new-first every time). All single-order verdicts were dominated by position bias (~+1–2 best-5 points). **Position-debiased round 3 (mean of both orders): new +1.0 (Ps 58), tie (Ps 59), new +0.4 (Ps 60)** — parity-to-ahead, with the new configuration's consistent edge on bridging/reaching-outward gold (the axis the author's brief prioritized). Rounds 1–2's "losses" (old in the favored position all nine times) were likely near-ties; their content-level diagnoses remain valid.
- **Tooling**: `evaluate_novelty_ab.py --order both` is now the default — each psalm judged twice (old-first + new-first), report carries both passes plus a position-debiased synthesis (averaged metrics, per-order winners, AGREE/SPLIT flag, winner at ≥0.3 debiased best-5 margin else TIE). Single-order modes retained for cheap looks only.
- **ADOPTED TO MAIN** (user decision): R2 (copy-editor conjecture protection + category-6 contrast fix + hedge-hardening check), R3 (purpose-aware concordance pinning), R4 (liturgical non-obvious-placement flag), R5 (macro devices/working-notes pass-through), R6 (macro questions → micro Stage-2), sidecar v2.1, SI-splice conjecture drift fix, `--reuse-synthesis-discovery` pipeline flag, and both A/B tools (`run_novelty_ab.py`, `evaluate_novelty_ab.py`). **R1 reverted** (Master Writer prompt = pre-session baseline). Per-psalm cost unchanged. The A/B artifacts (rounds 1–3 outputs, judge reports) remain tracked on branch `claude/sweet-fermat-pje3t7` only; main's merge excludes `output/`.

**Files Modified** (net, as merged to main):
- `src/agents/synthesis_discovery.py` — v2.1 prompt: flat untiered output; distributional/absence sweep
- `src/agents/copy_editor.py` — flagged-conjecture protection; category-6 contrast rewrite; hedge-hardening pass
- `src/agents/research_assembler.py` — purpose-aware concordance display pinning (`†` + legend)
- `src/agents/liturgical_librarian.py` — "flag the non-obvious placement" in all four summary prompts
- `src/agents/micro_analyst.py` — macro research questions injected into Stage-2 request generation
- `src/agents/master_editor.py` — R5 macro `poetic_devices`/`working_notes` pass-through ONLY (writer prompt = baseline)
- `src/agents/master_editor_si.py` — SI splice gains the S357 CONJECTURE sentence (drift fix)
- `scripts/run_enhanced_pipeline.py` — `--reuse-synthesis-discovery` flag
- `scripts/run_novelty_ab.py` (new) — isolated-arm A/B pipeline runner (`--reuse-upstream`, `--regen-synthesis`)
- `scripts/evaluate_novelty_ab.py` (new) — position-debiased blind full-commentary judge (`--order both` default)
- `docs/plans/PIPELINE_NOVELTY_REVIEW_FINDINGS.md`, `docs/plans/NOVELTY_AB_TEST_RUNBOOK.md` (new) — diagnosis; full experimental record

**Lessons recorded for future sessions**: (1) single-order LLM-judge verdicts are unreliable — always judge both presentation orders and read sign-consistency, not margins (judge noise on identical text ≈ ±1.0 best-5, ±4 gold); (2) prompt-mandated selection ("gold inventory") underperformed the writer's native judgment two rounds running — prefer removing bad signals (tiers) over adding instructions; (3) salience labels from advisory agents are obeyed even when told otherwise — if an upstream agent ranks badly, strip the ranking rather than coach the consumer; (4) a fresh sidecar draw is stochastic (the ־מוֹ badge appeared in round 1, vanished in round 3) while a published baseline is a best-of-draw — single-draw-vs-fixed-text contests understate the live configuration.

---

## Session 357 (2026-06-10): Synthesis-discovery agent → v2 "Synthesis Scholar" (abductive cross-source synthesis), validated by blind A/B

**Objective**: Scrutinize whether the synthesis-discovery sidecar can produce deep, novel "aha" insights — the user's two Ps 67 exemplars: (1) the Priestly Blessing's third line (יִשָּׂא ה' פָּנָיו) is absent from the psalm's adaptation, perhaps because נשׂיאת פנים = favoritism clashes with a universalist psalm; (2) the psalm's Omer recitation is overdetermined (49 words AND a harvest ending) — and, if not, redesign it to do "original synthesis scholarship."

**Problems Identified**:
- The v1 prompt was **pattern-only**: its single organizing question ("what becomes visible holding ≥2 verses together") and its brainstorm menu were entirely text-internal. Both exemplar insights are **abductive explanations** (anomaly → best explanation; known facts whose *linkage* is new), often joining facts from different dossier sections plus a connecting concept from general scholarship — a class the prompt never requested.
- The **novelty filter tested constituents, not linkages**: any candidate containing a famous fact (e.g., "49 words = Omer") was cut, even when the novel part was the connection between famous facts.
- **Filter (g) banned the interpretive leap outright** ("perhaps the poet dropped X because of Y"), the exact move the deepest insights require.
- Empirical check of published DOCX output (Pss 67/60/49, extracted from `Documents/Psalm study guide/`): the reaching-outward insights in production came from the Liturgical Librarian, Literary Echoes, and Deep Research, woven by the Master Writer — Ps 67 (the richest example) had run with the sidecar **OFF** entirely, and its favoritism insight came from the user's Special Instruction file. The v1 sidecar was marginal.
- Pipeline underuses **phonetic transcriptions as explanations for lexical choice** (rhyme/near-rhyme, alliteration, sound enacting sense) — user note, folded into the redesign.

**Solutions Implemented**:
1. **v2 "Synthesis Scholar" prompt** (design doc `docs/plans/SYNTHESIS_SCHOLAR_PROMPT_V2_DRAFT.md`, now marked ADOPTED): two observation species — TYPE P (cross-verse patterns, v1's scope, kept) and TYPE C (cross-source connections); generation reworked to surprise inventory → per-source synthesis substrate → deliberate collision pass (incl. a sound-as-motive sweep over the phonetic transcriptions); novelty tested on the **linkage**, with explicit instruction that famous constituents don't disqualify; conjecture **licensed** if flagged CONJECTURE and explanatory (filter (g) rewritten from "ban the leap" to "ban the unmarked leap"); new aha/boredom audit (surprise / explanatory economy / hindsight-inevitability); output adds Type / Confidence (ESTABLISHED|PROBABLE|CONJECTURE) / Anchors-with-footing / Payoff fields. Evidence-honesty failure modes (a)-(j) kept intact; anchors must sit in dossier/text, connectors from training only at stake-it-in-print confidence. Extraction markers and placeholders unchanged → no downstream code changes needed.
2. **A/B harness**: `scripts/run_synthesis_ab.py` runs v1 and v2 over byte-identical Step-3.5 inputs (reuses `MasterEditorSI` loaders, `research_trimmer.trim_bundle(350000)`, `RAGManager`, and the agent's `_stream_call`), with an up-front Special-Instruction contamination scan (code audit confirmed the SI never reaches the synthesizer — it's passed only to the Master Writer — so the only leak vector is dossier data; Ps 67 scan: favoritism interpretation NOT in dossier, omission not even mentioned → canary fully valid; the scan's verdict line was a false positive on generic "particularism" vocabulary). `scripts/synthesis_ab_prompts.py` preserves the as-tested v2 verbatim. `scripts/judge_synthesis_ab.py` adds a blind LLM judge (shuffled Set A/B, per-observation rubric: linkage novelty / aha / economy / groundedness, INTERNAL-vs-BRIDGING + KEEP/CUT tags, canary checks, best-3-mean comparison) — built but not needed this session.
3. **A/B results** (user ran locally on Pss 67/60/49, both arms `claude-opus-4-8`, ~$12; results reviewed qualitatively file-by-file): **v2 decisively better.** It retained v1-grade pattern quality where the arms overlapped (Ps 49 פדה/לקח hinge, Ps 60 Edom-in-three-registers, צ-ר knot ≈ equal) and added genuine TYPE C finds v1 structurally cannot make: Ps 49 Korahites-from-Sheol ↔ house-of-mourning custom (explicitly framed as a second, psalm-specific support — the user's overdetermination move, unprompted); Ps 49 Shekalim ↔ כֹּפֶר נֶפֶשׁ of Ex 30:12 verbatim-denied in v.8; Ps 60 post-Amidah seal-verse custom as a reception-historical vote for the Qere וַעֲנֵנִי; Ps 60 Shushan-Purim overdetermined (title שׁוּשַׁן + body עִיר מָצוֹר); Ps 67 psalm-reinserted-into-Birkat-Kohanim; plus an independent fact-check catching the dossier's "sevenfold Elohim" claim (recount = 6, verified correct). Calibration held — all leaps flagged CONJECTURE, root-distinctness caveats unprompted. **Canary results**: favoritism-omission MISSED by both arms (dossier never quotes Num 6 in full; v2 caught the *altered* preposition but not the *absent* line); Omer canary engaged but contrarian (argued autumn-harvest Sitz ≠ spring Omer season → "the arithmetic, not the agronomy, won the slot").
4. **Adoption**: v2 pasted into `src/agents/synthesis_discovery.py` (programmatically from the as-tested module, byte-identical + one post-A/B strengthening targeting the missed canary: when a psalm reworks a known source formula, **reconstruct the source in full and diff it — list what is altered AND what is entirely absent**). Module docstring + prompt-block comment rewritten. Master Writer splice (`master_editor.py` `_perform_writer_synthesis`) now instructs: observations marked CONJECTURE must be rendered as conjecture in prose. All files compile; production constants verified to format with the agent's exact call-site fields, markers intact.

**Files Modified**:
- `src/agents/synthesis_discovery.py` - v2 "Synthesis Scholar" prompt (INPUTS_HEADER + SYNTHESIS_TASK), new docstring/comments; agent machinery untouched
- `src/agents/master_editor.py` - CONJECTURE-rendering caveat added to the cross-verse observations splice block
- `scripts/run_synthesis_ab.py` - NEW: v1-vs-v2 A/B harness (byte-identical inputs, SI contamination scan; supports non-padded `output/psalm_N` dirs)
- `scripts/synthesis_ab_prompts.py` - NEW: as-tested v2 prompt preserved verbatim for A/B reproducibility (docstring marks ADOPTED status + the production delta)
- `scripts/judge_synthesis_ab.py` - NEW: blind LLM judge with rubric, canaries, cross-psalm summary
- `docs/plans/SYNTHESIS_SCHOLAR_PROMPT_V2_DRAFT.md` - NEW: full design doc (v2 prompt text, v1→v2 change map, A/B spec) — status ADOPTED
- `CLAUDE.md`, `docs/session_tracking/scriptReferences.md` - session docs

**Notes**: A/B artifacts (`output/ab_synthesis/*`) were force-committed on the feature branch for review and removed from tracking before merge to main (output/ is gitignored policy); they remain on the user's machine and in feature-branch history. Future options: rerun `judge_synthesis_ab.py` for a quantitative check; consider whether the contrarian Omer-season reading should be steered (it follows the macro's Sukkot Sitz im Leben — a scholarly judgment call, not an agent error).

---

## Session 356 (2026-06-09): DOCX BiDi — verse header ending in a ketiv/qere rendered in the wrong typeface

**Objective**: User reported that in a generated DOCX, the verse-7 Hebrew header above its commentary rendered in a *different typeface* (Aptos 13) than every other Hebrew in the document (Times New Roman 13). Initially reported as Ps 67, later corrected to **Ps 60**.

**Root cause** (`src/utils/document_generator.py`):
- Verse-header Hebrew has two render paths: the native-RTL `_add_primarily_hebrew_line` (→ Times New Roman, LTR paragraph, no indent — the normal path) and the "long bare Hebrew block" `_add_hebrew_block_paragraph` (→ a right-aligned, 0.3″-indented RTL block, and for `is_verse_header` it **hardcoded Aptos**).
- `_split_long_hebrew_block` decides between them. It matches 6+ consecutive Hebrew words and is supposed to bail (`return None`) on anything containing a sof-pasuq ׃ (a complete verse), so verses route to the normal path. **But the guard only checked the matched group** (`match.group(1)`).
- Ps 60 v7 ends in a **ketiv/qere**: `לְמַעַן יֵחָלְצוּן יְדִידֶיךָ; הוֹשִׁיעָה יְמִינְךָ (ועננו) [וַעֲנֵנִי]׃`. The closing `]` is not a Hebrew character, so the regex's final `heb_word` ends at `וַעֲנֵנִי` and the trailing `]׃` falls **outside** `group(1)`. The guard saw no ׃ → treated the header as a bare Hebrew block → Aptos + block indentation. Every other verse ends in a bare `…ם׃` (the ׃ glued to the last word, inside the match) → guard fires → normal TNR path. Hence exactly one header looked wrong.
- This affects **any** psalm whose verse closes with a bracketed qere before the sof-pasuq — common in Psalms — not a Ps-60-specific fluke.

**Forensics**:
- Confirmed the symptom by scanning the actual DOCX XML: `output/psalm_60/psalm_060_commentary.docx` had exactly **1 Aptos-fonted Hebrew run** — the v7 header (`לְמַעַן יֵחָלְצוּן…`) — out of ~248 Hebrew runs (rest Times New Roman).
- The earlier Ps 67 detour was a false lead: Ps 67 v7 ends in a bare `…אֱלֹקֵינוּ׃`, so its guard fires and it was already uniform TNR. Verified byte-identical v6/v7 run properties in both the pipeline `_SI.docx` and the Word-resaved `Psalm 67 v2.docx` (0 Aptos Hebrew). That file simply doesn't exhibit the bug; the real case was Ps 60.

**Fix (two parts)**:
1. **Guard** (`_split_long_hebrew_block`): also inspect a 5-char trailing window past the match — `trailing = text[match.end():match.end()+5]` — and bail if `'׃' in hebrew or '׃' in trailing`. A `[qere]׃` verse is now recognized as a complete verse and routes through `_add_primarily_hebrew_line` like every other header, fixing **both** the font and the alignment/indent in one move.
2. **Font safety net**: the two block-path branches that hardcoded `'Aptos'` — the `is_verse_header` branch in `_add_paragraph_with_soft_breaks` and the "whole-line at string start" branch in `_add_paragraph_with_markdown` — now use `self.HEBREW_FONT` (Times New Roman). So even a genuinely punctuation-less long Hebrew header can never render Aptos.

**Verification** (deterministic, no LLM cost):
- Unit-traced the exact v7 string through the real `DocumentGenerator`: `_split_long_hebrew_block(...) is None` now True; rendering v7 vs a normal header (v6) yields identical run/paragraph properties (`cs=Times New Roman`, `bidi`, no alignment override, no indent).
- Regenerated `output/psalm_60/psalm_060_commentary.docx` (`python scripts/run_docx_only.py 60`) and rescanned: **0 Aptos-fonted Hebrew runs** (234 explicit Times New Roman + 14 inherited→TNR). The v7 header paragraph is now `align=default, indent=False`. The one remaining right-aligned/indented Hebrew block is a legitimate long-quote of v7 under the intro heading "Key verses and phrases" — intended block-quote rendering, now Times New Roman.

**Files changed**: `src/utils/document_generator.py` only. No scripts created or changed. Pipeline artifact `output/psalm_60/psalm_060_commentary.docx` regenerated; the user's study-guide copy (`Documents/Psalm study guide/Psalm 60.docx`) left untouched for the user to re-copy.

## Session 355 (2026-06-08): Post-migration path fix — figurative-language DB

**Objective**: Get the pipeline running again after the repo was migrated from OneDrive to the C drive (`C:\dev\personal\psalms`). Two failures surfaced when the user ran `python scripts/run_enhanced_pipeline.py 60`.

**Problems Identified**:
1. **Environment (not a code bug)**: In **git bash**, `python` resolved to the *global* `C:\Python313` install (loading `anthropic` from `AppData\Roaming\Python\Python313\site-packages`) instead of the venv — the slow import was Ctrl-C'd (the `KeyboardInterrupt` in the traceback, not a crash). The user's `c:\dev\…\venv\Scripts\activate` also failed because git bash treats backslashes as escapes. The venv itself is healthy (`pyvenv.cfg` → `C:\Python313`, `anthropic 0.79.0` imports in ~1.7s). Resolution is to activate with `source venv/Scripts/activate` (forward slashes) in git bash; PowerShell already auto-resolves the venv.
2. **Real migration casualty**: Step 2 (Micro Analysis) crashed with `FileNotFoundError: Figurative language database not found at C:\Users\ariro\OneDrive\Documents\Bible\database\Biblical_fig_language.db`. The figurative-language DB is **not** in the psalms repo — it lives in a **separate `bible` repo** that was also migrated to `C:\dev\personal\bible` (sibling of `psalms`). `FIGURATIVE_DB_PATH` in `src/agents/figurative_librarian.py` was hardcoded to the now-dead OneDrive location.

**Solutions Implemented**:
1. **`figurative_librarian.py` path made migration-resilient** (`src/agents/figurative_librarian.py:35`): replaced the hardcoded absolute path with a repo-relative default plus an env-var override:
   ```python
   _DEFAULT_FIGURATIVE_DB_PATH = (
       Path(__file__).resolve().parents[2].parent / "bible" / "database" / "Biblical_fig_language.db"
   )
   FIGURATIVE_DB_PATH = Path(os.environ.get("FIGURATIVE_DB_PATH", _DEFAULT_FIGURATIVE_DB_PATH))
   ```
   `parents[2]` is the psalms repo root, `.parent` is the repos root (`C:\dev\personal`), so it finds `…/bible/database/Biblical_fig_language.db` regardless of where the repos root sits, as long as `bible` and `psalms` remain siblings. Added `import os` and updated the module docstring's "Database Location" note.
2. **Chose the live migrated copy, not the OneDrive archive**: the user suggested `C:\Users\ariro\OneDrive\Documents\_Archive\Migrated repos (originals)`, but that is a backup still inside OneDrive (the location being abandoned). The live copy at `C:\dev\personal\bible\database\Biblical_fig_language.db` is byte-identical (152 MB, 2026-01-10) and lives in the properly migrated repo, so the repo-relative default points there.

**Verification** (no LLM cost):
- `FIGURATIVE_DB_PATH` resolves to `C:\dev\personal\bible\database\Biblical_fig_language.db`, `.exists()` → True; DB opens (tables: `verses`, `figurative_language`).
- `FigurativeLibrarian()` instantiates, and the full construction chain that died — `MicroAnalystV2(...)` → `ResearchAssembler` → `FigurativeLibrarian` (line 535 of `run_enhanced_pipeline.py`) — builds cleanly, with the Sacks / tanakh / liturgical librarians all resolving their paths inside the psalms repo.
- Grepped `src/` + `scripts/` for `OneDrive` / `C:/Users` paths: **this was the only such reference in production code**; all remaining ones are in `archive/` and `scratch/` (not used by the pipeline).

**Files Modified**:
- `src/agents/figurative_librarian.py` — `import os`; `FIGURATIVE_DB_PATH` now repo-relative with `FIGURATIVE_DB_PATH` env override; docstring updated
- `CLAUDE.md` — session number → 355, new entry, dropped oldest (Session 350)
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — this entry

**Standing note for future migrations**: the psalms pipeline has a hard runtime dependency on the sibling `bible` repo for the figurative-language DB. If the two repos are ever separated, set the `FIGURATIVE_DB_PATH` env var to bridge them. No scripts created/changed → `scriptReferences.md` untouched.

---

## Session 354 (2026-06-04): DOCX BiDi — verse-table Hebrew size + final polish

**Objective**: Complete the Session 353 BiDi work by bumping the verse-table Hebrew (top-of-DOCX full-psalm table) to 13pt, matching all other Hebrew in the document, and applying the dash-bound concordance format and body-Hebrew size bump that were done interactively in Session 353.

**Problems Identified**:
- The verse-table Hebrew (top-of-DOCX psalm text, two-column table) was still at 12pt while all other Hebrew had been moved to 13pt during Session 353. This inconsistency was caught on DOCX review.

**Solutions Implemented**:
1. **Verse-table Hebrew 13pt** (`_format_psalm_text` in `document_generator.py`): bumped `heb_run.font.size` from `Pt(12)` to `Pt(13)` and the explicit `w:szCs` value from `24` (12pt in half-points) to `26` (13pt). This makes all Hebrew in the document uniformly 13pt — verse table, verse headers, body prose, block quotes. English in the verse table is unchanged.

**Files Modified**:
- `src/utils/document_generator.py` — `_format_psalm_text`: verse-table Hebrew 12→13pt (font.size + szCs)
- `CLAUDE.md` — session number → 354, new entry, dropped oldest
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — this entry

**Note**: The concordance dash-bound format, global Hebrew +1pt, and verse-header single-RTL-run fixes were all implemented and committed in Session 353 (commit `21a7d53`). This session adds only the verse-table size fix and wraps up the documentation.

---

## Session 353 (2026-06-04): DOCX BiDi — native RTL runs replace the reverse+LRO engine

**Objective**: Fix three long-standing Hebrew rendering bugs in the generated DOCX (reported on the Ps 67 run): (1) inline Hebrew quotes garbled into the wrong word order; (2) any Hebrew quote that straddles a line break wraps *backwards* (end of phrase on the upper line); (3) the "Concordance Entries Reviewed" methodological-summary line is an unreadable scramble of roots, counts, and semicolons.

**Root cause (all three, one mechanism)**: `document_generator.py` rendered inline Hebrew by **pre-reversing it into visual order by grapheme cluster and wrapping it in a LEFT-TO-RIGHT OVERRIDE** (`U+202D … U+202C`). This defeats Word's bidi engine, so: (1) when a markdown bold/italic marker split a Hebrew phrase, the pieces got inconsistent direction handling (some reversed+LRO, some not) and Word ordered them as separate islands; (2) LRO forces LTR layout, so pre-reversed text wraps English-style and the *end* of the phrase lands on the upper line — inherent, hits any wrapping quote; (3) the concordance value has zero Latin letters, so `_is_hebrew_dominant` misfired and the whole digit/paren/semicolon string was positionally reversed.

**Fix — switch inline Hebrew to native RTL runs** (the same mechanism the verse table and the Arabic path already use): keep Hebrew in **logical order** and mark each Hebrew run with `w:rtl` + a complex-script font; the paragraph stays LTR (English base). Word's own bidi engine then handles ordering, nikud, and line-wrapping correctly.
- New funnel `_add_inline_runs()` + helpers `_segment_by_script()` (splits text into Hebrew/non-Hebrew segments in logical order; glues intra-phrase spaces/maqqef/hyphen, and an apostrophe glued to a preceding Hebrew letter — the geresh-style `ה'` divine-name mark — so it doesn't split the run, while leaving English `king's` alone) and `_mark_run_hebrew()` (cs font + `w:rtl`). All ~6 duplicated reverse+LRO code paths (`_process_markdown_formatting`, `_add_formatted_content` ×2 branches, `_add_paragraph_with_soft_breaks`, the italic spans, `_process_text_rtl`) now route through it.
- **Inter-Hebrew whitespace fix** `_join_rtl_runs_across_whitespace()` (doc-wide post-pass, called in `generate()` before `_fix_complex_script_fonts`): when a bold/italic marker splits a Hebrew phrase, the boundary space lands in its own run; if it stayed LTR, Word treated the two Hebrew runs as separate islands and reordered them. The pass marks any pure-whitespace run **whose both neighbours are RTL** as RTL too (Hebrew↔English boundary spaces stay LTR — correct).
- **Issue 3**: `_add_summary_paragraph()` now detects a Hebrew-containing value, keeps the label + numeric total on the LTR line, and renders the parenthesized breakdown as a separate **native RTL paragraph** (`w:bidi=1`, right-aligned). An LTR-base list of `root (count);` items scrambles when it wraps; a true RTL paragraph pairs every root with its count and reads right-to-left.
- **Cleanup**: removed the now-orphaned reversal methods (`_split_into_grapheme_clusters`, `_reverse_hebrew_by_clusters`, `_reverse_bare_hebrew_segments`, `_process_text_rtl`, `_reverse_primarily_hebrew_line`, `_is_hebrew_dominant`; ~227 lines). Kept `_is_primarily_hebrew` (still used for consecutive-Hebrew-block detection).

**Verification method (new, reusable)**: rendered the regenerated DOCX → PDF via Word COM automation (PowerShell `Word.Application` → `SaveAs` wdFormatPDF), then read the PDF visually AND extracted glyph **x-coordinates** with PyMuPDF to confirm true visual left-to-right order (eyeballing nikud-laden Hebrew in a downscaled image is unreliable). Word-COM render is the ground truth (same engine the user reads in). All regeneration used existing markdown only — **no LLM steps, no cost** (`run_docx_only.py`-style harness).
- **Ps 67** (the reported psalm, regenerated from `intro_SI.md`/`verses_SI.md`): issue 1 coordinate-verified (`יָאֵר ה' פָּנָיו אֵלֶיךָ` reads R→L in correct order, apostrophe-divine-name intact); the 4-word quote that wraps reads correctly across the break; issue 3 list renders cleanly with every count paired.
- **Edge cases** (Ps 51, 9, 50, 18): ketiv/qere `[הֶרֶב]` and editorial `[מִפְּנֵי]` brackets, multi-line block quotes (Ps 50 piyyut, with internal periods/ellipses), parens, smart quotes, paseq `׀`, sof-pasuq, and long verse superscriptions (Ps 18:1) — all render in correct order, no garbling, no dotted-circle nikud, no backwards wraps. Color-coded experiments (per-word RGB) independently confirmed: native RTL gives correct order and correct multi-line wrap; the old reverse+LRO reproduced both bugs.

**Round 2 — three more issues found on reviewing the regenerated Ps 67 DOCX** (same session):
1. **Garbled verse-header verse lines** (the Hebrew verse at the top of each commentary section): a `;` between the two cola was a non-Hebrew run between two Hebrew runs, so in the LTR paragraph Word reordered the cola (second cola printed before first). Fix: render a standalone primarily-Hebrew line (verse header, or any Hebrew-dominant line — now detected even without a sof-pasuq, via the `is_verse_header` flag) as a **single native RTL run per soft-break line** (`_add_primarily_hebrew_line`). Keeping the whole line in one RTL run gives correct native placement to the `;` cola separator, ketiv/qere `[brackets]` (verified on Ps 51 v.4 — `[הֶרֶב]` sits correctly at the right with the period at the left), and the final sof-pasuq. (An inline render instead pushes the leading `[` / trailing `.` to the wrong side.)
2. **Verse headers should be 13pt** — `_add_primarily_hebrew_line` sets each run's `szCs` to 26.
3. **Inline body Hebrew was ~11pt, should be 12pt** — python-docx's `font.size` sets `w:sz` (Latin) but not `w:szCs` (complex script), so Hebrew fell back to Word's default complex-script size. Added `_set_style_complex_size()` and set `szCs` on the `Normal`/`BodySans` (12pt) and `SummaryText` (9pt) styles so inline Hebrew matches the body.
- Also **generalized `_join_rtl_runs_across_whitespace`**: it now marks any *neutral-only* run (whitespace + separators like `;`/`:`/`,`/`.`, no Latin letters/digits, and **not** brackets/parens which are directional) RTL when both neighbours are RTL — so an inline prose Hebrew phrase split by a `;` between cola also stays ordered. Verified by Word→PDF render + PyMuPDF size/coordinate extraction on Ps 67 (v.2 header: 13pt, cola in order; body Hebrew 12pt; `ה'` apostrophe-name 12pt inline) and Ps 51 (v.3 & v.4 headers 13pt, v.4 brackets correct; concordance summary still clean at 9pt).

**Round 3 — concordance readability + global Hebrew size** (same session, after further DOCX review):
- **Concordance breakdown reformatted** (`_add_summary_paragraph`): the parenthesized inline form (`root (count); …`) was unreadable — the count floated ambiguously between two roots and entries split across line wraps. Now parsed into `(root, count)` pairs (regex tolerant of multi-word roots, nikud, shin-dot) and rendered in the native RTL paragraph as `root — count;` entries where **each entry is a single RTL run** (em-dash + count fully NBSP-bound). Critically, root and count must be in the *same* run: a separate LTR `— count` run breaks at the RTL/LTR directional boundary even with an NBSP, which is what split `לאם — 26` across lines. The only breakable point is the plain space between entries, so wraps now fall cleanly between entries (verified: `…יודה—50;` ends a line, `ישועה—49…` starts the next; every root paired with its correct count).
- **All Hebrew bumped +1pt to match the English** (per user — Times New Roman Hebrew reads visually smaller than Aptos at the same size): body/`Normal`/`BodySans` complex-script size 12→**13pt**, `SummaryText` 9→**10pt** (via `_set_style_complex_size`). Verse headers and block quotes were already 13pt. Verified all body + verse-header Hebrew renders at 13pt and the concordance roots at 10pt.
- **`scripts/run_docx_only.py` confirmed** to use the updated `DocumentGenerator` (no separate rendering path); ran it on Ps 51 successfully.

**Decision — `combined_document_generator.py` left unchanged (per user)**: it carries its own older copy of the reverse+LRO logic but is **retired** from the current pipeline (only the Session-300-era `run_si_pipeline_with_synthesis.py`/`*_TEST.py` reference it; `run_si_pipeline.py`/`run_enhanced_pipeline.py` do not produce combined/college docs, and no current psalm has college files to verify against). Added a prominent ⚠️ docstring on `CombinedDocumentGenerator` flagging the outdated BiDi and pointing to the helpers to port if that path is ever revived.

**Files touched**: `src/utils/document_generator.py` (native-RTL helpers, rewired all inline paths, summary RTL line, join-pass, removed dead reversal methods); `src/utils/combined_document_generator.py` (warning docstring only). No DB/schema changes. Dev dependency `pymupdf` installed locally for verification only (not imported by production code, not added to requirements). Production DOCX outputs were **not** overwritten — regenerate any psalm's DOCX with `python scripts/run_docx_only.py N` (no LLM cost) to pick up the fix.

---

## Session 352 (2026-06-02): Macro → Opus 4.8 (adaptive/high) + lemma-dedup of augmented root traces

**Objective**: Execute the two follow-ups queued at the end of Session 351 (from the Ps 59 end-to-end run + a macro/micro cost analysis): (1) move the Macro agent from `claude-opus-4-6` to `claude-opus-4-8`, matching the Master Writer's adaptive/high config; (2) make `_augment_with_root_searches` dedup added root traces by their resolved lemma rather than by surface string. Micro agent stays `claude-sonnet-4-6` (per user, the earlier gpt-5.4 idea is dropped). Also: retire the `NEXT_SESSION_BRIEF.md` doc from the workflow (per user).

**Task 1 — Macro agent → Opus 4.8.**
- **Budget-neutral**: all Opus tiers (4-5/4-6/4-7/4-8) are priced identically ($5/$25 per 1M in/out); macro avg ≈ 4.7K in / 13.4K out ⇒ ~$0.36/psalm before and after (Session-351 analysis of Ps 54–58 `psalm_0NN_cost.json`).
- This was **two changes**, not just a model-ID swap. The macro previously ran adaptive + effort `"max"` unconditionally; the Master Writer (`src/agents/archive/master_editor_v2.py:2246-2249`) gates effort by model — opus-4-7 → `"max"`, opus-4-8 → `"high"`. So I (a) flipped the default model and (b) replaced the unconditional `output_config={"effort":"max"}` with the same model-gated `stream_kwargs` pattern: `opus-4-8 → {"effort":"high"}`, `opus-4-7 → {"effort":"max"}`, and **`output_config` omitted for opus-4-6** (older models reject the param — the prior code only got away with passing it because the API tolerated it for 4-6).
- **Change spots**: `MacroAnalyst.DEFAULT_MODEL` and the streaming call in `analyze_psalm` (`src/agents/macro_analyst.py`); the `macro_model` keyword default and the `macro_mdl = … else "claude-opus-4-8"` fallback in both `scripts/run_enhanced_pipeline.py` and `scripts/run_si_pipeline.py`. Also refreshed stale "Opus 4.6" docstrings/comments in `macro_analyst.py`.
- **Verification**: zero-cost wiring check confirmed `DEFAULT_MODEL == claude-opus-4-8` and the effort gating (4-8→high, 4-7→max, 4-6→omitted). No live pipeline run — brief flagged it low-risk (same family, *lighter* effort) with no formal quality gate needed; a 1-psalm macro sanity run (~$0.36) remains available on request.

**Task 2 — dedup augmented root traces by RESOLVED LEMMA** (`src/agents/micro_analyst.py` `_augment_with_root_searches`).
- **Problem** (seen in the Session-351 Ps 59 run): the dedup keyed on the consonantal *surface string* (`existing = {to_consonantal(req.query) …}`). After Session 351, several different surface spellings resolve to one lemma, so the same lemma got traced in separate bundles — identical verse-lists under different headers, pure token noise for the writer/synthesis. Confirmed against `output/psalm_59/psalm_059_research_v2.md`: `משגב` and `משגבי` (both 13 external results → lemma מִשְׂגָּב) and `נוע` and `ינועו` (both 32 → lemma נוע) were duplicate-lemma bundles.
- **Fix**: resolve each candidate root's lemma via `librarian.search._resolve_lemma`; build the `existing`/`seen` sets from **lemmas**. Existing single-word picks contribute the full set of lemmas they actually trace — their own plus their single-word alternates' (the librarian folds sibling roots in via its single-word lemma path); 2-word collocation requests trace a conjunction (different result set) so they're excluded from the existing-lemma set. Keep a consonantal fallback (`existing_consonantal`/`seen_consonantal`) for candidate roots whose lemma doesn't resolve.
- **Verification** (deterministic, no LLM call — local DB only; throwaway `scripts/_verify_task2_dedup.py`, since deleted): drove the real `_augment_with_root_searches` on Ps 59's fixed `micro_v2.json` discoveries. CASE 1 (no existing picks): **0 duplicated lemmas** across the 12 root traces (was: משגב+משגבי and נוע+ינועו both present) — `משגבי` and `נוע`-surface collapsed into their lemmas, freeing cap slots for other distinct lemmas (כחש, לעג, …). CASE 2 (seeded a single-word `נוע` primary pick): the derived `ינועו` is suppressed because lemma נוע is now in `existing_lemmas`, and `הקיץ` takes the freed slot. External yield is unchanged by construction — a retained trace and the dropped same-lemma variant search the identical lemma → identical verses.

**Files touched**: `src/agents/macro_analyst.py`, `src/agents/micro_analyst.py`, `scripts/run_enhanced_pipeline.py`, `scripts/run_si_pipeline.py`; **deleted** `docs/session_tracking/NEXT_SESSION_BRIEF.md` and scrubbed its references in `CLAUDE.md`, `scriptReferences.md`, and `src/agents/synthesis_discovery.py` (redirected to this log). Doc updates: `CLAUDE.md`, this log. No DB or schema changes.

---

## Session 351 (2026-06-02): Lemma-Aware Concordance (D & E) — true morphology wired into search

**Objective**: Execute D & E from `NEXT_SESSION_BRIEF.md` — replace Session-350's runtime string-expansion against surface columns with real morphology from ETCBC/BHSA, so root traces and 2-word collocations become exact, indexed lookups (prefix/suffix/conjugation/word-order tolerant) and the brittle heuristics (`is_root_match`, prefix/suffix variation explosion, surface-frequency root selection) can retire.

**Two findings that corrected the brief before any code was written** (investigation pass against the locally-cached BHSA 2021 data):
1. **BHSA `root` is unusable as a search key.** Full-Bible coverage is only **16.9%** (72,051 / 426,590 words): `None` on *all* 73,141 verbs, all prepositions/conjunctions, most nouns (subs), and proper names — and `None` on *every* Session-350 marquee target (פלג, נוד, נדד, חסד, אמת). It is also ETCBC-transliterated (`>CR`, `J<Y`) with no `Transcription` converter in the installed TF version. **`lex_utf8` (lemma) is 100% coverage** and clean Hebrew. → Shipped a **`lemma`** column (lex), not `root`. Lemma grouping (affix/conjugation tolerant) delivers all the brief's target intertexts anyway.
2. **The brief's "positional join" (proposal §4 step 2) is broken.** BHSA tokenizes proclitic particles (ב/כ/ל/מ/ו/ה) as *separate* word nodes while our concordance keeps them attached (`ב`+`עצת` ⇒ our `בעצת`). Position-by-position match is only **26%**, equal-word-count only 9.9%. But our token is always the *concatenation of consecutive BHSA tokens*, so a **greedy concat-alignment** (merge BHSA tokens until they equal our token; assign the group's content lemma = last non-particle sub-token) hits **96.3%**. Exact-match required ⇒ a miss leaves `lemma` NULL (→ naive fallback at search time), never a *wrong* lemma. Also discovered: `T.sectionFromNode` returns English book names (`2_Kings`, `Song_of_songs`, `1_Chronicles`), **not** the Latin `F.book.v` names (`Reges_II`, `Canticum`) — map off the section names (only 7 differ from our DB names).

**Implementation**:
1. **Migration** — new `scripts/add_lemma_column.py`: loads BHSA, builds per-`(book,ch,vs)` token lists, `ALTER TABLE concordance ADD COLUMN lemma TEXT`, greedy-aligns each verse, `UPDATE` per `concordance_id` in batches, `CREATE INDEX idx_concordance_lemma`. Lemma stored via `normalize_for_search(lex_utf8,'consonantal')` so it matches the existing `word_consonantal*` convention (shin/sin dots stripped) and the query side. `--dry-run` (per-book coverage, no writes) and `--book` (single-book validation) flags. Result: **300,835 / 312,479 rows = 96.3%** lemma coverage, 0 versification gaps, worst book Lamentations 88% (acrostic spellings). DB backed up to `database/tanakh.db.pre_lemma_bak` first.
2. **Search layer** (`src/concordance/search.py`): `_resolve_lemma(word)` (most-common lemma among tokens sharing the surface form; else the word itself if it's a stored lemma; cached), `search_lemma(lemma)` (`WHERE lemma = ?`), `verse_lemmas()`, `search_lemmas_in_verse(lemmas)` (verse contains ALL lemmas — morphology-aware collocation).
3. **Librarian** (`src/agents/concordance_librarian.py`): in `search_with_variations`, single-word root traces resolve to a lemma and run one `search_lemma` (no variation explosion; single-word alternates folded in as sibling-lemma traces); 2-word collocations resolve both lemmas and run `search_lemmas_in_verse` (rarest lemma anchored first). Surface-only phrase fallback + final surface validation are skipped under `lemma_mode` (they would wrongly discard genuine lemma matches like חסד אמת ↔ חסדו ואמתו). Falls back to the legacy surface path when a lemma can't be resolved. New `lemma_frequency(word)` (count of `WHERE lemma = ?`).
4. **Selection** (`src/concordance/root_selection.py`, `src/agents/micro_analyst.py`): `_augment_with_root_searches` now passes `librarian.lemma_frequency` to `select_distinctive_roots`; ranking is by true lemma frequency (rarest = most distinctive), retiring the "prefer 3-letter forms" length-bucket hack (length kept only as a deterministic tie-break). `is_root_match` (`root_matcher.py`) is now bypassed in the production pipeline; left in place for the standalone `concordance_tool.py` CLI.
5. **Post-search guard** (`src/agents/research_assembler.py`): `COMMON_CAP` raised 60→120 to match the selection frequency window — now a thin safety net for surface-fallback searches rather than the primary distinctiveness gate.

**Validation** (`scripts/EXPERIMENT_concordance_eval.py 54 55 56 57 58`, reusing production Stage-1 discoveries; harness `COMMON_CAP` also aligned to 120): external-match yield **24% → 96%** (110/115 searches, **0 common-dropped** because lemma-frequency gating now keeps over-common roots from being selected at all). Per-psalm e.g. Ps 57 24/24, Ps 58 21/23. Direct spot-checks of the brief's previously-broken cases all pass: `ימיש`→Exod 13:22 (hollow verb resolved to lemma **מוש** — impossible under surface matching), `בצל כנפיך`→**צל**+**כנף** (Ps 17:8/36:8/63:8; Ps source self-dropped), `חסד אמת`→**Exod 34:6** (catches suffixed/conjoined חסדו ואמתו), `פלג`→Gen 10-11 Babel, `נוד`→Gen 4 Cain; genuine hapaxes honestly reported as "appears only in this psalm" (e.g. שבלול). Junk/non-resolving input degrades gracefully (0 results, no crash).

**Open decisions (per brief), resolved with the user**: ship **lemma** with **lemma-default** search (user: "use the lemma column approach"); **skip the `root` column** (unusable for the target cases — my recommendation, accepted); **keep the bare-form** Methods "Concordance Entries Reviewed" rendering (no `lemma ⟵ phrase`, my recommendation, accepted — trivial to add later).

**Production validation (Ps 59, full `run_enhanced_pipeline.py 59`, $6.81)**: ran end-to-end after watching the concordance bundle land (and confirming it before the Opus spend). Every search took the lemma path (`Lemma search (single|colloc)`, 1–2 queries each — no variation explosion); affixes/inflections resolved (`הקיץ`→`קיץ`, `ינועו`→`נוע`, `משגבי`→`משגב`, `בשררי`→`שורר`), sibling lemmas folded (`שגב`→{שגב,משגב}). The Methods "Concordance Entries Reviewed" line rendered correctly (bare-form + counts). Crucially the intertexts **landed in the final prose**: `שחק`+`לעג` → Ps 2:4 (divine laughter, fused into one argument from two separate searches); `שגב`→מִשְׂגָּב fortress cluster citing 2 Sam 22:3; `נוע`→"wander/totter" motif. The known homograph noise (`עזז` 61 = strength+goats, `שחק` = laugh+sky) did **not** mislead the writer (prose used עֻזֶּךָ "Your strength" correctly). DOCX generated (62 KB).

**Next-session decisions (captured in `NEXT_SESSION_BRIEF.md`)**: (1) **macro → claude-opus-4-8, adaptive + effort `high`** (matching the Master Writer's opus-4-8 setting, confirmed at `master_editor_v2.py:2243-2249`; macro currently runs effort `max`, so it's a model-ID *and* effort change) — budget-neutral. Micro **stays claude-sonnet-4-6** (a gpt-5.4 swap was considered then dropped). (2) **Dedupe augmented root traces by RESOLVED LEMMA** — the Ps 59 Methods line shows the redundancy (`משגב`/`משגבי`, `נוע`/`ינועו` traced separately because `_augment_with_root_searches` dedups by consonantal string, not lemma).

**Files changed**: `scripts/add_lemma_column.py` (new), `src/concordance/search.py`, `src/agents/concordance_librarian.py`, `src/agents/micro_analyst.py`, `src/concordance/root_selection.py`, `src/agents/research_assembler.py`; docs: `LEMMA_ROOT_SEARCH_PROPOSAL.md` (STATUS banner), `NEXT_SESSION_BRIEF.md` (now the next plan), `CLAUDE.md`, `scriptReferences.md`; harnesses: `EXPERIMENT_concordance_eval.py`, `EXPERIMENT_concordance_trace.py` (COMMON_CAP→120). DB: `lemma` column added + indexed in `database/tanakh.db` (gitignored; rebuild via `scripts/add_lemma_column.py`). `is_root_match`/`root_matcher.py` retained (CLI only).

**Not done / possible follow-ups**: BHSA `root` (cognate grouping beyond lemma) remains unwired (low value here); the `lemma ⟵ source phrase` Methods rendering deferred; lemma-dedup of augmented roots (Task 2 in the brief); a known precision limit — consonantal/dot-stripped lemmas collapse true homographs (עֹז "strength" / עֵז "goat"; שׂחק "laugh" / שׁחק "sky"), consistent with the pipeline's existing `word_consonantal` convention and low-risk (the writer reads Hebrew).

---

## Session 350 (2026-06-02): Concordance Value-Add — Distinctive-Root Searches

**Objective**: The concordance was suspected of leaving value on the table — searches were lifting verbatim multi-word phrases from each verse, which rarely recur elsewhere in Tanakh.

**Diagnosis** (measured across the last 5 psalms run, 54–58; 50 searches):
- **62%** returned ONLY the source verse (self-match, zero marginal value), **14%** returned nothing, only **24%** surfaced any external parallel. 3-word queries: **0/12** external.
- Root causes: (1) the Stage-2 prompt forced the *exact phrase* and **explicitly forbade** single-word searches (`micro_analyst.py`); (2) `_override_llm_base_forms` clobbered any query into the verse phrase and force-added verse forms to *guarantee* a self-match; (3) phrase matching is surface-exact with no morphological expansion (e.g. `פלג לשון` → 0, can't even match its own `פַּלַּג לְשׁוֹנָם`); (4) a latent bug — analyst variants were written to `req.alternates` but the librarian reads `req.alternate_queries`, so they were never searched.

**Solutions (A/B/C, all shipped to production)**:
1. **A — distinctive-root searches**: rewrote the Stage-2 concordance prompt to trace the single most distinctive root per insight (with a common-word avoid-list); fixed `_override_llm_base_forms` to leave ≤2-word queries untouched; added `_augment_with_root_searches` (deterministic rarest-distinctive-root derivation) + new helper `src/concordance/root_selection.py`. Root traces are independent top-level requests that bypass the alternates bug.
2. **B — 2-word cap** on collocations (3-word queries had 0% external yield).
3. **C — honest reporting**: `ConcordanceLibrarian` drops source-psalm self-matches (`self_match_count`/`only_self` on the bundle); `research_assembler.py` reports "external" counts and "appears only in this psalm"; post-search distinctiveness guard drops single words with >`COMMON_CAP`(=60) external matches (bare frequency proved unreliable — Hebrew roots surface as inflections).
4. **Follow-ups from review**: random (seeded, reproducible) canon-spread sampling of which ≤10 matches are displayed (`_sample_for_display`, replacing the clustered `[:10]`); dropped the English gloss from concordance result lines (Hebrew only, ~47% token saving per line); stopped expanding 2-word collocations to the verse form (was legacy self-match behavior, caused drift).

**Validation** (reusing production Stage-1 discoveries via `scripts/EXPERIMENT_concordance_eval.py`; trace via `scripts/EXPERIMENT_concordance_trace.py`): external-match yield **24% → ~90%** (Ps 54: 4/10→20/22; 55: 1/10→~22/22; 56: 0/10→21/23; 57: 5/10→23/24; 58: 2/10→19/23). Recovered non-obvious intertexts the old pipeline missed: `פלג`→Gen 10-11 (Babel), `נוד`→Gen 4 (Cain/Nod), `מוש`→Exod 13:22 (pillar that did not depart), `נאד`→Ps 119:83 (wineskin in smoke), `חסד אמת`→Exod 34:6 (Thirteen Attributes).

**Token cost**: concordance section grows from ~2.7% of the research bundle to ~15–20% (≈ +8–11K tokens/psalm pre-English-drop; ~half that after). Full bundle still well under the 350K-char writer trim cap, so the whole (larger) concordance reaches both the synthesis-discovery and master-writer calls.

**Methods/DOCX note**: the "Concordance Entries Reviewed" line now lists roots/collocations (e.g. `פלג (10)`) instead of the verse phrase, with honest external counts.

**Deferred to next session (D & E)**: true morphology-aware root + 2-word search via a `lemma`/`root` column on the `concordance` table, populated from the already-built-but-unwired ETCBC/BHSA data. Full design in `docs/architecture/LEMMA_ROOT_SEARCH_PROPOSAL.md`; plan in `docs/session_tracking/NEXT_SESSION_BRIEF.md`.

**Files changed**: `src/agents/micro_analyst.py`, `src/agents/concordance_librarian.py`, `src/agents/research_assembler.py`, `src/concordance/root_selection.py` (new); docs: `LEMMA_ROOT_SEARCH_PROPOSAL.md`, `NEXT_SESSION_BRIEF.md`; harnesses: `scripts/EXPERIMENT_concordance_eval.py`, `scripts/EXPERIMENT_concordance_trace.py`.

---

## Session 349 (2026-05-30): Remove JSON Dependencies from Pipeline

**Objective**: Remove `psalm_function_for_RAG.json` and `ugaritic.json` dependencies from the pipeline as they are now superseded by deep research.

**Problems Identified**:
- The pipeline was still parsing and preparing Ugaritic parallels and psalm functions from static JSON databases in `rag_manager.py` to inject into the `RAGContext`.
- The document generators were displaying statistics for Ugaritic parallels that were no longer relevant to the actual deep research results.
- Old references to these files existed in the architecture and developer documentation.

**Solutions Implemented**:
1. Cleaned up `src/agents/rag_manager.py` by removing the loading and parsing logic for the two JSON files, along with formatting code for the prompt context.
2. Modified `src/utils/document_generator.py` and `src/utils/combined_document_generator.py` to remove the Ugaritic count from the "Research & Data Inputs" methodological summary in generated DOCX output.
3. Removed mentions of these obsolete RAG components from `docs/architecture/CONTEXT.md` and `docs/guides/DEVELOPER_GUIDE.md`.
4. Updated session history and tracking in `CLAUDE.md`.

**Files Modified**:
- `src/agents/rag_manager.py` - Removed JSON loading and processing
- `src/utils/document_generator.py` - Removed Ugaritic count
- `src/utils/combined_document_generator.py` - Removed Ugaritic count
- `docs/architecture/CONTEXT.md` - Cleaned up docs
- `docs/guides/DEVELOPER_GUIDE.md` - Cleaned up docs
- `CLAUDE.md` - Updated session log

---

## Session 347 (2026-05-20): Synthesis-Discovery Sidecar — Production Wiring + Ps 55 Validation

**Objective**: Execute the design proposed in `NEXT_SESSION_BRIEF.md` — replace the Session-346 two-call SPINE architecture with a sidecar synthesis-DISCOVERY pass that feeds cross-verse observations into the production one-call writer as additional input (not overriding instruction), behind a flag, with no impact on the default writer path. Validate end-to-end on Ps 55 (full chain: discovery → writer → print-ready → citation verifier → copy editor → DOCX) into a sidecar directory so the shipped Ps 55 baseline stays untouched.

**Problems Identified**:

1. **Two failed earlier attempts at "more synthesis."** The retired `InsightExtractor` was *extractive*: it could only filter what was already in the research bundle, which structurally cannot construct cross-verse claims like the ק-ר-ב dual-lexeme reading (that claim isn't *in* the bundle — it emerges only when you read multiple verses together). The Session-346 two-call experiment was *generative* but over-engineered the prose: forcing anchored arcs into specific verses raised the over-claim surface area (32 copy-editor changes on scaled-with-guardrail vs. 20 on cap-3/4). The lesson from the 3-way blind eval was that the *insights themselves* carried; the spine wasn't actually needed to land them in the prose.

2. **The Session-346 evidence-honesty filter was incomplete.** It caught the failure modes I named (no "homophony" overclaim, no "signature root" Babel, no invented Exod 10:3 prooftext) but missed an entire population the writer found: counting errors ("eight movements" / "ten"), strained etymology (חלל "stab through" the covenant), non-sequitur synthesis ("prayer begins where evil cannot follow"), fabricated parallels (Ps 88:16 "אֵמֵי מָוֶת" — phrase doesn't exist), non-uniqueness claims (Exod 13:22 "the only" comparable formula — Jer 17:8 and Josh 1:8 are cousins). Calibration needs to be enumerable failure modes *plus* a meta-rule that demands self-audit beyond the named modes.

3. **Production must not regress while we experiment.** The shipped one-call writer was one evaluator's favourite in the 3-way blind eval; the Session-346 RULE 7b / RULE 8 carve-out / phrase-coverage changes need broader validation before they're disturbed. So the discovery sidecar must go behind a flag, the writer prompt must be byte-identical on the default path, and the sidecar's output must be a separate inspectable file the user can review before committing to a fresh writer call.

**Solutions Implemented**:

### Part 1 — New agent: `src/agents/synthesis_discovery.py`

Single-purpose generative cross-verse discovery agent (Opus 4.7, max effort, adaptive thinking, 64K max_tokens, streaming with retry/resume on transient drops — same config family as the writer for evidence parity). Reuses the Session-346 `SYNTHESIS_TASK` prompt structure but with two deliberate changes per the brief:

- **DROPPED**: anchor-verse assignments and "how to signal at other verses" fields. Those existed only because the two-call spine architecture needed them; here the writer decides where things land.
- **KEPT**: tiered survivors (governing + core + additional), per-verse Hebrew evidence, novelty check.
- **HARDENED** the evidence-honesty filter to 9 named failure modes (a–i) plus a meta-rule (j) — exactly the regression set from the Session-346 Ps 55 scaled-with-guardrail copy-edit log:
  - (a) homophony vs. consonantal overlap; (b) echo vs. verbatim; (c) primary lexical meaning is what survives (named חלל "stab through" explicitly); (d) no invented or stretched prooftexts (every claimed parallel must be a literal contiguous quotation); (e) uniqueness claims require checking ("the only place" is almost always wrong — name 3-5 cousins as default); (f) count before you cite a number; (g) non-sequitur synthesis (named "prayer begins where evil cannot follow" explicitly); (h) no "signature root" / etymology claims unless certain; (i) match assertion strength to evidence.
  - (j) META-RULE: "Can I name two failure modes from (a)–(i) that I did NOT already check on this particular observation? If yes, check them. If you can't generate two more failure modes you haven't already audited, you haven't checked enough."

Output format: machine-extractable block bracketed by `---CROSS-VERSE-OBSERVATIONS-START---` / `---CROSS-VERSE-OBSERVATIONS-END---`. Agent's `discover()` method returns dict with `observations_markdown` (the parsed block), `full_response`, and exact token counts. Cost tracker registers as `claude-opus-4-7` automatically. Debug prompt and response saved to `output/debug/synthesis_discovery_{prompt,response}_psalm_NNN.txt` for inspection.

### Part 2 — Master Editor extension (no default-path regression)

Modified `src/agents/master_editor.py`:

- `write_commentary(synthesis_discovery_file: Optional[Path] = None)` — new optional kwarg. When provided and the file exists with content, the file's text is stored on `self._cross_verse_observations` for the prompt assembly step.

- `_perform_writer_synthesis()` — after rendering the standard writer prompt, if `self._cross_verse_observations` is non-empty, splice a new INPUT block ("**CROSS-VERSE OBSERVATIONS** *(use where they fit; do NOT structure your commentary around them)*") into the prompt at a stable anchor (`### ANALYTICAL FRAMEWORK`). The splice header explicitly tells the writer: keep phrasing strength as-is, RULE 7b / RULE 8 / phrase coverage / dinner-party register all still apply. Default path (file is None or empty): the prompt is byte-identical to production. Verified: on the Ps 55 sidecar run the log reports "Spliced cross-verse observations block (16,258 chars) into writer prompt before ANALYTICAL FRAMEWORK."

- New `discover_cross_verse_observations(macro_file, micro_file, research_file, psalm_number, output_path, skip_if_exists=True)` — orchestrator method that loads the inputs (same code paths as `write_commentary` so the discovery pass sees byte-identical evidence to the writer), runs `SynthesisDiscoveryAgent`, validates the response is non-trivial (≥100 chars), writes to `output/psalm_NNN/psalm_NNN_synthesis_discovery.md`, and returns the path. `skip_if_exists=True` makes the call resume-safe.

### Part 3 — Pipeline runner: `--synthesis-discovery` flag

Modified `scripts/run_enhanced_pipeline.py`:

- New CLI flag `--synthesis-discovery` (default OFF, marked experimental).
- New STEP 3.5 between STEP 2 (micro) and STEP 4 (writer): when the flag is set, calls `master_editor.discover_cross_verse_observations()` and passes the returned path into `master_editor.write_commentary(synthesis_discovery_file=...)`. Quota guard wraps the call. Fatal on failure (the flag was explicitly set, so silent fallthrough would defeat the purpose). Cost tracked through the existing `cost_tracker`; tracker registers `synthesis_discovery: claude-opus-4-7` in the pipeline summary.

### Part 4 — End-to-end Ps 55 validation in a sidecar directory

Ran the full pipeline (discovery → writer → print-ready → citation verifier → copy editor → DOCX) on Ps 55, into `output/psalm_55/EXPERIMENT_synthesis_discovery/`, with `--resume --synthesis-discovery --skip-lit-echoes --output-dir output/psalm_55/EXPERIMENT_synthesis_discovery`. Macro / micro / research_v2.md copied into the sidecar so resume mode skipped the upstream steps cleanly. Shipped Ps 55 baseline untouched.

**Discovery results**: 14 calibrated observations (1 governing + 9 core + 4 additional, 16,258 chars). The governing observation is the ק-ר-ב dual-lexeme reading: "the psalm of betrayal is silently structured by a question its surface never names: what does proximity mean when a friend's nearness is itself the wound?" Discovery cost: $1.83 (153,781 in / 42,604 out at Opus 4.7).

**Writer pass with spliced observations**: 32-minute Opus 4.7 max-effort call (173,743 in / 91,466 out). Cost: $3.16. Output picked up the observations naturally — all three brief-mandated insights landed in the final copy-edited prose:
- **ק-ר-ב dual-lexeme**: front-and-center in the intro essay ("The consonants ק-ר-ב appear six times in Psalm 55 — more times than in any comparable Davidic psalm — and they do quiet, devastating double duty"), with full migration narrative through all 6 occurrences (vv. 5, 11, 12, 16, 19, 22) developed across the verse commentary.
- **Exod 13:22 לֹא־יָמִישׁ inversion**: at v. 11 *and* v. 12, calibrated as "Its most famous biblical use is Exod 13:22" — no "the only" overclaim.
- **שׁלם v.19↔v.21 contestation**: at v. 19 ("Two verses, two appearances of שׁלם, contested ownership") *and* v. 21 ("owned by divine rescue on one side and human violation on the other"). Same calibrated framing the discovery shipped.

The B/A-shared v.4↔v.23 מוט reversal also lands in the intro. The prose feels organic rather than spine-organized — the writer wove the observations in where they fit, exactly the brief's intent.

**Copy editor count: 23 changes** — between two-call A's 32 (scaled+guardrail) and C's 20 (cap-3/4). Two `[CITATION FIX]` items in the changes: Ps 88:16 invented phrase corrected to actual singular אֵימֶיךָ; Jer 23:18 phrase corrected to actual contiguous מִי עָמַד בְּסוֹד ה׳. The hardened evidence-honesty filter prevented the failure modes it was designed for (no homophony overclaim survived discovery, no Babel/פלג signature-root claim, no invented Exodus prooftexts) — but the writer freshly introduced new overreaches (בלע/בלל "same consonants" — wrong; חצה "near-cognate" of פלג — wrong; ק-ר-ב "more than any comparable Davidic psalm" — unverified). These are writer-side errors, not seeded by the discovery output, and they confirm the filter's failure-mode coverage is sound for what it can control.

**Total cost: $5.80** (sidecar exact, from `psalm_055_cost.json`). Apples-to-apples increment over the bare writer chain: ~$2/psalm — essentially the discovery call cost. Cost compared to May-14 shipped Ps 55 baseline ($7.16, which included macro/micro/lit-echoes that this run cached): sidecar's incremental cost is similar magnitude to running lit-echoes once.

### Part 5 — Production-default invariant verified

The Session-346 rule changes (RULE 7b, RULE 8 carve-out, phrase-coverage proportionality) are untouched. With the flag OFF the writer prompt remains byte-identical to what shipped May 14. Independent of the discovery sidecar, the production path continues working exactly as it did at the end of Session 346.

**Files Modified**:

- `src/agents/synthesis_discovery.py` — **NEW** (435 lines). The discovery agent with hardened evidence-honesty filter and meta-rule.
- `src/agents/master_editor.py` — added `synthesis_discovery_file` kwarg to `write_commentary()`; new `discover_cross_verse_observations()` method; splice logic in `_perform_writer_synthesis()` (no-op on default path).
- `scripts/run_enhanced_pipeline.py` — new `--synthesis-discovery` flag; new STEP 3.5 between micro and writer; flag plumbed through `run_enhanced_pipeline()` signature.
- `docs/session_tracking/CLAUDE.md` — session header bumped to 347; new entry at top of Recent Work; Session 341 removed (kept rolling 5); new `--synthesis-discovery` quick command.
- `docs/session_tracking/scriptReferences.md` — added `synthesis_discovery.py` entry under Analysis Agents; updated `run_enhanced_pipeline.py` to mention the new flag.

**Artifacts for inspection / comparison**:

- `output/psalm_55/EXPERIMENT_synthesis_discovery/psalm_055_synthesis_discovery.md` — the 14 calibrated observations.
- `output/psalm_55/EXPERIMENT_synthesis_discovery/psalm_055_commentary.docx` — the final guide, comparable to `output/psalm_55/THREE_WAY_COMPARISON/psalm55_guide_{A,B,C}.docx`.
- `output/psalm_55/EXPERIMENT_synthesis_discovery/psalm_055_copy_edit_changes.md` — the 23 copy-editor changes (regression test set for any future filter tightening).
- `output/psalm_55/EXPERIMENT_synthesis_discovery/psalm_055_cost.json` — exact cost breakdown.
- Shipped `output/psalm_55/psalm_055_commentary.docx` and `THREE_WAY_COMPARISON/` untouched.

**Pending for next session**: run the flag on 2–3 more psalms (the brief suggested a short one like Ps 117/134, plus a long one like Ps 18 or 22) to confirm scaling at both ends before considering the flag as a production default.

---

## Session 346 (2026-05-19): RULE 7b / Phrase-Coverage Proportionality + Two-Call Synthesis Experiment

**Objective**: Investigate two Ps 54 passages the user flagged as "trivial points dressed in stilted language," diagnose where the prompt went astray, fix it, then go further and test whether a dedicated cross-verse synthesis architecture would systematically address the missing-synthesis pattern.

**Problems Identified**:

1. **Ps 54 inflation regression.** The user flagged two passages: (a) the מִסְתַּתֵּר reflexive paragraph ("the reflexive verb names David's last remaining agency in the narrative — and that agency is precisely what gets handed to Saul"), and (b) the נְדָבָה closing ("Religion at its required minimum gives what is owed; gratitude at its peak gives what was not asked for"). Both are aphoristic-inflation — a small true observation dressed in balanced, chiastic, "sounds-profound-but-restates-the-definition" prose. Diagnosis: Session 345's new **Phrase Coverage** rule combined with the pre-existing **RULE 8 absolutism** ("FORBIDDEN from stating a fact without an immediate interpretive payoff") was structurally forcing the writer to manufacture significance for routine phrases. RULE 13's "epigrammatic wit" was the available register for that manufactured significance. No rule named the aphoristic-inflation failure mode.

2. **Insight density on long psalms.** Even with the inflation fixed, the deeper question: does the pipeline maximize its capacity for genuine cross-verse syntheses? The shipped one-call writer was *good* — but the verse-by-verse commentary kept losing syntheses that lived only across multiple verses (the v.3↔v.18 שׂיח/המה mirror, the v.4↔v.23 מוט reversal, the ק-ר-ב dual-lexeme reading). The verse-by-verse format's coverage mandate rewarded cataloguing; cross-verse syntheses fell into the gap between essay (which forces ONE governing argument) and verse commentary (which forces *coverage*).

**Solutions Implemented**:

### Part 1 — Production prompt fixes (live in `src/agents/master_editor.py`)

1. **RULE 7b: NO FALSE PROFUNDITY** — added between RULE 7 (Blurry Photograph) and RULE 8. Names the failure mode explicitly: "dictionary in epigram's clothing," "tautology with a cadence," "escalating restatement," "manufactured frame" (the "X at its minimum / Y at its peak" / "not A but B" / "not a place — a pattern" structures). Includes the user's two flagged Ps 54 passages **verbatim as BLOATED counter-examples**, each paired with a CLEAN rewrite in the prompt's existing house style. Provides a strip-the-cadence test: "Read the sentence with its balance removed. Does the reader know something the plain verse did not already tell them — or only the definition of a word?" Plus matching FINAL VALIDATION CHECKLIST item.

2. **RULE 8 carve-out** — the rule was absolutist ("FORBIDDEN from stating a fact without payoff," with "explain the payoff" as the only offered remedy). Added: *"The remedy for a fact that has no real payoff is to CUT it or state it in one plain clause — NEVER to manufacture a payoff by dressing the fact in profound-sounding language (see RULE 7b). 'No orphaned facts' means *drop the orphan*, not *adopt it with a grand speech*."*

3. **Phrase Coverage proportionality option** — Session 345's "each phrase must either (a) receive a substantive analytical sentence or (b) be deferred" was over-correcting. Added option **(b): one honest proportionate sentence when the phrase is a routine construction**, with explicit instruction to NOT manufacture significance. The new framing: *"Coverage means the phrase is visible to the reader as something the commentary saw — NOT that every phrase must be made to sound profound."* Plus updated FINAL VALIDATION CHECKLIST item that flags forced inflation as a misapplication of the coverage rule.

These three changes flow through `MasterEditorSI` automatically via the shared `MASTER_WRITER_PROMPT_V4` template. **Verified on a Ps 54 re-run via the two-call experiment's Call 2 (which uses the same prompt with the new rules injected as an addendum on top of the saved May-14 prompt body):** the מִסְתַּתֵּר paragraph is now one calibrated sentence ("מִסְתַּתֵּר is reflexive — 'hiding himself,' not merely 'hidden.' The active form quietly registers that David's concealment is something he is *doing*, and it is exactly that doing the Ziphites hand to Saul"), and the נְדָבָה passage is now ("A נְדָבָה is by definition the offering no law compels — which is the point: the psalmist vows not the sacrifice he owes but one he is under no obligation to bring"). Both regressions held.

### Part 2 — Two-call synthesis architecture (experimental, discardable)

Built two standalone scripts, **deliberately not touching production code**, to test whether a dedicated cross-verse synthesis pass would address the missing-synthesis problem.

- **`scripts/EXPERIMENT_two_call_synthesis.py`** — reuses the EXACT saved production writer prompt (`output/debug/master_writer_v4_prompt_psalm_NNN.txt`) split at the `## YOUR TASK: WRITE THE COMMENTARY` marker. Call 1 = persona + ground rules + ALL inputs + custom **synthesis-discovery task** (brainstorm 8–10 candidates, adversarial novelty filter, output a structured spine of governing thesis + secondary/core syntheses with anchor-verse assignments). Call 2 = full saved prompt + live-extracted new rule text (RULE 7b, RULE 8 carve-out, phrase-coverage update from the current `MASTER_WRITER_PROMPT_V4`) + the approved spine as an addendum + instructions to build essay and verse commentary around the spine with veto license retained. Same model both calls: `claude-opus-4-7` with `effort=max`, adaptive thinking, 128k max_tokens, streaming, with retry/resume hardening (Call 2 dropped 3× on the 24-verse Ps 55 run and succeeded on attempt 4).

- **`scripts/EXPERIMENT_two_call_finalize.py`** — mirrors production STEP 5 → 5a½ → 5b → 5c → 6 (print-ready → scripture verifier with GPT-5.1 FP filter → copy editor at gpt-5.4 with citation-fix prompt → section extraction → DOCX). **All writes isolated to `output/psalm_NNN/EXPERIMENT_two_call/`**; touched only read-only production files (the existing `psalm_NNN_pipeline_stats.json` for DOCX methodology, `database/tanakh.db` for citation checks). Deliberately did NOT use `scripts/run_scripture_verifier.py` or `scripts/run_docx_only.py` — both hardcode production output paths and would overwrite shipped files.

**Iteration**:

- **Run 1 — Ps 54, 3–4 syntheses cap, no evidence-honesty guardrail.** Result: produced a strong spine including my "verb-mood migration is the plot" insight (Secondary 2) and the שֵׁם syntactic-flip reading (Secondary 1, sharper than the shipped essay's "tool→destination"). Call 2 carried the spine well: each secondary thesis developed at its anchor verse with explicit signals at touched verses. The RULE 7b regressions stayed fixed. The Arabic *ṣammata* cognate claim (Secondary 3 acoustic architecture) flagged as the confabulation-risk zone.

- **Run 2a — Ps 55, 3–4 syntheses cap, no guardrail.** The 24-verse breadth test. Result: 5 syntheses, with 2 genuinely new ones (the שׁלם v.19↔v.21 contestation; the counter-Pentateuch city reading at vv.10–12+16 including the Exod 13:22 לֹא־יָמִישׁ inversion). Lost two cross-verse moves the shipped one-call had on its own: the v.3↔v.18 שׂיח+המה mirror and the מוט reversal (the cap was discarding real syntheses). Copy editor: **20 changes**, including walking back "homophony" → "consonantal overlap" (the spine had overclaimed phonetic identity), softening "verbatim" Korah formula to "clear echo," and removing an *invented Exodus 10:3 prooftext* the writer fabricated.

- **Run 2b — Ps 55, scaled + evidence-honesty guardrail.** Removed the count cap (target: ~1 core synthesis per 3–4 verses, no ceiling, two-tier CORE/ADDITIONAL structure). Added Step 2b "Evidence-Honesty Filter" to the synthesis prompt addressing: homophony vs. consonantal overlap, echo vs. verbatim, no invented or stretched prooftexts, no "signature root" claims, match assertion strength to evidence. Result: spine produced **1 governing + 8 core + 3 additional = 12 syntheses**, recovering both syntheses the cap dropped (the שׂיח+המה mirror became the *governing* thesis; מוט reversal became Core 5). The guardrail caught the specific failure modes I named (no "homophony" overclaim; Babel handled via Gen 10:25 Peleg without claiming פלג is Babel's "signature root"; no invented Exodus 10:3 prooftext; "near-verbatim" instead of "verbatim" for Korah). **But the copy editor still made 32 changes** — the writer found *new* over-reaches the rule list didn't anticipate (חלל = "stab through" the covenant, עָמָל = "birth-labor," "prayer begins where evil cannot follow" non-sequitur, three plain counting errors — "eight movements" → "ten"; "eight words" → "five"; "the final two words" → "the closing clause"). 3 citation issues (vs cap-3/4's 1). Lesson: the synthesis pass needs a more *general* calibration principle than an enumerable list of forbidden patterns.

### Part 3 — Blind 3-way external evaluation

Assembled `output/psalm_55/THREE_WAY_COMPARISON/` with the three DOCXs randomized A/B/C and a sealed `_MAPPING_KEY.md`. Composed a structured evaluation prompt (target reader, 6 criteria, required quoted evidence, contrarian-honesty probes). User ran it through two external LLMs.

**Results**:
- **Gemini Pro Extended (first read) → picked B (shipped one-call)**: "best blend of compelling prose, illuminating literary echoes, and solid structural analysis."
- **Gemini Pro Extended (second read) → picked A (scaled+guardrail)**: "the most disciplined; A earns every single claim it makes, ensuring the reader's trust is never broken."
- **Claude Opus 4.7 → picked C (cap-3/4)**: "the ק-ר-ב insight is the largest single thing a reader will carry. The trade-off I'm accepting: B is a smoother reading experience hour-for-hour and has the most genuinely thoughtful world-literature comparisons."

**Critical finding**: **Gemini twice hallucinated a "fatal" Hebrew error in C** — claimed the source spelled the root as ב-ר-ק (*baraq*, "lightning") instead of ק-ר-ב, calling this "disqualifying." The actual file source uses ק-ר-ב correctly throughout (lines 7, 19, 123, 177, 191, 231, 252, 277 of `psalm_055_copy_edited.md` in the cap-3/4 dir). This is a BiDi (right-to-left) rendering failure mode — Gemini misread the visual order in mixed Hebrew/English text. Claude Opus 4.7 did NOT make this error and correctly recognized C's ק-ר-ב insight as the most original. The hallucination drove both Gemini reads' "Weak" trustworthiness and Hebrew-handling judgments against C; with it removed, the 3-way split remains genuine but C's substance ranking should rise.

**Convergent findings worth banking**:
- Claude caught that **all three guides over-claim the Exod 13:22 לֹא־יָמִישׁ uniqueness** ("the only other place" / "exactly one comparable formula") — Jeremiah 17:8 and Joshua 1:8 belong to the same family. The synthesis spine seeded this in A and C; B picked it up independently.
- Cross-cultural echoes are uniformly the weak spot: Manger in A, Wang Wei in B, Milton in C each flagged as decorative by at least one evaluator. The "Smiling Faces Sometimes" Motown reference appears in all three.
- The architecture's gain is *concentrated*: a small number of specific cross-verse philological moves (ק-ר-ב dual-lexeme; Exod 13:22 inversion; שׁלם contestation) that the one-call demonstrably does not surface. The prose-quality gain is not consistent.

### Part 4 — Design proposal for Session 347 (in `NEXT_SESSION_BRIEF.md`)

**Synthesis as discovery tool, not structural spine.** The two-call architecture's spine-deployment over-corrected: it forced anchored arcs, raised over-claim surface area, and produced a more "architecturally engineered" reading that two of three external evaluators ranked below the shipped one-call on prose quality. But the *insights themselves* are real and load-bearing. The fix: build a synthesis-discovery agent (`src/agents/synthesis_discovery.py`) whose output sits in the writer prompt as a sidecar `CROSS-VERSE OBSERVATIONS (use where they fit; do NOT structure your commentary around them)` block — alongside the existing `KEY INSIGHTS TO INCORPORATE` slot. Gated behind a `--synthesis-discovery` flag, default OFF, until validated on 2–3 psalms. Why this works where the old `InsightExtractor` curator didn't (it was extractive and emitted one-sentence labels; this is generative and emits full claims with per-verse Hebrew evidence). Why this works where the spine architecture over-corrected (the spine wasn't actually needed to land the insights in prose — the writer carried them wherever they belonged). Full design in `NEXT_SESSION_BRIEF.md`.

**Files Modified**:

- `src/agents/master_editor.py` — added RULE 7b, RULE 8 carve-out, STAGE 3 phrase-coverage option (b), plus two new FINAL VALIDATION CHECKLIST items (NO FALSE PROFUNDITY; updated PHRASE COVERAGE). All within `MASTER_WRITER_PROMPT_V4`.

**Files Created**:

- `scripts/EXPERIMENT_two_call_synthesis.py` — discardable two-call experiment runner.
- `scripts/EXPERIMENT_two_call_finalize.py` — discardable downstream-finalize runner with isolated paths.
- `docs/session_tracking/NEXT_SESSION_BRIEF.md` — overwritten with Session-347 design proposal (was stale from Session 337).
- `output/psalm_55/THREE_WAY_COMPARISON/` — three DOCXs (A/B/C, randomized) + sealed `_MAPPING_KEY.md`.
- `output/psalm_54/EXPERIMENT_two_call/` and `output/psalm_55/EXPERIMENT_two_call_v1_cap34/`, `output/psalm_55/EXPERIMENT_two_call/` — all experimental output, untouched production files.

**Files NOT Modified** (deliberately):

- No production pipeline runners. The experiment lives entirely in `scripts/EXPERIMENT_*.py` and writes only under `output/psalm_NN/EXPERIMENT_*/`. To discard the entire experiment: delete those two scripts and the experiment subdirs. The Session-346 production rule changes (RULE 7b, RULE 8 carve-out, phrase coverage option b) are independent and stand on their own.
- `src/agents/insight_extractor.py` was diagnosed (its filter-not-synthesizer architecture; its one-sentence-label output; its sidecar-not-spine deployment) but not touched. The Session-347 plan superseding it is in `NEXT_SESSION_BRIEF.md`.

**Verification**:

- The Ps 54 re-run (via Call 2 with the new rules injected) confirmed the מִסְתַּתֵּר and נְדָבָה regressions are fixed.
- The cap-3/4 Ps 54 review DOCX exists at `output/psalm_54/EXPERIMENT_two_call/psalm_54_TWO_CALL_commentary.docx` (the user has it).
- The Ps 55 three-way comparison is in `output/psalm_55/THREE_WAY_COMPARISON/` with sealed mapping.

---

## Session 345 (2026-05-13): Verse-Coverage + Anti-Jargon Rules in Master Writer Prompt

**Objective**: Fix two qualitative failures the user identified in the Session-344 Psalm 53 v2 output: (1) verse 2's commentary developed the נָבָל / בְּלִבּוֹ / אֵין אֱלֹקִים first half richly while letting the second half's vocabulary (הִשְׁחִיתוּ / וְהִתְעִיבוּ / עָוֶל / אֵין עֹשֵׂה־טוֹב) evaporate into a passing grammatical note; (2) the prose register slipped from "scholar at dinner" into "quarterly biblical journal" under syntactic pressure, especially in verse 6's "abrupt deixis ... deictic ruptures ... archetypal scope ... wherever the conditions obtain ... moral, not Cartesian" paragraph.

**Problems Identified**:

1. **Verse-half neglect.** RULE 10 (depth beats breadth: "choose the 1-3 angles that actually transform the reading") plus no explicit verse-coverage check were combining to license the writer to pick three angles in a verse's first clause and treat the second clause as already-handled-elsewhere. Verse 2's second half names the Flood vocabulary (שחת — Gen 6:11–12) and Levitical/Deuteronomic moral-purity vocabulary (תעב), and adds a third moral term (עָוֶל) distinct from חטא/פשע/רע. None of that lexical/intertextual material was unpacked. The phrase אֵין עֹשֵׂה־טוֹב was implicitly saved for v.4 where it recurs — but its v.2 occurrence has different work to do (it lands the second-half cascade), and that cross-reference between the two appearances is itself an analytical move that went unmade.

2. **Linguistics-jargon register slip.** The prompt's "scholar at dinner" framing (line 44) and "Authorial voice (TARGET)" example (line 235) ARE dinner-party-warm — and the model proves it can hit that register when it wants to (verse 1's "Three technical instructions stack atop the poem like rigging on a ship" is exactly the voice). But under syntactic-feature pressure, the model reaches for journal vocabulary: *abrupt deixis, deictic ruptures, archetypal scope, obtain, Cartesian*. RULE 3 ("define every technical term") only triggers on terms the writer notices are technical — and *deixis* apparently slipped past as ambient vocabulary. No checklist item enforces the dinner-party voice itself.

**Solutions Implemented**:

1. **`src/agents/master_editor.py` — `MASTER_WRITER_PROMPT_V4` — STAGE 3: VERSE-BY-VERSE COMMENTARY** (after the "Completeness" bullet at line ~347):
   - **New bullet "Phrase coverage (CRITICAL — read this twice)"**: instructs the writer to mentally list each verse's distinct phrases/clauses (typically 2-4 per verse, separated by atnach, zaqef, or semicolon in the punctuated Hebrew) before finalizing. EACH must either (a) receive at least one substantive analytical sentence, OR (b) be deliberately deferred with a brief inline pointer to the later verse where it lands (example given: *"the phrase אֵין עֹשֵׂה־טוֹב returns in v.4, where its grammar of total negation does its main work"*). The bullet explicitly names the failure mode (developing the first half through commentary + lexicon + literary echo and letting the second half evaporate) and reconciles with RULE 10: depth-beats-breadth governs WHICH phrases get *most* attention, NOT whether phrases can be skipped entirely. *"Every distinct lexical unit must be visible to the reader as something the commentary saw."*

2. **`src/agents/master_editor.py` — `MASTER_WRITER_PROMPT_V4` — new RULE 3c** (inserted after RULE 3b at line ~138):
   - **Title**: "NO LINGUISTICS JARGON — NAME THE PHENOMENON, NOT THE TECHNICAL TERM FOR THE PHENOMENON".
   - Names the offending vocabulary explicitly: **deixis, deictic, anaphora, anaphoric, cataphora, paratactic, hypotactic, telic, atelic, performative, illocutionary, semiosis, isocolon, polyptoton**.
   - Uses the user's verse 6 paragraph verbatim as the BLOATED example, with a "cinematic cut into a scene already in progress / Not a place. A pattern." rewrite as the CLEAN example. Both versions name the same phenomenon; the clean one names what the text is *doing* in plain English rather than reaching for the Greek-derived technical name.
   - Calls out two related register problems with specific substitutions: Latinate verbs (*obtain → hold, constitute → make up or are, render → make or produce, evince → show, instantiate → show up as*) and abstract nominalizations (*the foregrounding of the divine name → the poem puts God's name first; the deployment of triple negation → the verse says "no" three times*).
   - Pay-its-keep test: *"If you find yourself writing a sentence and the closest plain-English equivalent would be significantly clearer, the plain-English version IS the version."*

3. **`src/agents/master_editor.py` — `MASTER_WRITER_PROMPT_V4` — FINAL VALIDATION CHECKLIST** (added after the WIT (RULE 13) item):
   - **PHRASE COVERAGE (verse commentary)**: forces the writer to point to either an analytical sentence or a deferral pointer for every phrase in each verse.
   - **DINNER-PARTY REGISTER / READ-ALOUD TEST (RULE 3c)**: *"Mentally read each verse paragraph aloud in the voice of a brilliant professor friend talking to smart friends after dinner."* Specific flags listed (Latinate verbs, abstract nominalizations, bare linguistics jargon). The test framed not as *"is this defensible scholarship?"* but *"would I actually say this sentence to a friend over dinner?"*

**Why these particular fixes, and tradeoff acknowledgment**:

The phrase-coverage rule could theoretically tilt verses back toward bloat (more phrases covered = more sentences per verse), which the prompt has been actively fighting since the V4 unification. The "deferred with a one-line pointer" escape valve is the mitigation: when a phrase genuinely belongs in a later verse's analysis, the writer is licensed to say so in a sentence and move on. Net effect should be: phrases never silently disappear, but the verse's analytical center of gravity is still chosen.

The anti-jargon rule is pure-win in expectation, low risk. Model behavior on style rules is always somewhat probabilistic — the "scholar at dinner" framing was already there and only partially landing — but adding a *verbatim BLOATED counter-example* (the actual paragraph the user objected to) plus a paired CLEAN rewrite gives the model a concrete pattern to learn from in a way that abstract guidance has not.

**Verification plan**:

The user will re-run Master Writer onwards on Psalm 53 (instructions provided in conversation: delete `psalm_053_edited_*`, `_pre_copy_edit*`, `_copy_edit*`, `_citation_verification`, `_print_ready`, `_commentary.docx` from `output/psalm_53/`; then `python scripts/run_enhanced_pipeline.py 53 --resume --skip-questions`). Resume mode auto-skips macro / micro / literary echoes / insights (all files intact in `output/psalm_53/` and `data/literary_echoes/psalm_053_literary_echoes.txt`). Expected cost: ~$2.85 (writer + copy editor + citation filter).

**Specific things to look for in the v3 output**:
- **Verse 2**: does הִשְׁחִיתוּ now trigger the Gen 6:11–12 Flood-vocabulary intertext (וַתִּשָּׁחֵת הָאָרֶץ ... כִּי הִשְׁחִית כָּל בָּשָׂר)? Does תעב get framed as Levitical/Deuteronomic moral-purity vocabulary? Does עָוֶל get distinguished from חטא/פשע/רע? Does the v.2 vs v.4 occurrence of אֵין עֹשֵׂה־טוֹב get cross-referenced explicitly?
- **Verse 6**: does the opening paragraph still use *deixis / deictic*? Does it still use *obtain* where *hold* would work, or *Cartesian* where *a pattern* would? Or has the model produced something closer to the CLEAN rewrite that lives in the prompt?

**Files Modified**:
- `src/agents/master_editor.py` — added "Phrase coverage" bullet to STAGE 3, added RULE 3c (NO LINGUISTICS JARGON), added two new FINAL VALIDATION CHECKLIST items (PHRASE COVERAGE, DINNER-PARTY REGISTER / READ-ALOUD TEST). All three additions flow through `MasterEditorSI` automatically since the SI agent injects its directive into the same V4 template via string replacement.

**Files NOT modified** (deliberately):
- The literary-echoes pass-1 and pass-2 tier-override prompts were left untouched; today's failures were about the master writer's *handling* of source material, not about the source material itself. Session 344's loosening of quote/analysis caps (which made the 7-echoes v2 output possible) remains correct.
- No script changes; `scripts/run_enhanced_pipeline.py` resume logic already correctly auto-skips upstream steps when their output files exist, so no plumbing was required.

---

## Session 344 (2026-05-10): Improve Wit + Literary Echoes Context in Master Writer Prompt

**Objective**: Address two qualitative weaknesses in production commentary output: (1) the final essay/commentary rarely deploys gentle, dry wit even when the material rewards it, and (2) cross-cultural literary echoes are introduced too economically — author + work title + a sliver of a line — without enough context for the reader to feel the resonance.

**Reference examples supplied by the user** (gold-standard wit from prior commentaries):
- Psalm 48: *"Psalm 48 opens with the most extravagant real-estate listing in ancient literature. In the space of a single verse, it declares a modest Judahite hilltop to be יְפֵה נוֹף, ..."* — fresh modern frame ("real-estate listing") applied to ancient material with a straight face.
- Psalm 52: *"...one does not easily worship in the mode of 'Why do you boast of evil, warrior?'"* — dry litotes acknowledging the obvious.

The user's diagnosis was that wit needs to be observational and accuracy-driven (the joke is the accuracy), and that echoes need both fuller source-context (when written, under what circumstances) and fuller unfolding (3-5 sentences naming what's shared and what differs).

**Solutions Implemented**:

1. **`src/agents/master_editor.py` — `MASTER_WRITER_PROMPT_V4`**:
   - **Added RULE 13: WIT — DRY, GENTLE, SPARING.** The new rule defines the desired register (dry, observational, sober naming of something the reader hadn't quite noticed was funny or strange about the psalm), shows both user-supplied gold-standard examples with annotation explaining *why* each works, and lists explicit failure modes to avoid (stand-up comedian voice, knowing winks to modernity, jokes that need exclamation points or "spoiler alert" framing). The rationing test: *"good wit is invisible until you re-read."*
   - **Punched up the `**Your tone**` line** at the top of the prompt to reference RULE 13 explicitly (`occasionally witty in a dry and observational register (see RULE 13)`).
   - **Restructured item 12 (Cross-Cultural Literary Echoes)** from a one-paragraph hand-wave into a four-step structural pattern with a fourth iteration added during the session after reviewing v1/v2 of Psalm 53:
     1. **Set up the echo before quoting it** — name the specific psalm-element that triggered the comparison.
     2. **Frame the source itself for the reader** — date, historical/biographical context (Akhmatova writing during the Stalinist purges; Hardy on the eve of WWI; Auden's *Shield of Achilles* reimagining Homer's shield as modern atrocity; Lorca's *cante jondo* as a flamenco-derived "deep song" form), and what the source work is doing in broad strokes. *"Treat the source poet as a character whose situation matters — not just a name attached to lines."* (This bullet was added after spot-checking the v2 output revealed half the echoes still came in flat.)
     3. **Quote 3-6 lines** in original language + English — not a single half-line.
     4. **Unfold the resonance across 3-5 sentences** — formal feature shared, what differs, why the comparison enriches.
     - Explicit length permission: *"a well-handled literary echo may add 4-8 sentences to a verse's commentary. That is fine — and preferable to three rushed echoes the reader cannot feel."*
   - **Added three new FINAL VALIDATION CHECKLIST items**: WIT (RULE 13), CROSS-CULTURAL ECHOES — CONTEXT (depth + source framing), CROSS-CULTURAL ECHOES — BASICS (the original quote/anchor/insight check, kept as a separate floor).
   - The changes flow through `MasterEditorSI` automatically since the SI agent injects its directive into the same V4 template via string replacement.

2. **`docs/prompts_reference/literary echoes pass 1 - tier override.txt`** and **`pass 2 - tier override.txt`**:
   - **Quotation cap**: `2-4 lines maximum` → `4-8 lines, tight cluster`. Rationale baked into the new prose: *"downstream consumers of this document expand each echo into reader-facing prose, and they need a tight cluster to work from."*
   - **Analysis cap**: `EXACTLY 2-3 sentences` → `3-5 sentences`. New language: *"Give a downstream writer enough interpretive scaffolding to expand the echo into reader-facing prose without inventing material."*
   - All matching mentions in the output-format templates and final checklists were updated for consistency.
   - Pass 3 (verification) and Pass 4 (reconstruction) prompts were left untouched — they don't impose length caps; they preserve what came before.

**Verification — A/B comparison on Psalm 53**:

The user supplied `Psalm 53 v1.docx` (run before changes) and `Psalm 53 v2.docx` (run after). Extracted text via `python-docx`:

| Metric | v1 | v2 |
|---|---|---|
| Document length | 19,276 chars | 26,073 chars (+35%) |
| Cross-cultural echoes | 2 (Amichai v.3, Lu Xun v.5) | 7 (Lorca v.1, Stevens v.2, Hardy v.3, Auden v.4, Miller v.5, Akhmatova v.6, Farrokhzad v.7) |
| Typical source-quote length | 1-2 lines | 4-6 lines (e.g., Lorca *cante jondo* opening = 6 lines + translation; Hardy "Channel Firing" = 6 lines; Auden "Shield of Achilles" = 6 lines) |
| Setup before quote | One sentence | One to two sentences naming the trigger |
| Unfolding after quote | 1 sentence | 3-5 sentences naming shared formal feature + difference + insight |

**Wit examples that landed in v2** (in the requested register — none of these were in v1):
- *"every reader who can hear the wordplay is being invited to become what God could not find. The text positions you as the answer to its own search. (One could call this the world's most polite recruiting pitch.)"*
- *"Their hearts speak the same sentence; only their footnotes differ."*
- *"Diagnosis becomes taunt-song."*
- *"Practical atheism with imperial reach scales the damage."*
- *"The label brackets futility with confidence."*

The wit is sparingly placed (~5 distinct moments across the document, never two in the same paragraph), no stand-up voice, no exclamation-point jokes.

**Echoes that received strong source-context in v2**: Akhmatova (*Requiem*, "composed during the Stalinist purges"), Hardy ("Channel Firing" 1914, "God speaks to the dead in their graves about the gunnery practice that has woken them"), Miller (Willy Loman's situation sketched in one sentence). Echoes still thin on context (the gap that motivated adding the explicit "Frame the source itself" bullet mid-session): Lorca, Stevens, Auden, Farrokhzad — each named only with author + work title without date or thematic context. The added bullet + checklist requirement should close this gap on the next run.

**Files Modified**:
- `src/agents/master_editor.py` — RULE 13, tone-line tweak, restructured item 12 (with mid-session "Frame the source" bullet added), three new FINAL VALIDATION CHECKLIST items.
- `docs/prompts_reference/literary echoes pass 1 - tier override.txt` — quotation cap 2-4 → 4-8 lines, analysis cap 2-3 → 3-5 sentences, output-format and checklist updates.
- `docs/prompts_reference/literary echoes pass 2 - tier override.txt` — same caps relaxed in HARD CONSTRAINTS, output-format example, and final checklist.

**Verification**: `ast.parse` clean on `master_editor.py`; both `MASTER_WRITER_PROMPT_V4` and `MASTER_WRITER_PROMPT_SI` `.format()` cleanly with all expected placeholders (no rogue braces in new Hebrew quotations or example text); prompt files no longer contain the old caps. End-to-end production run on Psalm 53 produced the comparison data above.

**Open follow-ups** (not blocking):
- v2 placed all 7 echoes in verse commentary; the prompt suggests "1-2 in the essay if they fit" — consider tightening to "include at least 1 in the essay" if the next test psalm shows the same pattern.
- Confirm on a second psalm (e.g. one without 7 vivid verse-image clusters) that the wit + echo-context improvements aren't an artifact of Psalm 53 specifically.

---

## Session 343 (2026-05-05): Fix Resume-Mode Literary Echoes Model Tracking

**Objective**: Ensure "Literary Echoes" models appear in the DOCX Methodological Summary even when the pipeline is resumed and the generation step is skipped.

**Problems Identified**:
- When the pipeline was resumed, the `skip_lit_echoes` logic bypassed the model tracking calls.
- The `ResearchAssembler` did not include the Literary Echoes models in the `research_v2.md` bundle, preventing `_parse_research_stats_from_markdown` from recovering them during Step 2 skips.

**Solutions Implemented**:
1. Added explicit `tracker.track_model_for_step` calls for Passes 1-4 inside the `skip_lit_echoes` block of both `run_enhanced_pipeline.py` and `run_si_pipeline.py`.
2. Updated `_parse_research_stats_from_markdown` in both pipeline scripts to accurately parse "Literary Echoes" models from the `research_v2.md` file.
3. Modified `src/agents/research_assembler.py` to permanently inject `GEMINI_MODEL` and `GPT_VERIFY_MODEL` into the `models_used` dictionary of the `ResearchBundle`.

**Files Modified**:
- `src/agents/research_assembler.py` - Injected Literary Echoes models into the research bundle metadata.
- `scripts/run_enhanced_pipeline.py` - Added model tracking during skip and improved markdown parsing.
- `scripts/run_si_pipeline.py` - Same changes as enhanced pipeline.
- `CLAUDE.md` - Session updated.
- `docs/session_tracking/IMPLEMENTATION_LOG.md` - This entry.

---

## Session 342 (2026-04-26): API Quota Guard — Fail-Fast on Billing Exhaustion

**Objective**: Prevent silent pipeline degradation when API billing quota is exhausted — ensure immediate halt with clear notification instead of producing incomplete DOCX files.

**Problems Identified**:
- The Psalm 67 pipeline ran with an exhausted OpenAI balance. 6 of 8 pipeline steps used non-fatal `except Exception` blocks that caught `429 insufficient_quota` errors, logged warnings, and continued. The pipeline produced a final DOCX that appeared complete but was missing Literary Echoes (passes 3-4), Scripture Citation Verification, and Copy Editor processing.
- Only Step 4 (Master Writer) had a specific `openai.RateLimitError` catch — but it only detected OpenAI quota errors, not Anthropic or Google/Gemini billing exhaustion.

**Solutions Implemented**:
1. Created `src/utils/api_guard.py` — centralized quota-detection utility with three exports:
   - `is_quota_exhaustion(exc)` — inspects exception type + message to distinguish permanent billing errors from transient rate limits. Covers OpenAI (`insufficient_quota`, `billing hard limit`), Anthropic (`credit balance is too low`), and Google (`RESOURCE_EXHAUSTED` + quota language). Returns `(True, "ProviderName")` or `(False, "")`.
   - `halt_on_quota(exc, step_name, ...)` — if quota detected: saves partial cost JSON, logs clear halt message, plays 3 descending beeps via `winsound.Beep()` (Windows), exits with code 2.
   - `QuotaExhaustionError` — exception class for programmatic use.
2. Modified `scripts/run_enhanced_pipeline.py` — added `halt_on_quota()` call to all 7 `except` blocks (Steps 1b, 2b, 2c, 4, 5a½, 5b, 6). Replaced the Step 4 hand-coded `except openai.RateLimitError` with the unified utility. Removed `import openai`.
3. Applied identical changes to `scripts/run_si_pipeline.py`.
4. Created `scripts/test_api_guard.py` — 8 unit tests covering OpenAI quota, billing hard limit, transient rate limits (should NOT trigger), Anthropic credit balance, Google RESOURCE_EXHAUSTED, generic non-API errors, and the exception class. All pass.

**Files Modified**:
- `src/utils/api_guard.py` — **[NEW]** Centralized API quota detection and pipeline halt utility
- `scripts/run_enhanced_pipeline.py` — Added `halt_on_quota()` import and calls in 7 except blocks; removed `import openai` and hand-coded `RateLimitError` catch
- `scripts/run_si_pipeline.py` — Same changes as enhanced pipeline
- `scripts/test_api_guard.py` — **[NEW]** Unit tests for api_guard.py (8 tests)

**Verification**: All 3 modified files pass `ast.parse` syntax check. All 8 unit tests pass.

---

## Session 341 (2026-04-26): Investigate Psalm 67 Pipeline + Fix Resume-Mode Literary Echoes

**Objective**: Diagnose why Psalm 67's pipeline run cost only $2.43 (lower than expected), and fix a resume-mode bug that caused unnecessary Literary Echoes regeneration.

**Problems Identified**:
- Three pipeline steps failed silently due to OpenAI API `429 insufficient_quota` errors: Literary Echoes passes 3-4 (GPT-5.4), Scripture Citation Verifier (GPT-5.1), and Copy Editor (GPT-5.4). All were caught by non-fatal error handling, so the pipeline completed but produced output without copy editing or citation verification.
- The `--resume` flag in `run_enhanced_pipeline.py` correctly auto-detected and skipped Macro, Micro, and Master Writer steps, but had no awareness of Literary Echoes. Since Literary Echoes defaults to regenerate-and-overwrite, every `--resume` run re-executed the full 4-pass workflow (~$0.95, ~10 minutes) even when the output file already existed.

**Solutions Implemented**:
1. Diagnosed the cost discrepancy by examining `psalm_067_pipeline_stats.json`, `psalm_067_cost.json`, and the enhanced pipeline log. Confirmed all core steps (Macro, Micro, Master Writer) ran successfully; only the GPT-dependent downstream steps failed.
2. Added Literary Echoes skip logic to the `--resume` block in `run_enhanced_pipeline.py`: checks for `data/literary_echoes/psalm_NNN_literary_echoes.txt` and sets `skip_lit_echoes = True` if the file exists. This is scoped entirely within the `if resume` block, so full fresh runs (without `--resume`) still regenerate Literary Echoes as intended.

**Files Modified**:
- `scripts/run_enhanced_pipeline.py` — Added Literary Echoes file-existence check to the `--resume` auto-detection logic (lines 362-365).

---

## Session 340 (2026-04-25): Evaluated GPT-5.5 Pro for Master Editor

**Objective**: Integrate and evaluate the new `gpt-5.5-pro` model as the Master Editor for the Psalms AI pipeline to determine if it outperforms the Claude Opus 4.7 baseline.

**Problems Identified**:
- `gpt-5.5-pro` requires the OpenAI Responses API rather than the traditional chat completions endpoint.
- Unicode checkmarks in loggers were causing `UnicodeEncodeError` crashes on Windows.
- The massive 200,000-token input prompt with high reasoning effort triggered immense, invisible "thinking token" generation billed at output token rates, costing ~$12.60 per psalm instead of the typical ~$2.00, rapidly draining API quota.
- `CombinedDocumentGenerator` initialization changed recently, requiring all arguments in `__init__`, breaking the DOCX generation fallback in the test script.

**Solutions Implemented**:
1. Updated `scripts/run_master_editor_gpt5_5_test.py` to correctly parse outputs and utilize the standard `DocumentGenerator` instead of `CombinedDocumentGenerator`.
2. Replaced the `✓` symbol with `[OK]` in `src/agents/archive/master_editor_v2.py` logging to ensure Windows stability.
3. Extracted the successfully generated `gpt-5.5-pro` commentary output from local cache after the pipeline crashed mid-run, preventing a duplicate $12 charge.
4. Concluded that the quality of the `gpt-5.5-pro` output did not justify the 6x cost increase over Claude Opus 4.7.

**Files Modified**:
- `scripts/run_master_editor_gpt5_5_test.py` - Fixed key parsing and switched to `DocumentGenerator`.
- `src/agents/archive/master_editor_v2.py` - Fixed Unicode logging crash.

## Session 339 (2026-04-24): Surface Literary Echoes Models in DOCX + Lit Echoes Cost Subtotal in Terminal Tally

**Objective**: Ensure the DOCX "Models Used" section lists the Gemini 3.1 Pro model used for Literary Echoes passes 1 & 2 (and, by extension, the GPT-5.4 model used for passes 3 & 4), and ensure the Literary Echoes cost is visible as its own line in the pipeline's final terminal tally rather than being buried inside the per-model roll-up.

**Problems Identified**:
1. **"Models Used" section omitted Literary Echoes.** The pipeline runners already called `tracker.track_model_for_step("literary_echoes_pass_1", ...)` through `pass_4` in STEP 1b, so the keys were present in `pipeline_stats.json`. But none of the three renderers that emit the Methodological Summary (`document_generator.py`, `combined_document_generator.py`, `commentary_formatter.py`) referenced those keys — they only looked for `macro_analysis`, `micro_analysis`, `liturgical_librarian`, `figurative_curator`, `question_curator`, `insight_extractor`, `synthesis`/`master_editor`/`master_writer`, `citation_filter`, and `copy_editor`. So the Gemini 3.1 Pro attribution for the creative generation passes never made it into the final DOCX.
2. **Literary Echoes cost buried in per-model rollup.** `CostTracker.get_summary()` aggregates every API call under its model key. Since Pass 3+4 of lit_echoes use `gpt-5.4` (shared with the Figurative Curator and other GPT components) and Pass 1+2 use `gemini-3.1-pro-preview` (not used elsewhere), there was no way to read off the lit_echoes-specific cost from the terminal output without cross-referencing `output/psalm_NNN/literary_echoes/cost_report.json`.

**Solutions Implemented**:
1. In all three renderers, added two conditional lines to the "Models Used" block, placed after the existing `copy_editor` check:
   ```python
   if 'literary_echoes_pass_1' in model_usage:
       summary_text += f"\n**Literary Echoes (Passes 1 & 2 — Generation)**: {model_usage.get('literary_echoes_pass_1', 'N/A')}"
   if 'literary_echoes_pass_3' in model_usage:
       summary_text += f"\n**Literary Echoes (Passes 3 & 4 — Verify + Reconstruct)**: {model_usage.get('literary_echoes_pass_3', 'N/A')}"
   ```
   (commentary_formatter.py uses `lines.append(...)` instead of string concatenation but is otherwise identical.) Both lines are guarded by presence checks so older psalms whose pipeline_stats.json predates Session 338 still render cleanly.
2. In both pipeline runners, introduced a `lit_echoes_cost = 0.0` local variable right after `cost_tracker = CostTracker()`, set it to `lit_result.total_cost` inside STEP 1b's try block (only on success, so a failure leaves it at 0), and printed the subtotal after `cost_tracker.get_summary()`:
   ```python
   if lit_echoes_cost > 0:
       print(f"Literary Echoes subtotal (Passes 1-4): ${lit_echoes_cost:.4f}")
       print("  (already included in the grand total above — shown separately "
             "because pass costs are lumped with other uses of gemini-3.1-pro-preview / gpt-5.4)\n")
   ```
   The subtotal is sourced from `lit_result.total_cost` (summed from all 4 `PassResult` objects using their recorded token counts) rather than a re-query of the cost_tracker, so the number is authoritative for the lit_echoes agent itself.

**Files Modified**:
- `src/utils/document_generator.py` — Added two conditional lines to the Models Used section of `_format_bibliographical_summary`'s caller (around L1864-1867).
- `src/utils/combined_document_generator.py` — Same two lines (around L1777-1780).
- `src/utils/commentary_formatter.py` — Same two lines in the markdown formatter (around L271-274).
- `scripts/run_enhanced_pipeline.py` — Declared `lit_echoes_cost = 0.0` near the cost_tracker init, captured `lit_result.total_cost` in STEP 1b, printed subtotal after `cost_tracker.get_summary()`.
- `scripts/run_si_pipeline.py` — Same three changes mirrored from the enhanced pipeline.

**Verification**: `python -c "import ast; ast.parse(...)"` on all 5 edited files returned clean. No new scripts created; no changes to pipeline step ordering or to the `LiteraryEchoesAgent` itself.

---

## Session 338 (2026-04-23): Built `lit_echoes` Agent — Automated 4-Pass Literary Echoes in the Pipeline

**Objective**: Replace the manual Gemini-web 4-pass literary-echoes workflow with an automated in-pipeline agent that (a) solves the cross-psalm author-repetition problem via a rolling exclusion list, (b) integrates into both `run_enhanced_pipeline.py` and `run_si_pipeline.py` as a default-on step, and (c) can also be run standalone for a single psalm.

**Design decisions**:
1. **Per-pass model assignments** (final, after live testing on Psalm 53):
   - Pass 1 (generation): Gemini 3.1 Pro (`gemini-3.1-pro-preview`), `thinking_budget=24000`.
   - Pass 2 (gap-fill): Gemini 3.1 Pro, same thinking budget. Target bumped 3-6 → 5-10 new comparisons.
   - Pass 3 (verification): GPT-5.4 via **Responses API** with `tools=[{"type":"web_search_preview"}]` — real web lookups with inline citation URLs returned in the verification notes.
   - Pass 4 (reconstruction): Originally spec'd as `gpt-5.1` for cheapness; had to switch to `gpt-5.4` (see bug (1) below). Chat Completions API, `reasoning_effort="medium"`, `max_completion_tokens=32000`.
2. **Exclusion scan** = last 4 files by mtime (NOT by psalm number) in `data/literary_echoes/`, excluding the current psalm's own file. Authors extracted via `^####\s+([^,\n*]+?)\s*,` regex and deduped case-insensitively.
3. **Default behavior is regenerate-and-overwrite.** `--skip-lit-echoes` on the pipeline, or `--skip-if-exists` on the standalone runner, preserves the existing file.
4. **Non-fatal on failure**: downstream `research_assembler._load_literary_echoes` already tolerates a missing file, so any Gemini/GPT failure logs a warning and the pipeline continues.

**Problems Identified and Fixed During Testing on Psalm 53**:
1. **`gpt-5.1` self-terminated at every `reasoning.effort` on the 30K-char Pass 4 prompt.** At `minimal` the API rejects the value outright (`gpt-5.1` supports `{none, low, medium, high}`, not `minimal`). At `low`, `medium`, and `high`, the model produced only the first verse cluster (~800 chars) then stopped. Separately, the Responses-API content filter flagged the combined multilingual religious/literary Pass 4 input as `incomplete_details.reason='content_filter'` with zero usage tokens. Resolution: switched Pass 4 to `gpt-5.4` via `client.chat.completions.create` (no content-filter rejection, produces the full 14K-char reconstruction reliably). Net cost ~$0.04 higher per psalm — acceptable.
2. **Pass 2 used canonical-slot authors already on the exclusion list.** Aeschylus and Paul Celan appeared in both Psalm 53's output and in the 45-author exclusion block built from Psalms 49-52. Pass 2 picked them as Earned Canonical Slot choices because the exclusion block was only being injected into Pass 1. Fixed by also injecting the exclusion block into Pass 2's prompt, with explicit language: "This applies even to Earned Canonical Slot authors — if a canonical-slot author appears below, skip them and pick a different second-tier voice." The Psalm 53 test output still has those two names; the fix applies on next run.

**Solutions Implemented**:
1. Built `src/agents/literary_echoes_agent.py` with:
   - `LiteraryEchoesAgent.generate(psalm_number, psalm_output_dir, skip_if_exists)` orchestration method returning a `LiteraryEchoesResult` with per-pass `PassResult` entries (model, in/out/thinking tokens, cost, elapsed).
   - Gemini client via `google-genai` (same pattern as `synthesis_writer.py`). OpenAI client via the standard SDK. `load_dotenv()` at module top.
   - Exponential backoff retry (3 attempts) on 429/rate/5xx errors for Gemini.
   - Prompt builders that substitute `{NUMBER}` and `[PSALM FULL TEXT]` in Pass 1, and prepend psalm + prior-pass outputs to Pass 2/3/4 templates.
   - Per-pass cost calculated from pricing in `cost_tracker.py` (Gemini 3.1 Pro: $2/$12/$12; GPT-5.4: $2.50/$15/$15) and also pushed into the shared `CostTracker` so the psalm-level `cost.json` picks it up.
   - Per-psalm output artifacts written to `output/psalm_NNN/literary_echoes/`: `pass_{1,2}_raw.txt`, `pass_3_verification.txt`, `pass_4_final.txt`, `exclusion_list.txt`, `cost_report.json`, and `gemini_prompts/pass_{1,2,3,4}_full.txt` (exact resolved prompts). Final file also copied to canonical `data/literary_echoes/psalm_NNN_literary_echoes.txt`.
2. Created `scripts/run_literary_echoes.py` — standalone runner with `--skip-if-exists`, `--output-dir`, `--db-path` flags. Prints per-pass cost breakdown at the end.
3. Wired new **STEP 1b** into both `scripts/run_enhanced_pipeline.py` and `scripts/run_si_pipeline.py` between Macro (STEP 1) and Micro (STEP 2). Added `--skip-lit-echoes` CLI flag and `skip_lit_echoes: bool = False` to the pipeline function signatures. STEP 1b is `not skip_lit_echoes and not smoke_test`, wrapped in try/except so a Gemini/GPT failure logs a warning but doesn't halt the pipeline. Models registered with the pipeline tracker so per-pass costs show up in the psalm summary.
4. Edited `docs/prompts_reference/literary echoes pass 1 - tier override.txt` and `literary echoes pass 2 - tier override.txt`:
   - Removed Kendrick Lamar from the "Earned Canonical Slots" allowlist.
   - Added Kendrick Lamar to the fully-banned list (previously: Homer, Dante, Virgil, Ovid).
   - Swapped the hip-hop palette anchor from "past Kendrick" to "past Jay-Z / Tupac" (kept the second-tier alternatives: Mos Def, Rakim, Nas, Ghostface, MF DOOM, Jean Grae, Saul Williams, Gil Scott-Heron, The Last Poets).
   - Added an "Offensive-Language Filter" hard-constraint block — deliberately narrow: only the three most-severe four-letter words (sex act, excrement, female anatomy) and direct cognates/slurs. Explicitly allows historical mild scatology (Rabelais, Chaucer, Luther's "Scheisse", "damn", "hell", "piss", "ass" as mild insult).
   - Updated both final-checklist sections with the new constraint lines.
   - Pass 2: target comparison count bumped from 3-6 to 5-10.
5. Edited `docs/prompts_reference/literary echoes pass 3.txt`: added a "PROFANITY FILTER" section instructing the verifier to flag quotations containing severe profanity as ❌ (so Pass 4 strips them) or 🔄 (if a sanitized radio-edit version exists).
6. Archived three pre-tier-override templates via `git mv` to `docs/prompts_reference/archive/` for provenance: the original non-tier-override Pass 1, 2, 4 templates renamed with "(pre-tier-override)" suffixes. (The tier-override versions are now canonical; `docs/prompts_reference/literary echoes pass 3.txt` stays in place — it's the only Pass 3 template.)

**Live test on Psalm 53** (clean run, no existing file preserved):
- Exclusion scan found 45 unique authors from Psalms 52, 51, 50, 49 (sorted by mtime).
- Pass 1: 142.8s, $0.2153 (4,630 in / 4,296 out / 12,871 thinking).
- Pass 2: 95.0s, $0.1600 (7,823 in / 1,524 out / 10,509 thinking).
- Pass 3: 280.4s, $0.4585 (114,232 in / 11,525 out / 9,403 reasoning — note the 114K input is from web-search tool results injected into context).
- Pass 4: 85.6s, $0.1107 (9,713 in / 5,759 out / 1,635 reasoning).
- **Total: ~10 minutes, $0.9445.**
- Final output: 7 verse clusters (53:1 through 53:7), 21 authors, 14,193 chars. Zero Homer/Dante/Virgil/Ovid/Kendrick. All `*Default bypassed:*` lines stripped. Pass 2 audit paragraph stripped. All ✅/⚠️/❌/🔄 verification markers stripped. No severe profanity.
- Pass 3's web search actually caught a real fabrication: the Moyshe-Leyb Halpern quotation Pass 1 produced couldn't be verified in searchable sources — flagged ❌ and stripped by Pass 4. Also corrected Dunash ben Labrat's Hebrew wording (`שִׁמְכֶם` → `שִׁירְכֶם`), Randy Newman's lyric phrasing, Różewicz's Polish (`słowami` → `wyrazami`), and the Lucretius line number.
- Cross-psalm diversity visibly improved: traditions represented include Greek, Persian, Arabic, Polish, Spanish, Chinese, American prose, reggae, musical theater, medieval Andalusian Hebrew, modern Hebrew (Rachel Bluwstein), German (Celan).

**Files Modified / Created**:
- `src/agents/literary_echoes_agent.py` — NEW, 490 lines. Main agent.
- `scripts/run_literary_echoes.py` — NEW. Standalone runner.
- `scripts/run_enhanced_pipeline.py` — added import, STEP 1b, `--skip-lit-echoes` flag, `skip_lit_echoes` param threading.
- `scripts/run_si_pipeline.py` — same changes as enhanced pipeline.
- `docs/prompts_reference/literary echoes pass 1 - tier override.txt` — Kendrick ban + profanity filter + checklist updates.
- `docs/prompts_reference/literary echoes pass 2 - tier override.txt` — same edits + target 3-6 → 5-10.
- `docs/prompts_reference/literary echoes pass 3.txt` — added profanity-flag instruction.
- `docs/prompts_reference/archive/literary echoes pass {1,2,4} (pre-tier-override).txt` — MOVED via `git mv`.
- `docs/prompts_reference/literary echoes pass 4 - tier override.txt` — unchanged (used as-is by agent).

**Open risks for future sessions**:
- The exclusion-list regex (`^####\s+([^,\n*]+?)\s*,`) assumes all final outputs keep the "#### Author, *Work* (date)" convention. If Pass 4 ever emits an author block without a trailing comma (e.g., just "#### Author (date)"), that author will not be captured in future exclusion scans.
- GPT-5.4 Responses API `web_search_preview` tool is still "preview" — if it's deprecated or the content-filter behavior tightens, Pass 3 may need to switch to a different provider or drop web search.
- Pass 3 cost is dominated by input ($0.2856 of $0.4585 on Psalm 53). If this becomes too expensive across 150 psalms (~$70 just for Pass 3), downgrading to `gpt-5.1` via Responses API is possible but tested-likely to hit the same content-filter problem that forced the Pass 4 switch. User asked about this at end of session and we explicitly left Pass 3 on `gpt-5.4` for reliability.

---

## Session 337 (2026-04-22): Tier-Override Prompts for Literary Echoes + Plan for `lit_echoes` Agent

**Objective**: Diagnose the monotony problem in the literary echoes outputs (Baudelaire, Cohen, Halevi, Amichai, Dylan, Celan, Molodowsky, Kendrick recurring across almost every psalm), design a prompt-level fix, test it, and decide next steps.

**Problem Diagnosed**:
- Pass 1 and Pass 2 prompts named the repeating poets as examples ("Hebrew poetry — e.g. Halevi, Amichai, Molodowsky…", "song lyrics — e.g. Dylan, Cohen, Cave, Kendrick…"). Cross-checking usage data against the prompt text showed every heavy repeater was an example. The prompts were self-anchoring to the same names across every run — the model was doing exactly what it was told.
- Compounding: LLM training-data gravity pulls toward famous names (Baudelaire 7/10, Shakespeare 5/10, Aeschylus 4/10) even when not named in the prompt.

**Solutions Implemented**:
1. Designed a "tier-override" prompt approach attacking three distinct mechanisms:
   - **The Second Echo Principle** — explicit framing that the first name to surface is the reflex to bypass, the second name is the target.
   - **Default Moves to Avoid** — 15 named reflex pairings (Rilke for awe, Cohen for Davidic psalms, Amichai for Jerusalem, Celan for catastrophe, Kendrick for judgment, etc.) so the model recognizes its own reflex.
   - **Earned Canonical Slots** — 15 named heavy-repeater poets soft-capped at 2 combined uses across Pass 1 + Pass 2, usable only for genuinely uncanny fits.
   - **Tier-specification palette** — 18 traditions with explicit "past X → try these" redirections (e.g., American theater: past Shakespeare/O'Neill → Miller, Williams, Kushner, Parks, Churchill; hip-hop: past Kendrick → Mos Def, Rakim, Nas, MF DOOM, Saul Williams, Gil Scott-Heron).
   - **`*Default bypassed:*` cognitive-forcing line** required per verse cluster — model must explicitly name the canonical reflex it's avoiding. Pass 4 strips these lines before final output.

2. Created three new prompt templates at `docs/prompts_reference/`:
   - `literary echoes pass 1 - tier override.txt` (generation, 12-18 comparison target)
   - `literary echoes pass 2 - tier override.txt` (gap-fill, opens with a quota audit; enforces combined Pass 1+2 Earned Canonical Slot cap ≤ 2)
   - `literary echoes pass 4 - tier override.txt` (final reconstruction; strips `*Default bypassed:*` scaffolding and the Pass 2 audit block)
   - Pass 3 (verification) not modified — style-agnostic.

3. Split the Hebrew/Yiddish quota into two separate constraints: ≥1 medieval Hebrew/Andalusian + ≥1 modern Hebrew or Yiddish. Prevents a single Yiddish poem from satisfying the whole Hebrew slot.

4. Bumped target comparison count from 8-14 to 12-18 to compensate for higher Pass 3 rejection risk when the model is pushed past its training-data comfort zone.

**Testing** (manual, Gemini 3.1 Pro web UI — Pass 1 only):
- Ran on Psalms 48, 49, 50, 52. Compared side-by-side to existing old-prompt outputs.
- **Within-psalm variety**: dramatically improved. 13-14 authors per psalm vs 9-12 old. Non-Anglo-European-Hebrew representation (Persian, Chinese, Hindi, Arabic, Hungarian, Polish, Peruvian, Urdu, Yoruba…) went from near-zero to consistent and plural.
- **Aptness**: subjectively better on most verse clusters. Standout picks: Li Qingzhao's imperative to the wind for the Tarshish fleet (Ps 48:7-8); Różewicz's "I saw: / carts of chopped-up people" against "what we heard we have witnessed" (Ps 48:9); Zbigniew Herbert's "carry the city within himself on the roads of exile" for the walk-around-Zion verse (Ps 48:13-15); Rivka Miriam's "I put on the city, walls upon walls" (same cluster); Nicanor Parra's "God doesn't need your alms, just don't bust His balls" for the hungry-God mockery (Ps 50:12-13); Agi Mishol's "swollen liver of the geese" for the sacrifice rejection (same verse); Lu Xun's "eat people!" scrawled over Confucian morality for the covenant-hypocrite verse (Ps 50:18-20); Celan's "Psalm" ("Gelobt seist du, Niemand") as an earned canonical slot for Ps 50:21-23.
- **`*Default bypassed:*` lines worked as designed**: the labels (Shelley/Ozymandias, Keats/Grecian Urn, Rilke/First Elegy, Molière/Tartuffe, Calvino/Invisible Cities) were exactly the authors the OLD Pass 1 actually picked. Confirms the cognitive-forcing is doing real work, not just decorative.
- **Cross-psalm second-tier repetition emerged**: across just 3 new psalms (48, 49, 50), 7 authors repeated in 2 of 3 — Faiz Ahmed Faiz, César Vallejo, Abraham Ibn Ezra, Kabir, Saadi Shirazi, Frederick Douglass, Thomas A. Dorsey. The old first-tier canonical-gravity problem (Baudelaire 7/10, Cohen 7/10) was eliminated, but a new second-tier pattern is forming at a comparable rate. This confirms the session-start hypothesis: **prompt-craft moves the center of mass but cannot solve cross-psalm memory** — the model has no knowledge of what it used in the previous psalm.

**Plan pivot at end of session**:
- Original plan: build a standalone Python script that generates per-psalm prompts with exclusion lists, for the user to paste manually into Gemini (manual workflow).
- User decided to pivot: **incorporate the full 4-pass literary echoes workflow into the main pipeline as a `lit_echoes` agent** using Gemini 3.1 Pro API. Rolling exclusion from last N=4 psalms. Per-pass raw outputs logged separately for debuggability.
- Session 338 brief with full design and testing plan written to `NEXT_SESSION_BRIEF.md`.

**Also applied**: bumped Earned Canonical Slot cap from 1 → 2 (combined Pass 1 + Pass 2) in response to user feedback that single slot was too restrictive.

**Files Modified**:
- `docs/prompts_reference/literary echoes pass 1 - tier override.txt` (created)
- `docs/prompts_reference/literary echoes pass 2 - tier override.txt` (created)
- `docs/prompts_reference/literary echoes pass 4 - tier override.txt` (created)
- `docs/session_tracking/NEXT_SESSION_BRIEF.md` (rewrote with Session 338 plan)

**No code changes this session.** All work was prompt design and evaluation. Agent implementation deferred to Session 338.

---

## Session 336 (2026-04-21): Stabilize Aptos Fonts and Methodology Summary for DOCX

**Objective**: Strictly differentiate primary verse headings from inline Hebrew quotes to stabilize font rendering, and fix missing methodology pages on manual DOCX generation runs.

**Problems Identified**:
- Because Psalm 51 dropped the explicit *sof-pasuq* marker at the end of verses, the structural verse headings (6+ words) were incorrectly captured by the generic _split_long_hebrew_block chunker, forcing verses that should be rendered in Aptos into Times New Roman.
- The DOCX-only regeneration script mistakenly pointed to a deprecated file summary.json instead of the current pipeline_stats.json, causing the Methodology page to silently strip from manually regenerated documents.
- The previous text-based heuristic for distinguishing standalone inline quotes from primary verse headings broke consistently for multi-line LLM outputs.

**Solutions Implemented**:
1. Corrected scripts/run_docx_only.py to point to pipeline_stats.json, then gracefully fallback to summary.json if missing. 
2. Set up an explicit Boolean typing chain (is_verse_commentary -> is_verse_header) cascading down from _parse_verse_commentary to precisely target primary commentary block verse headings.
3. Updated _add_hebrew_block_paragraph to conditionally support an Aptos override if triggered by the flag.

**Files Modified**:
- scripts/run_docx_only.py - Pointed summary_json_file correctly to pipeline_stats.json.
- src/utils/document_generator.py - Rewrote logic across _add_hebrew_block_paragraph, _add_paragraph_with_soft_breaks, and _add_commentary_with_bullets to programmatically protect primary verses in Aptos.
---

## Session 335 (2026-04-21): Complete Fix Hebrew Verse Punctuation Alignment in DOCX

**Objective**: Complete the fix for Word BiDi rendering issue where trailing punctuation on verses erroneously appeared on the visual right edge, which still affected short continuous verses without sof-pasuq.

**Problems Identified**:
- In the previous session, although _is_hebrew_dominant was used to ensure LRO reverse parsing was applied for short inline verses, this check was critically missing in the _add_paragraph_with_soft_breaks handler function in document_generator.py and across multiple methods in combined_document_generator.py. This caused short formatting verse blocks like Ps 51:1 (3 words) to bypass reverse processing and leak punctuation to the wrong visual side.

**Solutions Implemented**:
1. Added or self._is_hebrew_dominant(line) inside the primary Hebrew check loop of _add_paragraph_with_soft_breaks within document_generator.py, effectively resolving the placement of trailing periods on brief verse extracts.
2. Formally propagated the _is_hebrew_dominant logic across the same parallel formatting functions in combined_document_generator.py to ensure cross-generator formatting stability.

**Files Modified**:
- src/utils/document_generator.py
- src/utils/combined_document_generator.py

---

## Session 334 (2026-04-21): Fix Hebrew Verse Punctuation Alignment in DOCX

**Objective**: Resolve a Word BiDi rendering issue where trailing punctuation on verses erroneously appeared on the visual right edge.

**Problems Identified**:
- Trailing periods on native RTL block paragraphs (long verse quotes) were visually rendering on the right side because Word natively parses punctuation without an explicit semantic direction sequence into neutral placement.
- Trailing periods on LTR short verse paragraphs were visually rendering on the right side because they bypassed `_is_hebrew_dominant` formatting blocks due to lacking the `sof-pasuq`, sending them to the legacy bare-Hebrew chunker which left trailing punctuation outside the reversing Left-To-Right Override block.

**Solutions Implemented**:
1. Added explicit RLM (`\u200F`) injection to `_add_hebrew_block_paragraph` when text trails in periods, colons, or semicolons, anchoring trailing dots natively to the left edge inside RTL paragraphs.
2. Modified the formatting sub-parser in `_add_nested_formatting_with_breaks` to check `_is_hebrew_dominant(part)` exactly like `_process_markdown_formatting` does, so standalone verses missing sof-pasuq uniformly reverse their textual strings completely instead of piecemeal.
3. Created `scripts/run_docx_only.py` to allow isolated regeneration of Word documents without re-running earlier pipeline modules like the Copy Editor.

**Files Modified**:
- `src/utils/document_generator.py` - Fixed punctuation and LRO bugs for rendering verse blocks and added `_is_hebrew_dominant` logic to the internal nested format loop.
- `scripts/run_docx_only.py` - New generic DOCX-only executor created for fast output iteration.

---

## Session 333 (2026-04-21): Verified Psalm 51 Pipeline Fixes

**Objective**: Verify that the Session 332 fixes properly addressed the Psalm 51 pipeline truncation and figurative curator issues.

**Solutions Implemented**:
1. Monitored the end-to-end processing of Psalm 51 (`scripts/run_enhanced_pipeline.py 51 --skip-macro`).
2. Confirmed that the `max_tokens=128000` increase on the Master Writer gave enough budget for Opus 4.7 to generate the full commentary for all 21 verses without the verse 8 truncation issue.
3. Verified the `cost_tracker` initialization fix in the `ResearchAssembler`, which restored the `FigurativeCurator`. This eliminated 82K characters of raw instance data from the research bundle and successfully restored the curated per-vehicle breakdown within the generated pipeline stats and the final DOCX methodology section.

**Files Modified**:
- (No code modifications this session; verified previous fixes)

---

## Session 332 (2026-04-21): Fix Psalm 51 Pipeline — Curator Bug, Token Limit, Input Bloat

**Objective**: Diagnose and fix three interconnected issues causing Psalm 51's truncated verse commentary, missing figurative vehicle breakdown, and inflated Master Writer input size.

**Problems Identified**:
- **Truncation**: Master Writer (Claude Opus 4.7 with adaptive thinking + max effort) hit the hard `max_tokens=64000` ceiling. ~34K tokens consumed by internal reasoning left insufficient budget for the full 21-verse commentary, causing a hard cutoff mid-sentence during verse 8.
- **Curator regression (Session 327)**: Commit `04b78e8` (April 18) changed `FigurativeCurator(verbose=False)` to `FigurativeCurator(verbose=False, cost_tracker=self.cost_tracker)` in `research_assembler.py:720`. But `self.cost_tracker` was never assigned as an instance attribute — the `cost_tracker` parameter is a local variable. This raised `AttributeError`, caught silently by the `try/except` block, disabling the curator for ALL pipeline runs since Session 327.
- **Input bloat**: Without the curator, raw figurative instances (118K chars) replaced curated output (36K chars) — **+82K chars** of prompt bloat. This inflated the Master Writer input from an expected ~280K to 407K chars, making token limit exhaustion much more likely.
- **Missing figurative breakdown**: `figurative_parallels_reviewed` in `pipeline_stats.json` was empty because the curator (which populates it) never ran. The bibliographical summary showed `120 total instances` but no per-vehicle breakdown.

**Root Cause Timeline**:
- March 28: Psalm 50 ran fine — curator created as `FigurativeCurator(verbose=False)` (no cost_tracker)
- April 18 (Session 327): commit added `cost_tracker=self.cost_tracker` — `AttributeError` → curator silently disabled
- April 21: Psalm 51 ran without curator → raw data flooded prompt → token limit hit → truncation

**Solutions Implemented**:
1. **Curator bug fix** (`research_assembler.py:720`): Changed `self.cost_tracker` → `cost_tracker` (use local parameter instead of non-existent instance attribute).
2. **Token limit increase** (`master_editor_v2.py:2204`): Changed `max_tokens` from `64000` to `128000`. Opus 4.7 supports up to 128K output tokens; this provides sufficient budget for both extended thinking and full verse commentary even for long psalms.

**Files Modified**:
- `src/agents/research_assembler.py` — Line 720: `self.cost_tracker` → `cost_tracker` (curator init fix)
- `src/agents/archive/master_editor_v2.py` — Line 2204: `max_tokens: 64000` → `128000`

**Verification Plan**: Re-run Psalm 51 pipeline with `--skip-macro` (triggered during this session). Expected:
- Research bundle contains `## Figurative Language Insights (Curated)` (not raw instances)
- Research bundle size drops from ~394K to ~280-300K
- Master Writer output covers all 21 verses without truncation
- `figurative_parallels_reviewed` populated with per-vehicle counts
- Bibliographical summary shows vehicle breakdown

---

## Session 331 (2026-04-19): Opus 4.7 Prompt Polish — Parenthetical Translations + Stray Quotes Around Hebrew

**Objective**: Stop Opus 4.7 from wrapping every English translation in parentheses (e.g., `אַל־יֶחֱרַשׁ ("let Him not be silent")`) — a regression vs. Opus 4.6 — and eliminate stray straight quotes around long Hebrew citations that orphan visually in DOCX output.

**Problems Identified**:
- After the Session 325 switch to Opus 4.7 as Master Writer, every Hebrew quotation in Psalm 50's output had its English translation in parens (`Hebrew ("English")`). Opus 4.6 hadn't done this. User preference: English in parens ONLY when the whole Hebrew+English unit is itself a parenthetical aside.
- Root cause: `MASTER_WRITER_PROMPT_V4` Rule 1 "CORRECT examples" at `master_editor.py:60-63` inconsistent — line 61 used the comma pattern (`Hebrew, "English"`) but lines 62-63 used the parens pattern (`Hebrew ("English")`). Opus 4.7 pattern-matched on the examples literally; Opus 4.6 inferred the intent better from adjacent language like "Use Hebrew as a parenthetical anchor."
- Related bug: Opus 4.7 sometimes wraps long Hebrew citations in straight double quotes (e.g., `"רָם וְנִשָּׂא דִּבֶּר וַיִּקְרָא אָרֶץ מְלֹא כָל הָאָרֶץ"`). In DOCX, BiDi line-wrapping often sets long Hebrew on its own line, orphaning the quotes as floating marks before and after the Hebrew block.
- Confirmed via `output/debug/master_writer_v4_response_psalm_50.txt` that the parentheses come straight from the Master Writer — not introduced by the Copy Editor.

**Solutions Implemented**:
1. **Rewrote Rule 1 in `MASTER_WRITER_PROMPT_V4`** with an explicit **Parentheses Rule (CRITICAL)** section that offers three acceptable patterns and explicitly forbids the Opus-4.7 default:
   - **Pattern A — FLOWING** (preferred for mid-sentence embedding): English in quotes in main clause, Hebrew in parens as anchor — e.g., `The plea "let Him not be silent" (אַל־יֶחֱרַשׁ) is the psalm's ironic engine.`
   - **Pattern B — APPOSITION**: `Hebrew, "English," ...` — e.g., `The psalm ends with יֵשַׁע אֱלֹקִים, "the salvation of God."`
   - **Pattern C — WHOLE UNIT PARENTHETICAL**: `(Hebrew, "English")` — used only when the apposition is genuinely an aside; no nested parens.
   - Added a rhythm test: "Read the sentence aloud with the Hebrew removed. If you have a stranded `("...")` fragment, you've defaulted to the forbidden annotation style — rewrite as A or B."
   - Rule covers Greek (LXX), Aramaic, Latin translations too.
2. **Added explicit "Never wrap source text in quotation marks" rule** to Rule 1 with a correct/incorrect pair using the Psalm 50 Kedushah example. The source script is already visually distinct; surrounding quotes orphan under BiDi line-wrapping.
3. **Fixed two matching STRONG examples** at `master_editor.py:306, 317` that still showed `Hebrew ('English', Deut 15:8)` — rewrote as `Hebrew, 'English' (Deut 15:8)`.
4. **Added `CopyEditor._strip_quotes_around_source_text`** static method (`copy_editor.py:742`) — regex strips matched-pair straight or curly quotes when the body contains at least one Hebrew (U+0590-U+05FF) or Greek (U+0370-U+03FF, U+1F00-U+1FFF) letter AND no ASCII Latin letters. Rejects mismatched pairings (e.g., `"` opening with `'` closing) to avoid false positives.
5. **Wired into `edit_commentary` as step 7b** (`copy_editor.py:323-329`) — runs after diff generation but before saving, so the copy-edit diff stays clean and shows only substantive LLM edits, not deterministic cleanup. Logs strip count.
6. **Archived `master_editor_v2.py` also updated** (`MASTER_EDITOR_PROMPT_V2`, `COLLEGE_EDITOR_PROMPT_V2`, `MASTER_WRITER_PROMPT`, `COLLEGE_WRITER_PROMPT`) for consistency even though those prompts are no longer wired into the production pipeline (production uses `master_editor.py:MASTER_WRITER_PROMPT_V4`, and `master_editor_si.py` inherits via `.replace()`).

**Verification**:
- Regex tested against 5 representative inputs:
  - ✓ Strips `"רָם וְנִשָּׂא...הָאָרֶץ"` (Psalm 50 Kedushah case)
  - ✓ Strips `"θεὸς θεῶν κύριος"` (pure Greek)
  - ✓ Strips `("אֱלֹקִים")` when Hebrew sits inside parens
  - ✗ Leaves `"I love יְהוָה"` untouched (mixed script)
  - ✗ Leaves `יֵשַׁע אֱלֹקִים, "the salvation of God"` untouched (Pattern B — English is what's quoted)
- User declined to re-run Psalm 50 for verification — effects will show on next pipeline run.

**Files Modified**:
- `src/agents/master_editor.py` — Rewrote Rule 1 in `MASTER_WRITER_PROMPT_V4` with the Parentheses Rule (3 patterns) + "never wrap source text in quotes" rule; fixed 2 STRONG examples at lines 306 and 317.
- `src/agents/copy_editor.py` — Added `_strip_quotes_around_source_text` static method; wired as post-processing step 7b in `edit_commentary`.
- `src/agents/archive/master_editor_v2.py` — Same Parentheses Rule applied to `MASTER_EDITOR_PROMPT_V2`, `COLLEGE_EDITOR_PROMPT_V2`, `MASTER_WRITER_PROMPT`, `COLLEGE_WRITER_PROMPT` for consistency (archived file, not in production path).

---

## Session 330 (2026-04-19): Concordance Entries Breakdown in DOCX Methods Section

**Objective**: Add per-query breakdown to the "Concordance Entries Reviewed" line in the DOCX methods section, matching the existing format used by "Figurative Concordance Matches Reviewed."

**Solutions Implemented**:
1. **Concordance breakdown string**: In all 3 formatters, replaced the bare total with a total + parenthesized per-query breakdown. Reads from `concordance_results` in `pipeline_stats.json` (dict of `query → count`). Filters out the legacy `total_results` key (used by older pipeline runs that didn't store per-query data). Output format: `13 (אלהי מעוזי (1); הר קדשׁך (3); ...)`.
2. **Divine names modifier**: All concordance search terms are now passed through `self.modifier.modify_text()` before display, ensuring divine names like יהוה are properly modified in the methods section output.
3. **Backward compatibility**: Legacy stats files (Psalms ≤42, 50) that only have `{"total_results": N}` display just the total with no breakdown — same as before.

**Files Modified**:
- `src/utils/document_generator.py` — Added concordance breakdown with divine names modification (single-psalm DOCX)
- `src/utils/combined_document_generator.py` — Same change (combined main+college DOCX)
- `src/utils/commentary_formatter.py` — Same change (markdown print-ready formatter)

---

## Session 328 (2026-04-18): Fix Displaced-Liturgical-Content Recovery for Opus 4.7 Headers

**Objective**: Diagnose and fix a Psalm 50 DOCX formatting bug where "Key verses" liturgical entries were misplaced under the verse-by-verse commentary section after the Opus 4.7 Master Writer upgrade.

**Problems Identified**:
- Psalm 50 DOCX showed the `Modern Jewish Liturgical Use → Key verses` subsection empty except for a one-sentence intro, while the bold `**Verse 1** (...) appears in Ashkenazi Yom Kippur...` entries (and 5 more like it) appeared above the first real verse commentary, rendered by the DocumentGenerator as a bogus "Verse 1" header with no content.
- Root cause traced through the pipeline: Master Writer output (Opus 4.7) places the entries correctly in the intro. Print-ready file preserves the structure. **Copy Editor displaces the content** — it moves the 6 bold verse entries out of `## Introduction` and into `## Verse-by-Verse Commentary` (separated by `---` from the real verse commentary that follows).
- A recovery routine for this displacement exists in `_extract_sections_from_copy_edited` in both pipeline scripts. It gates on `has_liturgical_marker AND has_key_verses_header`. The `has_key_verses_header` check used `re.search(r'####\s*Key Verse', ...)` — **case-sensitive**. The old Opus 4.6 header was `#### Key Verses and Phrases` (capital V), which matched as a substring; Opus 4.7 emits `#### Key verses` (lowercase v, faithfully following the prompt at `master_editor.py:255`), which does not match. Recovery branch never fired; displaced content stayed in the verses file; DOCX rendered incorrectly.

**Solutions Implemented**:
1. `scripts/run_enhanced_pipeline.py:226` — changed `re.search(r'####\s*Key Verse', intro_text)` to `re.search(r'####\s*Key\s+[Vv]erse', intro_text)` so both old and new header formats match.
2. `scripts/run_si_pipeline.py:229` — converted exact-string check `'#### Key Verses and Phrases' in intro_text` to the same regex `re.search(r'####\s*Key\s+[Vv]erse', intro_text)` for consistency with the enhanced pipeline.
3. `src/agents/copy_editor.py:818-832` — the displacement-warning check also hard-coded `#### Key Verses and Phrases`. Rewrote using `re.search(r'####\s*Key\s+[Vv]erse[^\n]*', corrected)` to capture whichever header variant is present and use `header_len = len(match.group(0))` for slicing. Warning message now includes the matched header string for clarity.
4. Re-ran the post-copy-edit extraction and DOCX regeneration on Psalm 50 without a new API call (copy-edited file already contained the data). Log confirmed: `RECOVERY: Detected displaced liturgical content (2,888 chars) at start of verse commentary. Moving back to introduction.` → `Liturgical content restored to introduction section`. Verified: `edited_intro.md` now ends with the 6 `**Verse N** (...)` liturgical entries after `#### Key verses`; `edited_verses.md` now starts cleanly with `**Verse 1**` on its own line (real commentary).

**Files Modified**:
- `scripts/run_enhanced_pipeline.py` — case-insensitive regex for "Key verses"/"Key Verses and Phrases" header detection in the displacement-recovery branch
- `scripts/run_si_pipeline.py` — same fix for the SI pipeline's copy of the extraction function
- `src/agents/copy_editor.py` — same fix for the post-edit displacement-warning check; capture header variant in the match object and use it for slicing + logging
- `output/psalm_50/psalm_050_edited_intro.md`, `psalm_050_edited_verses.md`, `psalm_050_commentary.docx` — regenerated via the fixed extraction path

---

## Session 327 (2026-04-18): Fix Pipeline Cost Accounting for GPT/Gemini Thinking Tokens

**Objective**: Implement all 5 fixes identified in Session 326's audit: 4 billing bugs, cost JSON persistence, and Master Writer thinking visibility.

**Solutions Implemented**:

1. **Fix 4 — Cost JSON persistence** (`run_enhanced_pipeline.py`, `run_si_pipeline.py`): Before printing the summary, both scripts now serialize `cost_tracker.to_dict()` to `output/psalm_NNN/psalm_NNN_cost.json`. Enables after-the-fact cost comparisons between runs.

2. **Fix 1 — `copy_editor.py` GPT reasoning tokens**: Extracted `reasoning_tokens = getattr(response.usage, 'reasoning_tokens', 0) or 0` in the GPT branch, stored as `usage_data['thinking_tokens']`, and passed as `thinking_tokens=usage_data.get('thinking_tokens', 0)` to `cost_tracker.add_usage()`. Claude branch unaffected (correctly passes 0).

3. **Fix 2 — `figurative_curator.py` never logged to tracker**: Added `cost_tracker=None` param to `__init__`, stored as `self.cost_tracker`. In `_call_llm`, after the local cost calculation, calls `self.cost_tracker.add_usage(model="gpt-5.4", ...)` if tracker provided. In `research_assembler.py` line 720, changed `FigurativeCurator(verbose=False)` to `FigurativeCurator(verbose=False, cost_tracker=self.cost_tracker)`.

4. **Fix 3 — `scripture_verifier.py` three silent sites**: Added `cost_tracker=None` to `filter_false_positives` (public wrapper), `_filter_via_haiku`, `_filter_via_gpt`, and `verify_citations_tooluse`. Each logs to `cost_tracker.add_usage()` after its API call. Tool-use verifier logs aggregated totals across all turns after the loop. Pipeline scripts (`run_enhanced_pipeline.py`, `run_si_pipeline.py`) updated to pass `cost_tracker=cost_tracker` at both call sites.

5. **Fix 5 — Master Writer thinking visibility** (`src/agents/archive/master_editor_v2.py`): Switched `_call_claude_writer` from `stream.text_stream` to full event iteration. Accumulates `thinking_chars` from `thinking_delta` events alongside response text. After stream closes, logs: `"Master Writer used ~N thinking tokens (included in the M output total)"`. `thinking_tokens=0` in `add_usage()` kept intentional — Anthropic folds thinking into `output_tokens`; passing it would double-bill.

**Files Modified**:
- `src/agents/copy_editor.py` — Fix 1: capture GPT reasoning_tokens and pass to cost_tracker
- `src/agents/figurative_curator.py` — Fix 2: add cost_tracker param and log usage
- `src/agents/research_assembler.py` — Fix 2 plumbing: pass cost_tracker to FigurativeCurator
- `src/utils/scripture_verifier.py` — Fix 3: add cost_tracker to 4 functions, log usage at all 3 sites
- `scripts/run_enhanced_pipeline.py` — Fix 3 plumbing + Fix 4 (cost JSON)
- `scripts/run_si_pipeline.py` — Fix 3 plumbing + Fix 4 (cost JSON)
- `src/agents/archive/master_editor_v2.py` — Fix 5: event-based stream iteration for thinking visibility

---

## Session 326 (2026-04-18): Audit of Pipeline Cost Accounting

**Objective**: Audit the enhanced + SI pipelines for places where LLM cost tracking silently drops reasoning/thinking tokens, and produce a clear implementation plan for the next session.

**Research**:
- Confirmed via Anthropic's [extended thinking docs](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) that `usage.output_tokens` on Claude API responses **already includes thinking tokens** (billed at output rate). So Claude call sites that pass `thinking_tokens=0` to `cost_tracker.add_usage()` are NOT billing bugs — billing stays accurate via `output_tokens × output_rate`.
- OpenAI GPT-5.x exposes `reasoning_tokens` as a SEPARATE field from `completion_tokens` — these must be passed explicitly or they're missing from billing.
- Google Gemini exposes `thoughts_token_count` as a SEPARATE field from `candidates_token_count` — same consideration as OpenAI.

**Problems Identified**:
- `src/agents/copy_editor.py:691` — GPT branch extracts `reasoning_tokens` at line 628 but doesn't pass them to `add_usage()`. Billing bug when `self.model` is GPT-5.x.
- `src/agents/figurative_curator.py` — Never calls `cost_tracker.add_usage()` at all. Constructed without a tracker at `src/agents/research_assembler.py:720`. Entire GPT-5.4 cost (with `reasoning_effort="high"`) is missing from the pipeline summary.
- `src/utils/scripture_verifier.py:1429` (`_filter_via_gpt`) — Never logs to `cost_tracker`. GPT-5.1 reasoning tokens invisible.
- `src/utils/scripture_verifier.py:1380` (`_filter_via_haiku`) — Never logs to `cost_tracker`.
- `src/utils/scripture_verifier.py:1674` (tool-use verifier, opt-in flag) — Never logs to `cost_tracker`.
- Both pipeline scripts — `cost_tracker.get_summary()` is `print()`-ed to stdout but never persisted as JSON, making after-the-fact run comparisons impossible.

**Solutions Implemented** (this session — planning only):
1. Wrote `docs/session_tracking/NEXT_SESSION_BRIEF.md` with a detailed, sequential implementation plan: punch list of 5 fixes, exact patterns to follow, files/lines to touch, and verification steps.
2. Added a prominent pointer to the brief at the top of `CLAUDE.md` so the next session picks it up immediately.
3. Recommended Claude Sonnet 4.6 for the implementation session (mechanical plumbing work, clear patterns already in the codebase — Opus is overkill).

**Files Modified**:
- `docs/session_tracking/NEXT_SESSION_BRIEF.md` — NEW: detailed implementation plan for Session 327
- `CLAUDE.md` — Added next-session pointer; bumped session number; updated recent-5 list; added brief to Reference Docs section
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — This entry

**Next session (327)**: Implement the 5 fixes in `NEXT_SESSION_BRIEF.md`. Expected output: 6–7 files modified, commit as "Session 327: Fix pipeline cost accounting for GPT/Gemini thinking tokens".

---

## Session 325 (2026-04-18): Master Writer on Opus 4.7 — Max Effort

**Objective**: Verify the recommended thinking configuration for Claude Opus 4.7 (now the Master Writer's default model) and tune it for maximum reasoning depth.

**Research**:
- Anthropic removed `budget_tokens` on Opus 4.7 — `thinking: {"type": "enabled", "budget_tokens": N}` returns a 400 error
- Adaptive thinking is the only supported thinking-on mode; interleaved thinking is auto-enabled with no beta header required
- A new `effort` parameter replaces `budget_tokens` with five tiers: `low`, `medium`, `high` (default), `xhigh` (Claude Code default), `max`
- Anthropic's internal evals: adaptive thinking "reliably outperforms extended thinking with a fixed budget_tokens" on bimodal and long-horizon tasks
- Recommended `max_tokens=64000` for high/xhigh/max effort — matches our existing setting

**Problems Identified**:
- Prior to this session, the Master Writer was running on adaptive + default (`high`) effort with no explicit `output_config`. For a long-form synthesis task, max effort is a better trade-off.
- Opus 4.6 callers (e.g., Macro Analyst) cannot receive `output_config` without error, so the change must be gated.

**Solutions Implemented**:
1. In `_call_claude_writer` (`src/agents/archive/master_editor_v2.py`), refactored the `messages.stream(...)` call to build a `stream_kwargs` dict
2. Added `stream_kwargs["output_config"] = {"effort": "max"}` conditionally when `"opus-4-7" in model_id`
3. Left `thinking={"type": "adaptive"}` unchanged (correct and only supported mode on 4.7)
4. Left `max_tokens=64000` unchanged (matches Anthropic's recommendation for max effort)

**Files Modified**:
- `src/agents/archive/master_editor_v2.py` — Added model-gated `output_config={"effort": "max"}` in `_call_claude_writer` streaming call

**Follow-ups / Watch-outs**:
- Max effort at 64k max_tokens will run hotter than plain adaptive. Monitor token usage on the first 1–2 psalms before a batch run.
- Requires a reasonably current `anthropic` Python SDK. If an `unexpected keyword` error surfaces, `pip install -U anthropic`.

---

## Session 324 (2026-04-17): Upgrade Master Writer to Claude Opus 4.7

**Objective**: Switch the Master Writer's default model from Claude Opus 4.6 to the newly released Claude Opus 4.7, keeping the Macro Analyst on Opus 4.6.

**Research**:
- Opus 4.7 released 2026-04-16; same per-token pricing ($5/$25 per MTok) but new tokenizer may increase token count 0–35%, especially on non-English text (Hebrew)
- Confirmed the DOCX methodology page reads the model string dynamically from `stats_data['model_usage']` — no code change needed for DOCX flow

**Solutions Implemented**:
1. Changed `master_editor_model` default from `"claude-opus-4-6"` to `"claude-opus-4-7"` in both `run_enhanced_pipeline.py` and `run_si_pipeline.py`
2. Updated argparse `choices` to `["claude-opus-4-7", "claude-opus-4-6"]` so 4.6 remains available as a fallback
3. Added `"claude-opus-4-7"` pricing entry to `cost_tracker.py` (same rates as 4.6)
4. Updated all documentation: CLAUDE.md, TECHNICAL_ARCHITECTURE_SUMMARY.md, scriptReferences.md, How to Run the Pipeline.txt

**Files Modified**:
- `scripts/run_enhanced_pipeline.py` — Default master editor model → `claude-opus-4-7`, updated choices
- `scripts/run_si_pipeline.py` — Same changes as enhanced pipeline
- `src/utils/cost_tracker.py` — Added `claude-opus-4-7` pricing entry
- `CLAUDE.md` — Updated model list and session info
- `docs/architecture/TECHNICAL_ARCHITECTURE_SUMMARY.md` — 6 edits: exec summary, flow diagram, Master Editor options, CLI flags, cost tracking, model table, key achievements
- `docs/session_tracking/scriptReferences.md` — master_editor.py description updated to Opus 4.7
- `Documents/How to Run the Pipeline.txt` — Clarified 4.6 is now the fallback option

---

## Session 323 (2026-04-14): Master Editor Outline Prompt Documentation

**Objective**: Archive the experimental paragraph outline prompt iteration for the master editor and restore the active production version.

**Changes Implemented**:
1. **Archived Experimental Prompt**: Saved the test prompt instructions (which forced the master editor to outline each paragraph's argument and its relationship to the thesis before writing) to `docs/archive/deprecated/OLD_master_editor_paragraph_outline_prompt.md`.
2. **Reverted Pipeline**: Used `git restore` on `src/agents/master_editor.py` to remove the outline instructions and return the production prompt to its prior state.

**Files Modified**:
- `docs/archive/deprecated/OLD_master_editor_paragraph_outline_prompt.md` — **[NEW]** Archived prompt text
- `src/agents/master_editor.py` — Reverted test changes via git restore

---

## Session 322 (2026-04-09): ASCII Hyphen BiDi Fix for DOCX Hebrew Processing

**Objective**: Fix two DOCX rendering bugs in Psalm 47 caused by ASCII hyphens (U+002D) being used as maqqaf substitutes in the edited verses markdown.

**Problems Identified**:
1. **Verse header maqqafs vanishing**: Hebrew verse lines like `כׇּל-הָעַמִּים תִּקְעוּ-כָף` had their hyphens silently dropped, producing `כׇּלהָעַמִּים תִּקְעוּכָף` (words missing spaces). This only affected Psalm 47 because its markdown uses ASCII hyphens (U+002D) while other psalms (46, 48, etc.) use actual Hebrew maqqaf (U+05BE).
2. **Inline Hebrew garbling**: Multi-word Hebrew like `מֶלֶךְ גָּדוֹל עַל-כׇּל-הָאָרֶץ` was only partially matched by `_reverse_bare_hebrew_segments` (3 of 5 words, stopping at the first `-`), leaving orphaned unreversed Hebrew that Word's BiDi algorithm garbled.

**Root Cause**: Three regex patterns in `document_generator.py` handled Hebrew maqqaf (U+05BE) but not ASCII hyphen (U+002D):
- `_split_into_grapheme_clusters`: base character class didn't include `-`, so hyphens were silently dropped during cluster extraction
- `_reverse_bare_hebrew_segments`: separator pattern didn't include `-`, so hyphen-separated words weren't recognized as part of the same Hebrew segment
- `_reverse_primarily_hebrew_line`: tokenizer didn't split on `-`, so hyphens were swallowed into Hebrew word tokens

**Solutions Implemented**:
1. Added `\-` to `_split_into_grapheme_clusters` base character class (line 92) — hyphens now preserved as their own grapheme cluster during reversal.
2. Added `\-` to `_reverse_bare_hebrew_segments` separator pattern (line 194) — multi-word Hebrew with ASCII hyphens now fully detected and reversed as a single segment.
3. Added `\-` to `_reverse_primarily_hebrew_line` tokenizer split pattern (line 312) — hyphens treated as word separators alongside semicolons, commas, etc.

**Files Modified**:
- `src/utils/document_generator.py` — Three regex updates (lines 92, 194, 312).

**Verification**: Regenerated Psalm 47 DOCX — both verse header hyphens and inline Hebrew now render correctly. Regenerated Psalm 46 DOCX as regression test (uses U+05BE maqqaf) — no issues.

---

## Session 321 (2026-04-09): Ellipsis BiDi Fix in DOCX Hebrew Block Detection

**Objective**: Fix garbled Hebrew in Psalm 49 DOCX where a 10-word Hebrew quotation containing a Unicode ellipsis (`…`, U+2026) was not detected as a long block and rendered inline with BiDi corruption.

**Problem Identified**:
- Psalm 49 Selichot passage: `הַחוֹשְׁבִים לְהַשְׁכִּיחַ שֵׁם קֹדֶשׁ הַנִּכְבָּד… זֶה דַּרְכָּם טוּבֵי עָם אִבָּד` — 10 Hebrew words, well above the 6-word threshold for block extraction.
- The Unicode ellipsis `…` (U+2026) was not in the `separator` regex of `_split_long_hebrew_block`, splitting the sequence into two 5-word halves — neither reaching the 6-word threshold.
- Both halves were individually reversed by `_reverse_bare_hebrew_segments` and LRO-wrapped, but Word's BiDi algorithm garbled the visual ordering between the two reversed segments and the intervening ellipsis.

**Solution Implemented**:
1. Added `\u2026` (horizontal ellipsis) to the `separator` character class in `_split_long_hebrew_block` — the full 10-word sequence is now detected as one long block and rendered as a standalone RTL paragraph.
2. Added `\u2026` to the `separator` character class in `_reverse_bare_hebrew_segments` as a fallback — ensures ellipsis-separated Hebrew is treated as a single segment for inline reversal too.

**Files Modified**:
- `src/utils/document_generator.py` — Two separator regex updates (lines 632, 194).

**Verification**: Regenerated Psalm 49 DOCX. The Selichot Hebrew quotation now renders as a properly formatted RTL block quote.

---

## Session 320 (2026-03-29): DOCX Formatting Fixes for Psalms 44, 49, and 50

**Objective**: Resolve three specific formatting issues in the DOCX outputs: displaced liturgical headers in Psalm 44, incorrect inline styling for a full verse quotation in Psalm 49, and improperly split block formatting for a punctuated Hebrew quotation in Psalm 50.

**Problems Identified**:
- Psalm 44: The recovery script for displaced liturgical content was strictly looking for `#### Key Verses and Phrases`, but the LLM output `#### Key Verses`, causing the recovery to silently fail and leave liturgical headers inside the verse commentary.
- Psalm 49: The `_split_long_hebrew_block` regex did not recognize the `׀` (paseq) mark or `׃` (sof-pasuq) as valid separators, causing a full verse quotation to be incorrectly extracted as a block quote and split into three pieces.
- Psalm 50: The same regex did not recognize standard punctuation (`!`, `?`, `—`, etc.), causing a long Bialik Hebrew quotation to be chopped into pieces, with only the middle piece receiving block-quote formatting.

**Solutions Implemented**:
1. Updated the key verses header detection in `run_enhanced_pipeline.py` to use a flexible regex (`r'####\s*Key Verse'`).
2. Expanded the `separator` regex in `document_generator.py` to include basic punctuation (`!`, `?`, `.`, `-`, `–`, `—`, `(`, `)`, `[`, `]`, `'`, `"`) as well as `\u05C0` (paseq) and `\u05C3` (sof-pasuq).
3. Verified the fixes by regenerating the docx files for Psalms 44, 49, and 50 (created local testing script `test_fix_50.py`).

**Files Modified**:
- `scripts/run_enhanced_pipeline.py` - Loosened the displaced liturgical recovery heuristic.
- `src/utils/document_generator.py` - Expanded the `separator` character class in `_split_long_hebrew_block`.

---

## Session 319 (2026-03-27): Fix Split Block Quote Formatting in DOCX

**Objective**: Fix DOCX formatting issue where long Hebrew quotations containing markdown bold markers (`**`) or poetry line-break markers (`/`) were split between inline format (Aptos 12) and block quote format (Times New Roman 13).

**Problems Identified**:
- `_split_long_hebrew_block` regex required 6+ consecutive Hebrew words, but `**` bold markers around `עַל־כֵּן` interrupted the sequence, splitting one quotation into two segments — only the longer segment was extracted as a block quote
- Same issue with `/` poetry line-break separator in a Yiddish quotation (Kadya Molodowsky passage)
- Extracted Hebrew blocks lost bold formatting because `**` markers were stripped without being rendered

**Solutions Implemented**:
1. Updated separator regex in `_split_long_hebrew_block` to allow `**` bold markers and `/` as valid separators between Hebrew words: `r'(?:[\s:;,/\u05BE]|\*{1,2})+'`
2. Updated `_add_hebrew_block_paragraph` to parse `**...**` markers and create separate bold/non-bold runs instead of a single plain run

**Files Modified**:
- `src/utils/document_generator.py` — Updated separator regex in `_split_long_hebrew_block`; added bold-aware run creation in `_add_hebrew_block_paragraph`

**Verification**: Regenerated Psalm 45 DOCX. Both "The Logic of Therefore" quotations and the Molodowsky Yiddish quotation now render as unified block quotes with bold preserved.

---

## Session 318 (2026-03-26): BiDi Double-Reversal Fix

**Objective**: Fix garbled Hebrew text in parentheses in Psalm 43's DOCX output — `(תְּפִלָּה לִשְׁלוֹם הַמְּדִינָה)` displayed with scrambled word order.

**Problems Identified**:
- `_reverse_bare_hebrew_segments()` double-processed Hebrew text that was already reversed and wrapped with LRO/PDF by the parenthesized Hebrew handler. The bare segment regex matched reversed Hebrew characters inside the LRO wrapper as a new 3+ word segment, reversing them a second time and producing nested `LRO(LRO…PDF)PDF` — garbled display in Word.
- `_add_paragraph_with_soft_breaks()` was missing the `_reverse_bare_hebrew_segments()` call that all other 4 BiDi code paths included.

**Solutions Implemented**:
1. Added placeholder protection to `_reverse_bare_hebrew_segments()`: existing `LRO…PDF` blocks are replaced with null-byte placeholders before the bare Hebrew regex runs, then restored after — preventing double-processing.
2. Added the missing `_reverse_bare_hebrew_segments()` call to `_add_paragraph_with_soft_breaks()`, matching the other code paths.

**Files Modified**:
- `src/utils/document_generator.py` — Placeholder protection in `_reverse_bare_hebrew_segments()` (+11 lines); added bare-segment call to `_add_paragraph_with_soft_breaks()` (+2 lines)

**Verification**: Diagnostic script confirmed single LRO/PDF wrapper (no nesting). Psalm 43 and Psalm 40 DOCX files regenerated successfully.

---

## Session 317 (2026-03-18): SI Pipeline Parity Update

**Objective**: Bring `run_si_pipeline.py` fully up to date with all improvements that had accumulated in `run_enhanced_pipeline.py`.

**Problems Identified**:
- SI pipeline had drifted behind the enhanced pipeline in 12+ areas over many sessions
- Latent bug: `extract_insights()` call in SI pipeline passed only 4 args (missing `macro_analysis`) — would crash if insights were ever enabled via `--include-insights`
- Concordance counting used old method (counting query headers vs summing actual result counts)
- Missing `--exclude-insights` / `--exclude-questions` flags (added in enhanced pipeline)
- No file existence guards on print-ready and Word doc steps
- Doc gen error handling used `.warning()` instead of `.error()` with traceback
- `tracker.mark_pipeline_complete()` called too late (after print-ready instead of before)
- Deprecated `--use-o1` flag and `gpt-5` model choice still present
- Duplicate print statements in startup section
- `skip_college` still in `is_resuming` check
- Torah Temimah missing from commentary patterns
- Docstring/comments for `_extract_sections_from_copy_edited` less detailed than enhanced

**Solutions Implemented**:
1. Ported concordance counting fix (sum actual result numbers from `(N results` headers)
2. Added Torah Temimah to commentary pattern list
3. Added `exclude_insights` / `exclude_questions` flags to function signature, argparse, write_commentary call, reader questions save logic, and Word doc question logic
4. Ported rich insight extractor with phonetic text from micro_analysis + `macro_analysis` as 5th param
5. Added file existence guards on print-ready (`edited_intro_file.exists() and edited_verses_file.exists()`) and Word doc steps
6. Upgraded doc gen error handling to `logger.error()` with `exc_info=True` + stdout print
7. Moved `tracker.mark_pipeline_complete()` before print-ready step (matching enhanced)
8. Removed deprecated `--use-o1` flag and `gpt-5` from `--master-editor-model` choices
9. Updated help text for skip-insights/questions; added Session 280 comment
10. Cleaned up duplicate print statements in startup section
11. Removed `skip_college` from `is_resuming` check
12. Ported enhanced docstring and inline comments for `_extract_sections_from_copy_edited`

**Intentionally kept different** (by-design SI distinctions):
- `MasterEditorSI` class (vs `MasterEditor`)
- Special instruction loading + `--special-instruction` arg
- `_SI` filename suffixes
- `special_instruction=` param in `write_commentary` call

**Files Modified**:
- `scripts/run_si_pipeline.py` — All 12 improvements ported from enhanced pipeline

**Verification**: Smoke test passed (`--smoke-test --skip-copy-editor --skip-word-doc`), syntax check passed.

---

## Session 316 (2026-03-18): Session Management Overhaul

**Objective**: Review and restructure session management system to reduce startup token cost and improve cross-session knowledge carry-over for both Claude Code and Gemini.

**Problems Identified**:
- CLAUDE.md and PROJECT_STATUS.md had ~60% content overlap, wasting tokens every session
- PROJECT_STATUS.md was 15KB, bloated with frozen feature documentation from sessions 211-227
- IMPLEMENTATION_LOG.md was 153KB (sessions 241-315), never archived since session 200
- No Claude Code persistent memory existed — every session started cold
- Session number inconsistency (header said 315, body said 314)
- Stale `IMPLEMENTATION_LOG.md_content` fragment lying around

**Solutions Implemented**:
1. **Archived IMPLEMENTATION_LOG sessions 241-299** to `docs/archive/documentation_cleanup/IMPLEMENTATION_LOG_sessions_241-299_2026-03-18.md`. Active log now contains sessions 300+ only (153KB → 44KB).
2. **Created FEATURE_ARCHIVE.md** — moved detailed stable feature docs out of PROJECT_STATUS.md (4.5KB, read-on-demand).
3. **Slimmed PROJECT_STATUS.md** to stable reference (15KB → 3.5KB): pipeline phases, active features, databases, doc links. No longer read at startup.
4. **Rewrote CLAUDE.md as single startup doc** (5.5KB → 4KB): session number, last 5 sessions (3-line summaries), quick commands, key dirs, end-of-session checklist. Works for both Claude Code (auto-loaded) and Gemini (copy-paste via SESSION_PROMPTS.md).
5. **Updated SESSION_PROMPTS.md**: Gemini start prompt now says "read CLAUDE.md". End-of-session checklist references CLAUDE.md as primary update target.
6. **Created Claude Code persistent memory** (`MEMORY.md`): documents the new session management system and key project patterns.
7. **Deleted stale fragment** `IMPLEMENTATION_LOG.md_content`.

**Results**: Startup token cost reduced ~80% (20.5KB → 4KB). Single source of truth for session number. System works for both Claude Code and Gemini.

**Files Modified**:
- `CLAUDE.md` — Complete rewrite as compact single startup doc
- `docs/session_tracking/PROJECT_STATUS.md` — Slimmed to stable reference only
- `docs/session_tracking/SESSION_PROMPTS.md` — Updated for new system
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — Archived 241-299, updated header
- `docs/session_tracking/FEATURE_ARCHIVE.md` — New file, extracted from PROJECT_STATUS
- `docs/archive/documentation_cleanup/IMPLEMENTATION_LOG_sessions_241-299_2026-03-18.md` — New archive
- `docs/session_tracking/IMPLEMENTATION_LOG.md_content` — Deleted (stale fragment)

---

## Session 315 (2026-03-18): Divine Name Normalization & Citation Difference Accuracy

**Objective**: Fix citation verifier to recognize programmatic divine name modifications (geniza-style) and improve the accuracy of "Likely issue" diagnostic messages.

**Problems Identified**:
- Psalm 22:2 `קֵלִי קֵלִי` was flagged as a misquote, but it's actually the divine name modifier's output for `אֵלִי אֵלִי` — the verifier lacked reverse mappings for El/Eli, Shaddai, and Eloah divine name patterns
- Existing `אלק` → `אלה` reverse mapping only worked on unvoweled Hebrew (consecutive consonants), failing on voweled forms like `אֱלֹקֵינוּ`
- Unicode diacritics ordering differences (dagesh+kamatz vs kamatz+dagesh) caused false substring mismatches even after correct normalization
- "Likely issue" message always said "Word(s) appear more times in quote than in actual verse" even when the real issue was word substitution, conjugation change, or word reordering
- GPT-5.1 judge annotations appended to `normalized_quoted` polluted the `_describe_difference()` analysis

**Solutions Implemented**:
1. Added reverse divine name mappings to `_DIVINE_NAME_PATTERNS`: `קֵלִי` → `אֵלִי`, `קֵל` → `אֵל`, `שקי` → `שדי`, `אלוק` → `אלוה`
2. Fixed `אלק` → `אלה` pattern to allow diacritics between consonants (voweled Hebrew support)
3. Added NFC Unicode normalization to `_normalize_hebrew()` — resolves diacritics ordering inconsistencies
4. Rewrote difference detection in `_describe_difference()`: distinguishes "word(s) not found in verse" from genuinely doubled words; strips `[GPT-5.1: ...]` annotations before analysis

**Results**:
- Psalm 42: 4 issues → 3 issues (Psalm 22:2 divine name false positive eliminated)
- Issue 3 (Ps 18:32): `אֱלֹקֵינוּ` now properly normalized, only `בִּלְעֲדֵי` flagged as unfound
- All "Likely issue" messages now accurately describe the problem
- Psalm 41 regression test passes (7 issues unchanged)

**Files Modified**:
- `src/utils/scripture_verifier.py` — Added divine name reverse mappings, NFC normalization, fixed voweled `אלק` pattern, improved `_describe_difference()` with annotation stripping and accurate word categorization

---

## Session 314 (2026-03-17): GPT Filter Default, End-to-End Citation Fix Verified

**Objective**: Make the GPT-5.1 false-positive filter the default for citation verification across all pipeline runners, and run a full end-to-end test confirming all 5 planted errors in Psalm 41 are detected and corrected.

**Changes Implemented**:
1. **GPT-5.1 filter now default**: Added `--gpt-filter` (default=True) and `--no-gpt-filter` flags to `run_enhanced_pipeline.py`, `run_si_pipeline.py`, and `run_scripture_verifier.py`. The GPT-5.1 judge runs automatically on citation mismatches; `--haiku-filter` remains as a cheaper alternative. `--no-gpt-filter` disables the default filter entirely.
2. **Fixed standalone verifier `--fix` bug**: The `fix_prompt` generated by `format_fix_prompt()` was never passed to `edit_commentary()`. Added `supplementary_prompt=fix_prompt` to the copy editor call.
3. **End-to-end verification**: Ran citation verifier + copy editor on Psalm 41 print-ready file. Results:
   - Regex verifier found 7 issues; GPT-5.1 filtered 2 false positives, keeping all 5 genuine errors ($0.039)
   - Copy editor (GPT-5.4) corrected all 5 citation errors, clearly tagged `[CITATION FIX]` in changes file ($0.49)
   - Total pipeline cost: $0.53
   - All corrections verified accurate: Gen 27:36 conjugation, Ex 20:7 missing word, 2 Chr 13:7 doubled word, Ps 55:13 truncated noun, 2 Sam 7:29 missing בֵּית

**Test Results — Psalm 41 End-to-End**:
| Stage | Issues | Cost |
|-------|--------|------|
| Regex verifier | 7 (5 genuine + 2 FP) | $0.000 |
| GPT-5.1 filter | 5 kept, 2 filtered | $0.039 |
| Copy editor fix | 5/5 corrected + 6 editorial changes | $0.490 |

4. **DOCX model attribution**: Added `citation_filter` to `track_model_for_step()` in both pipeline runners. Added "Citation Verifier Filter" line to Models Used section in both `document_generator.py` and `combined_document_generator.py`. Also added missing "Copy Editor" line to `combined_document_generator.py`.
5. **Documentation updates**: Updated `TECHNICAL_ARCHITECTURE_SUMMARY.md` (added Step 4½ to flow diagram, GPT-5.4 to model list, citation verifier to enhancements), `scriptReferences.md` (updated descriptions for all 3 scripts).

**Files Modified**:
- `scripts/run_enhanced_pipeline.py` — Added `--gpt-filter` (default), `--no-gpt-filter`; updated filter logic; added `citation_filter` model tracking
- `scripts/run_si_pipeline.py` — Same changes as above
- `scripts/run_scripture_verifier.py` — Added `--gpt-filter` (default), `--no-gpt-filter`; fixed `--fix` bug (supplementary_prompt not passed)
- `src/utils/document_generator.py` — Added "Citation Verifier Filter" to Models Used section
- `src/utils/combined_document_generator.py` — Added "Citation Verifier Filter" and "Copy Editor" to Models Used section
- `docs/architecture/TECHNICAL_ARCHITECTURE_SUMMARY.md` — Added Step 4½ citation verifier to flow, GPT-5.4 to model list, verifier to enhancements
- `docs/session_tracking/scriptReferences.md` — Updated descriptions for pipeline runners and verifier script
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — This entry
- `docs/session_tracking/PROJECT_STATUS.md` — Session 314 entry

---

## Session 313 (2026-03-17): Citation Verifier — GPT-5.1 Judge, Precise Difference Hints

**Objective**: Test the citation verifier against Psalm 41's 5 known errors, fix the `_describe_difference` hint noise, and add GPT-5.1 as a smarter false-positive filter alternative to Haiku.

**Problems Identified**:
- `_describe_difference()` generated noisy hints — listed trailing verse words as "missing from middle" (e.g., Ex 20:7 hint included 5 unrelated words after `אֱלֹהֶיךָ`). This confused Haiku into filtering real errors.
- Doubled-word errors (e.g., `רֵקִים רֵקִים` in 2 Chr 13:7 when verse has one `רֵקִים`) were completely undetected.
- Haiku judge was too aggressive: even with improved prompt, it filtered Ex 20:7 (a genuine missing-word error) because the English translation nearby included the missing word.

**Solutions Implemented**:
1. **Fixed `_describe_difference()`**: Replaced buggy walk-through (which never turned off `in_quote` flag, causing all trailing words to be reported) with greedy left-to-right word alignment. Now reports only words between matched positions. Ex 20:7 hint: `Missing word(s) from middle of quote: אֱלֹהֶיךָ` (was: `אֱלֹהֶיךָ כִּי יְנַקֶּה אֵת אֲשֶׁר יִשָּׂא שְׁמוֹ`).
2. **Added doubled-word detection**: New check using `Counter` to detect words appearing more times in the quote than in the actual verse. Catches 2 Chr 13:7 (`רֵקִים` doubled).
3. **Strengthened Haiku judge prompt**: Replaced generic partial-quote guidance with numbered "AUTOMATED ANALYSIS HINTS" section — concrete examples for middle-word drops, doubled words, and conjugation differences with explicit DEFAULT verdicts.
4. **Added GPT-5.1 false-positive filter** (`--gpt-filter`): Uses GPT-5.1 with `reasoning.effort=medium` as an alternative to Haiku. Refactored `filter_false_positives()` into shared helpers (`_build_judge_pairs`, `_apply_judgments`) with separate `_filter_via_haiku` and `_filter_via_gpt` backends.

**Test Results — Psalm 41 (5 known errors)**:
| Filter | Real errors kept | False positives filtered | Cost |
|--------|:---:|:---:|---:|
| Regex only | 5/5 + 2 FP | — | $0.000 |
| Haiku (improved) | 4/5 (misses Ex 20:7) | 3 (1 wrong) | $0.007 |
| **GPT-5.1** | **5/5** | **2 (both correct)** | **$0.047** |

**Next Session Plan**: (1) Make `--gpt-filter` the default in pipeline runners, (2) full end-to-end test: run citation verifier + copy editor on Psalm 41 print-ready file to confirm all 5 errors get corrected and appear in the copy editor changes file.

**Files Modified**:
- `src/utils/scripture_verifier.py` — Fixed `_describe_difference()` (precise alignment, doubled-word detection), strengthened `_HAIKU_JUDGE_SYSTEM` prompt, refactored `filter_false_positives()` with `model` param, added `_filter_via_gpt()`, `_build_judge_pairs()`, `_apply_judgments()`
- `scripts/run_scripture_verifier.py` — Added `--gpt-filter` flag, unified filter invocation for both Haiku and GPT backends

---

## Session 312 (2026-03-17): Haiku Tool-Use Citation Verifier Architecture

**Objective**: Build a tool-use verification architecture where Haiku identifies all citations, calls a DB lookup tool to retrieve actual verse text, and the system compares them programmatically. Goal: eliminate regex pattern coverage gaps.

**Architecture Explored**:
Three approaches were tested and compared on Psalm 41 and Psalm 22:

1. **Pure Haiku comparison** (v1): Haiku extracts citations via tool-use, looks up verses, AND judges matches itself. Result: $0.21/psalm, found only 1/4 genuine errors. Haiku is unreliable at consonantal Hebrew comparison — too lenient.

2. **Hybrid approach** (v2, final): Haiku extracts citations via tool-use → Python does programmatic comparison (existing `_normalize_hebrew` + `_words_match`) → Haiku filters false positives. Result: $0.03-0.04/psalm, found 2-3 genuine errors.

3. **Regex + Haiku filter** (existing, Session 310): Regex patterns A/B/C/D extract citations → programmatic comparison → Haiku filters FPs. Result: $0.003/psalm, found 4 genuine errors.

**Key Findings**:
- Haiku's citation extraction is unreliable: it misses some citations (Ex 20:7, 2 Sam 7:29 in Psalm 41; 4 citations in Psalm 22) and occasionally fabricates Hebrew text that doesn't appear in the commentary (Ps 7:5 hallucination in Psalm 41).
- Haiku is great at judging mismatches (false positive filtering) but bad at extracting Hebrew exactly.
- Prompt caching (`cache_control: ephemeral`) reduced tool-use cost from $0.21 to $0.04 by avoiding re-sending the full commentary each turn.
- The regex approach remains the better primary verifier: it's free, faster (<1s vs 65-80s), and catches more genuine errors.

**Implementation**:
1. `verify_citations_tooluse()` in `scripture_verifier.py`: Full hybrid tool-use verifier with prompt caching, batched tool calls, programmatic comparison, and optional Haiku FP filter.
2. `--tooluse-verify` flag added to `run_enhanced_pipeline.py`, `run_si_pipeline.py`, and `run_scripture_verifier.py`. Runs alongside the regex verifier and merges results (deduplication by reference).
3. `test_haiku_tooluse_verifier.py` test script with comparison output.

**Test Results — Psalm 41**:
| Approach | Genuine Errors | False Positives | Cost | Time |
|----------|---------------|-----------------|------|------|
| Regex only | 4 genuine + 3 FP | 3 | Free | <1s |
| Regex + Haiku filter | 4 genuine | 0 | $0.003 | ~5s |
| Tool-use hybrid | 2 genuine + 1 fabricated | 1 | $0.038 | 65s |

**Test Results — Psalm 22**:
- Tool-use: 2 issues (both also found by regex), 0 novel finds
- Regex: 6 issues (4 additional not caught by tool-use)

**Conclusion**: The tool-use architecture is implemented and integrated as an optional supplementary mode. The regex+filter approach ($0.003/psalm) remains the recommended default. Tool-use adds coverage in theory but Haiku's extraction reliability needs to improve before it can be a primary verifier.

**Files Modified**:
- `src/utils/scripture_verifier.py` — Added `_TOOLUSE_EXTRACT_SYSTEM`, `_TOOLUSE_TOOLS` (lookup_verse, report_citations), `verify_citations_tooluse()` with prompt caching and hybrid comparison
- `scripts/test_haiku_tooluse_verifier.py` — **[NEW]** Tool-use verifier test script with regex comparison
- `scripts/run_enhanced_pipeline.py` — Added `--tooluse-verify` flag and tool-use integration in Step 5a½
- `scripts/run_si_pipeline.py` — Same `--tooluse-verify` integration
- `scripts/run_scripture_verifier.py` — Added `--tooluse-verify` flag with merge logic
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — This entry
- `docs/session_tracking/PROJECT_STATUS.md` — Session 312 entry

---

## Session 311 (2026-03-17): Citation Verifier — Pattern D, Ellipsis Fragments, Normalization Fixes

**Objective**: Test the citation verifier against Psalm 41 with user-planted errors in verses 7, 10, and 13, then fix the gaps revealed by the test.

**Problems Identified**:
- The verifier only caught citations in parenthetical format `(Book Ch:V)`. Inline references like `2 Samuel 7:29 —` and `Psalm 55:13–14, ...` were invisible (no Pattern D).
- Ellipsis-separated Hebrew fragments (e.g., `כִּי לֹא אוֹיֵב... לֹא מְשַׂ עָלַי הִגְדִּיל...`) were treated as a single string and not verified per-fragment.
- The Haiku FP filter incorrectly filtered genuine errors (Ex 20:7, 2 Sam 7:29) because the `_describe_difference()` hint function failed: the Tetragrammaton `יְהֹוָה` (with vowels) didn't match the normalized `יהוה` (from `ה׳`), and meteg (U+05BD) caused word mismatches like `שֵׁם` ≠ `שֵֽׁם`.
- `Psalm` (singular) was missing from `_BOOK_ABBREVS`, so `Psalm 55:13` couldn't resolve to "Psalms" in the database.

**Solutions Implemented**:
1. **Pattern D: Forward inline citation extraction** (`scripture_verifier.py`): New `_CITATION_FORWARD_RE` regex and `_extract_hebrew_after_citation()` function. Matches non-parenthetical references like `2 Samuel 7:29 — Hebrew...` or `Psalm 55:13–14, ...Hebrew...`. Includes forward intervening-citation check, early-verify logic (short matching phrase near citation prevents false flagging of distant phrases), and parenthetical exclusion to avoid overlap with Patterns A/B/C.
2. **Ellipsis fragment splitting** (`scripture_verifier.py`): New `_split_ellipsis_fragments()` splits extracted Hebrew on `...`/`…` into independent fragments, each verified separately against the cited verse. Catches truncated words like `מְשַׂ` (should be `מְשַׂנְאִי`) within multi-fragment quotes.
3. **Divine name normalization fix** (`scripture_verifier.py`): Added Tetragrammaton pattern `יְהֹוָה` → `יהוה` with any diacritics between consonants, so the full voweled form normalizes to the same consonantal form as `ה׳`. This makes `_describe_difference()` correctly detect missing words in citations containing the divine name.
4. **Meteg stripping** (`scripture_verifier.py`): Added U+05BD (meteg/stress mark) to the stripped characters in `_normalize_hebrew()`, preventing false word mismatches like `שֵׁם` ≠ `שֵֽׁם`.
5. **Book name fix**: Added `"Psalm": "Psalms"` to `_BOOK_ABBREVS` for singular form resolution.
6. **Haiku prompt improvements** (`scripture_verifier.py`): Strengthened system prompt to flag "Missing word(s) from middle of verse" as typically GENUINE_ERROR. Added automated `_describe_difference()` output as a hint in each pair sent to Haiku.

**Test Results — Psalm 41 (regex-only, 6 issues)**:
- Gen 27:36 conjugation error: CAUGHT (existing)
- Ex 20:7 missing `אֱלֹהֶיךָ`: CAUGHT (existing)
- Ps 55:13 truncated `מְשַׂנְאִי` → `מְשַׂ`: CAUGHT (NEW, Pattern D + ellipsis fragments)
- 2 Sam 7:29 missing `בֵּית`: CAUGHT (NEW, Pattern D)
- Ps 72:18-19 piyyut: flagged (FP, Haiku filters correctly)
- Jer 20:10 plene/defective spelling: flagged (FP, Haiku filters correctly)

**Next Session**: Build Haiku tool-use verification architecture — Haiku identifies all citations, calls DB lookup tool, then judges matches. Eliminates regex pattern coverage gaps entirely (~$0.02/psalm).

**Files Modified**:
- `src/utils/scripture_verifier.py` — Added Pattern D (`_CITATION_FORWARD_RE`, `_extract_hebrew_after_citation`, forward-verify loop with intervening-citation check and early-verify), `_split_ellipsis_fragments()`, Tetragrammaton normalization, meteg stripping, `"Psalm"` book name, Haiku prompt improvements with difference hints
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — This entry
- `docs/session_tracking/PROJECT_STATUS.md` — Session 311 entry
- `docs/session_tracking/scriptReferences.md` — Updated verifier description

---

## Session 310 (2026-03-17): Hybrid Haiku Citation Filter & Verifier Improvements

**Objective**: Explore using Claude Haiku 4.5 to improve citation verification accuracy by filtering false positives, and fix two underlying verifier issues (report contamination, loose consonantal matching).

**Problems Identified**:
- The regex verifier produced false positives when piyyut/liturgical Hebrew appeared near editorial citations in different clauses (e.g., Ps 72:18-19 in Psalm 41 — the regex associated piyyut text with a later editorial reference).
- Previously-appended verification reports were embedded in print-ready files. When the verifier re-read the file, it matched citations inside its own old report ("report contamination"), producing phantom errors like the Ex 20:7 issue.
- Pure consonantal substring matching was too loose: `עקבני` (from `עֲקָבַנִי`) passed as a substring of `ויעקבני` (from `וַיַּעְקְבֵנִי`), missing the Gen 27:36 conjugation error.

**Solutions Implemented**:
1. **Hybrid Haiku false-positive filter** (`scripture_verifier.py`): New `filter_false_positives()` function sends regex verifier mismatches to Claude Haiku 4.5 with surrounding context. Haiku classifies each as GENUINE_ERROR, FALSE_POSITIVE, or MINOR. Cost: ~$0.002/psalm. Activated via `--haiku-filter` flag on standalone runner and both pipeline runners.
2. **Report contamination fix** (`scripture_verifier.py`): New `_strip_appended_reports()` strips any "SCRIPTURE CITATION CHECK" block from the text before analysis, preventing the verifier from re-reading its own old output.
3. **Word-level consonantal matching** (`scripture_verifier.py`): New `_words_match()` replaces pure substring check — each quoted consonantal word must appear as a *complete* word in the actual verse, in sequence. Catches conjugation mismatches (e.g., `עקבני` vs `ויעקבני`) while still passing legitimate vowel-pointing differences.
4. **Pipeline integration**: Added `--haiku-filter` argument to `run_enhanced_pipeline.py`, `run_si_pipeline.py`, and `run_scripture_verifier.py`. Added Claude Haiku 4.5 pricing to `cost_tracker.py`.

**Prototype Exploration — Full Haiku Extraction (test_haiku_verifier.py)**:
- Also tested a two-step approach where Haiku extracts ALL citations (Step 1) and judges mismatches (Step 2). Cost: ~$0.023/psalm.
- Haiku extraction eliminated false positives perfectly but risked silently "correcting" quoted Hebrew during extraction (e.g., adding the missing `אֱלֹהֶיךָ` to Ex 20:7).
- The hybrid approach (regex extraction + Haiku judgment) was chosen as the better architecture: cheaper ($0.002 vs $0.023), no extraction risk, and the regex catches all citation patterns programmatically.

**Test Results — Psalm 41 (hybrid)**:
- Ps 72:18-19 false positive: FILTERED by Haiku (correctly identified piyyut/editorial mismatch)
- Gen 27:36 conjugation error: KEPT by Haiku (correctly identified verb form mismatch as genuine)
- Ex 20:7 report contamination: ELIMINATED by `_strip_appended_reports()` (was never a real error)
- Batch test (Ps 22, 34): Haiku correctly filtered 3 additional false positives ($0.0036 total)

**Files Modified**:
- `src/utils/scripture_verifier.py` — Added `_strip_appended_reports()`, `_words_match()`, `filter_false_positives()`; replaced consonantal substring with word-level match in both Pattern A/B and Pattern C paths
- `src/utils/cost_tracker.py` — Added `claude-haiku-4-5-20251001` pricing
- `scripts/run_scripture_verifier.py` — Added `--haiku-filter` flag and `filter_false_positives` integration
- `scripts/run_enhanced_pipeline.py` — Added `--haiku-filter` flag and Step 5a½ Haiku filter integration
- `scripts/run_si_pipeline.py` — Same `--haiku-filter` integration
- `scripts/test_haiku_verifier.py` — **[NEW]** Prototype exploration script (two-step Haiku extraction + judgment)
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — This entry
- `docs/session_tracking/PROJECT_STATUS.md` — Session 310 entry
- `docs/session_tracking/scriptReferences.md` — Updated verifier descriptions

---

## Session 309 (2026-03-17): Citation Verifier Refinements & Copy Editor Integration Hardening

**Objective**: Make the citation verifier's output safe for copy editor consumption (avoiding false-positive overreaction), fix leaked instructions in DOCX, add Pattern C citation extraction, and test pipeline end-to-end on Psalm 41.

**Problems Identified**:
- The `format_fix_prompt()` used commanding language ("FIX THESE FIRST") that primed the copy editor into an overly aggressive correction posture, producing more changes than necessary.
- The copy editor echoed the supplementary citation-check instructions verbatim into its output, which then appeared in the generated DOCX as visible content.
- The verifier only detected Hebrew quotations that appear *before* a citation parenthetical (Patterns A/B). A common format — Hebrew text *inside* the parenthetical after a colon, e.g. `(Gen 27:36: עֲקָבַנִי זֶה פַעֲמַיִם, "...")` — was invisible (Pattern C, found in 18 psalms).
- The standalone `run_scripture_verifier.py` defaulted to `copy_edited.md` over `print_ready.md`, which masked errors already corrected by the copy editor.

**Solutions Implemented**:
1. **Softened citation fix prompt** (`scripture_verifier.py`): Replaced "SCRIPTURE CITATION ERRORS DETECTED — FIX THESE FIRST" with "SCRIPTURE CITATION CHECK (automated — apply with judgment)" plus methodology disclaimer explaining false-positive scenarios (liturgical adaptations, allusions, vowel differences). Added instruction to prefix citation-driven corrections with `[CITATION FIX]` in the Changes section.
2. **Strip echoed supplementary prompt** (`copy_editor.py`): Added `_strip_echoed_supplementary()` method that detects and removes any "SCRIPTURE CITATION CHECK" text the LLM echoes into its output, called between LLM response and `_split_changes()`.
3. **Pattern C citation extraction** (`scripture_verifier.py`): Added `_CITATION_INLINE_RE` regex and `_extract_hebrew_from_inline()` helper for citations with Hebrew inside parentheticals. Runs as a second pass in `verify_citations()` — existing Pattern A/B logic untouched. Includes same self-quote filter and MIN_HEBREW_WORDS threshold.
4. **Fixed standalone runner default** (`run_scripture_verifier.py`): Changed file priority from copy_edited → print_ready to print_ready → copy_edited, matching pipeline Step 5a½ behavior.

**Test Results — Psalm 41**:
- Copy editor correctly fixed Ex 20:7 misquote (tagged `[CITATION FIX]`), left false positive alone, and independently caught Gen 27:36 conjugation error.
- DOCX output clean — no leaked instructions.
- Pattern C tested across 15 psalms: zero regressions, new legitimate catches in Psalms 5, 7, 34 (paraphrases, spelling, word reordering).

**Files Modified**:
- `src/utils/scripture_verifier.py` — Softened `format_fix_prompt()` with methodology disclaimer and `[CITATION FIX]` tag instruction; added `_CITATION_INLINE_RE` regex, `_extract_hebrew_from_inline()`, and Pattern C pass in `verify_citations()`
- `src/agents/copy_editor.py` — Added `_strip_echoed_supplementary()` to remove echoed citation instructions from LLM output
- `scripts/run_scripture_verifier.py` — Changed default input file priority to print_ready over copy_edited
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — This entry
- `docs/session_tracking/PROJECT_STATUS.md` — Session 309 entry

**Next Session Consideration**: Evaluate whether using Haiku to identify quotations, launch DB searches, and filter false positives would improve citation verification accuracy beyond the current regex approach.

---

## Session 308 (2026-03-17): Scripture Citation Verifier

**Objective**: Build a zero-LLM-cost scripture citation verifier to catch misquoted Hebrew passages, and integrate it into the pipeline to feed corrections to the copy editor.

**Problems Identified**:
- Psalm 41 commentary contained a misquote from Ex 20:7 — `לֹא תִשָּׂא אֶת שֵׁם ה׳ לַשָּׁוְא` is missing `אֱלֹהֶיךָ`. The writer LLM dropped the word and the copy editor didn't catch it.
- Initial verifier had high false-positive rate (19 issues) due to greedy regex, vowel pointing differences, self-quotes, and shared Hebrew phrases matching multiple citations.

**Solutions Implemented**:
1. **`src/utils/scripture_verifier.py`** (new, ~690 lines): Regex-based citation extraction, word-level Hebrew phrase detection, text normalization (cantillation stripping, divine name variants `ה׳`→`יהוה`, `אלק`→`אלה`), substring matching with consonantal-only fallback.
2. **False-positive mitigations** (7 techniques across 5 iterations): MIN_HEBREW_WORDS=3 threshold, psalm self-quote filter, intervening-citation check, expanded divine name normalization, punctuation stripping in consonantal comparison.
3. **`scripts/run_scripture_verifier.py`** (new): Standalone runner with `--fix` flag for copy-editor fix pass.
4. **Pipeline integration**: Added Step 5a½ to both `run_enhanced_pipeline.py` and `run_si_pipeline.py` — runs verifier on print-ready file BEFORE the copy editor, generates fix prompt via `format_fix_prompt()`, passes to copy editor via new `supplementary_prompt` parameter.
5. **`src/agents/copy_editor.py`**: Added `supplementary_prompt` parameter to `edit_commentary()` and `_call_editor()`, appended to user message to provide citation verification context.

**Test Results — Psalm 41**: Correctly detects Ex 20:7 misquote with only 1 false positive (piyyut text) out of ~30+ citations. False positives reduced from 19 → 1 across 5 iterations.

**Files Modified**:
- `src/utils/scripture_verifier.py` — **[NEW]** Core verifier module
- `scripts/run_scripture_verifier.py` — **[NEW]** Standalone runner
- `src/agents/copy_editor.py` — Added `supplementary_prompt` parameter
- `scripts/run_enhanced_pipeline.py` — Added Step 5a½ citation verification before copy editor
- `scripts/run_si_pipeline.py` — Same Step 5a½ integration
- `docs/session_tracking/PROJECT_STATUS.md` — Session 308 entry
- `docs/session_tracking/scriptReferences.md` — New verifier entries
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — This entry

---

## Session 307 (2026-03-16): Fix Garbled Inline Hebrew in DOCX — Block Extraction for Long Segments

**Objective**: Fix garbled multi-word Hebrew text in Psalm 41's DOCX output, where Word's BiDi algorithm scrambled the visual order of a 15-word liturgical Hebrew quotation embedded inline in an English paragraph.

**Problems Identified**:
- Long inline Hebrew segments (6+ words) containing internal punctuation (colons, semicolons) are split by Word's BiDi algorithm into separate RTL runs, which Word then reorders independently — garbling the visual word order.
- The existing LRM fix (Session 303) correctly handled Hebrew+punctuation boundaries for short segments but was insufficient for long multi-word segments where the RTL run reordering was the core issue.
- Even after fixing word order with LRO reversal, long Hebrew segments wrapped awkwardly across lines: the LRO-forced LTR display caused the beginning of the quote to appear on the LOWER line (English-style wrapping instead of RTL wrapping).

**Solutions Implemented**:
1. **`_reverse_bare_hebrew_segments` method**: New centralized handler that detects 3+ consecutive Hebrew words in mixed English/Hebrew text and applies grapheme-cluster reversal + LRO/PDF wrapping. Integrated into all 5 DOCX BiDi code paths (`_process_text_rtl`, `_process_markdown_formatting`, `_add_formatted_content` x2, `_add_paragraph_with_soft_breaks`).
2. **Block extraction for long segments (6+ words)**: `_split_long_hebrew_block` detects inline Hebrew of 6+ words and `_add_hebrew_block_paragraph` renders them as standalone RTL paragraphs (w:bidi=1, right-aligned, 0.3" indent, 13pt TNR). Word handles Hebrew line-wrapping natively in RTL paragraphs, fixing the visual wrap direction.
3. **Comma stripping**: Orphaned leading commas/punctuation are stripped from continuation text after extracted Hebrew blocks.
4. **Verse quotation exclusion**: Hebrew segments containing sof-pasuq (׃) are excluded from block extraction so full verse quotations retain their original Aptos 12pt styling via the existing `_reverse_primarily_hebrew_line` path.
5. **Full coverage**: Block extraction integrated into both `_add_paragraph_with_markdown` (intro/liturgical) and `_add_paragraph_with_soft_breaks` (verse-by-verse commentary).

**Files Modified**:
- `src/utils/document_generator.py` — Added `_reverse_bare_hebrew_segments`, `_split_long_hebrew_block`, `_add_hebrew_block_paragraph`; integrated bare Hebrew reversal into 5 code paths; added block extraction to 2 paragraph-creating methods

---

## Session 306 (2026-03-15): Fix Displaced Liturgical Content Recovery in DOCX

**Objective**: Fix a bug where the liturgy section in the generated DOCX was interrupted by spurious "Verse-by-Verse Commentary" and "Verse 9" headers (Psalm 42).

**Problems Identified**:
- The copy editor LLM displaced per-verse liturgical key verse entries (`**Verse 9** is the most liturgically mobile...`, `**Verse 2's** imagery...`, etc.) from the introduction's "Key Verses and Phrases in Liturgy" section into the start of the "Verse-by-Verse Commentary" section.
- The existing recovery heuristic in `_extract_sections_from_copy_edited()` failed for two reasons:
  1. The intro's Key Verses section retained an introductory paragraph (~200 chars), so the `< 100` char threshold check passed incorrectly, concluding the section was fully populated.
  2. The regex `^\*\*Verse[s]?\s+\d+` matched the displaced `**Verse 9**` at position 0 of the verse text, so the `> 50` offset check also failed — the displaced content *started with* a bold verse reference.
- As a result, the DOCX generator treated `**Verse 9**` as the first verse commentary entry, producing a "Verse 9" heading containing liturgical content inside what should have been the liturgy section.

**Solutions Implemented**:
1. **Replaced detection logic with standalone verse header regex**: Instead of looking for any `**Verse N**` pattern (which matches inline liturgical references), the recovery now searches for the first **standalone** verse header — one where `**Verse N**` is the entire line content (`^\*\*Verses?\s+\d+(?:\s*[-–]\s*\d+)?\*\*\s*$`). This correctly distinguishes liturgical entries like `**Verse 9** is the most liturgically mobile verse...` (text continues on same line) from actual verse commentary headers like `**Verse 1**` (standalone line followed by Hebrew text).
2. **Removed the flawed `< 100` char threshold**: The old heuristic checked whether the intro's Key Verses section had < 100 chars of content after the header. This failed when the LLM kept the introductory paragraph but displaced the per-verse entries. The new logic does not depend on intro content length — it works entirely from the verses section side.
3. **Applied to both pipelines**: `run_enhanced_pipeline.py` and `run_si_pipeline.py`.
4. **Verified**: Re-ran Psalm 42 extraction + DOCX generation. Recovery triggered correctly (2,468 chars of displaced liturgical content moved back), producing a clean DOCX.

**Files Modified**:
- `scripts/run_enhanced_pipeline.py` — Replaced displaced liturgical content detection in `_extract_sections_from_copy_edited()` with standalone verse header regex
- `scripts/run_si_pipeline.py` — Same fix applied

---

## Session 305 (2026-03-15): Remove Auto-Skip-If-Exists Behavior

**Objective**: Eliminate implicit "skip if output exists" behavior so every pipeline step always runs and overwrites previous output unless explicitly skipped by the user.

**Problems Identified**:
- Steps 2b (Questions), 2c (Insights), and 5b (Copy Editor) silently skipped regeneration when their output files already existed, even without `--resume` or `--skip-*` flags.
- Step 5c (copy-edit extraction) was gated on `not skip_copy_editor`, so passing `--skip-copy-editor` also prevented extraction of existing copy-edited content into the intro/verses files needed for DOCX generation.
- This caused `--skip-macro --skip-micro --skip-writer --skip-copy-editor` (intending to regenerate DOCX only) to produce no DOCX, because the intro/verses files were missing and Step 5c refused to recreate them.

**Solutions Implemented**:
1. **Removed auto-skip in Step 2b (Questions)**: Removed `if reader_questions_file.exists(): skip` check. Now always regenerates when `--include-questions` is passed. Default behavior (skipped) unchanged.
2. **Removed auto-skip in Step 2c (Insights)**: Removed `if insights_file.exists(): load existing` check. Now always regenerates when `--include-insights` is passed. Default behavior (skipped) unchanged.
3. **Removed auto-skip in Step 5b (Copy Editor)**: Removed `if copy_edited_file.exists(): skip` check. Now always runs unless `--skip-copy-editor` is passed.
4. **Fixed Step 5c gating**: Changed condition from `copy_edited_file.exists() and not skip_copy_editor` to just `copy_edited_file.exists()`. Extraction of existing copy-edited content now works even when the copy editor step itself is skipped.
5. **Applied all changes to both pipelines**: `run_enhanced_pipeline.py` and `run_si_pipeline.py`.

**Preserved Behavior**:
- `--resume` flag still auto-detects completed steps (explicit user choice)
- `--skip-*` flags still prevent their respective steps from running
- Questions and insights still default to skipped (opt-in via `--include-questions`/`--include-insights`)

**Files Modified**:
- `scripts/run_enhanced_pipeline.py` — Removed auto-skip checks in Steps 2b, 2c, 5b; fixed Step 5c gating
- `scripts/run_si_pipeline.py` — Same changes as enhanced pipeline

---

## Session 304 (2026-03-15): Copy Editor Output Readability — Word-Level Diff & Rationale

**Objective**: Improve the copy editor's diff and changes output files so changes are easy to find and understand.

**Problems Identified**:
- The diff file used Python's `unified_diff` which showed entire paragraphs as +/- lines. Since each paragraph is one long line, a single word change made the whole paragraph appear as changed, burying the actual edit.
- The changes file listed *what* changed but not *why* — e.g., no explanation for why the Mesha Stele reference was removed.
- No cross-references between the changes and diff files.
- `_count_changes` had a bug: numbered list items like `1. [7]...` were counted as Category 1 instead of Category 7.

**Solutions Implemented**:
1. **System prompt update**: Changed the `## Changes` instructions to request numbered changes with verse/section location and a WHY rationale sentence explaining what was wrong with the original.
2. **Word-level diff generator**: Replaced `unified_diff` with a `SequenceMatcher`-based approach that finds word-level changes within each paragraph, shows only ~12 words of context on each side, and bolds the changed words. Added merge logic (MERGE_GAP=6) so nearby word changes within a paragraph produce a single diff entry.
3. **Section tracking**: New `_track_sections()` method labels each diff with its verse/section (e.g., "Verse 6", "The Intelligence of Compassion", "Liturgical — Full Psalm").
4. **Cross-reference links**: Changes file header links to the diff file; diff file header links to the changes file.
5. **Fixed `_count_changes`**: Now looks specifically for `[N]` bracket format instead of matching item numbers.

**Tested**: Ran against existing Psalm 41 original vs. copy-edited files — 37 raw word changes merged to 22 focused diff entries.

**Files Modified**:
- `src/agents/copy_editor.py` — System prompt changes section, replaced `_generate_diff()`, added `_track_sections()`, `_find_word_changes()`, `_truncate()`, fixed `_count_changes()`, added cross-reference in `edit_commentary()`

---

## Session 303 (2026-03-15): BiDi DOCX Fix — LRM Insertion

**Objective**: Implement the LRM-based BiDi fix planned in Session 302 to prevent Word from scrambling Hebrew+punctuation+Hebrew sequences.

**Problems Identified**:
- When a neutral character (colon, semicolon, comma) appears between two Hebrew segments in an LTR paragraph, Word's BiDi algorithm resolves the neutral to RTL, causing the entire Hebrew+neutral+Hebrew sequence to display as one RTL run — visually scrambling word order (e.g., `חפץ: חָפָצְתִּי` in Psalm 40 verses 9 and 15).
- Previous attempt (Session 301) used RLI/PDI (Unicode 6.3 isolates) which Word renders as visible dashed boxes.

**Solutions Implemented**:
1. **LRM insertion in all 5 DOCX code paths**: Added `re.sub(r'([\u05D0-\u05EA][\u0590-\u05FF]*)([:;,])', rf'\1\2{LRM}', text)` after verse-reference handling and before trailing-punctuation RLM anchoring. The LRM (U+200E) creates an explicit LTR boundary that prevents the neutral character from joining the RTL run.
   - `_process_text_rtl()` — centralized function
   - `_process_markdown_formatting()` plain text else branch
   - `_add_formatted_content()` nested formatting else branch
   - `_add_formatted_content()` no-nested else branch
   - `_add_paragraph_with_soft_breaks()` else branch
2. **Tested**: Regenerated Psalm 40 and Psalm 22 DOCX files successfully — no errors, no regressions.

**Files Modified**:
- `src/utils/document_generator.py` — LRM insertion in 5 code paths (15 lines added)

---

## Session 302 (2026-03-15): Copy Editor Critical Reading Stance & BiDi Plan

**Objective**: Address the 3 remaining content quality issues the copy editor missed in Session 301 (false contrast v.1, opaque logic v.6, weak parallel v.8), and document a ready-to-implement BiDi fix plan for next session.

**Problems Identified**:
- The copy editor's category-based scanning was pattern-matching rather than reasoning about arguments. 3/5 targeted issues were missed despite having correct categories (9d, 9f, 6).
- The BiDi DOCX fix from Session 301 used RLI/PDI (Unicode 6.3 isolates), which Word renders as visible dashed boxes — fundamentally wrong approach.

**Changes Implemented**:

1. **Copy Editor — Critical Reading Stance (meta-reasoning preamble)**:
   - Added "CRITICAL READING STANCE" section before the error categories, instructing the LLM to identify each paragraph's core claim and evidence, then ask: "Would a thoughtful first-time reader find this convincing?"
   - This shifts the cognitive approach from pattern-matching to argument evaluation.

2. **Category 6 — Strengthened with concrete test**:
   - Added: "Test: does the parallel illuminate something specific about the psalm that would be harder to see without it?"
   - Added: "Remove or replace parallels that share only a keyword."
   - Added warning about "but where X does Y, the psalmist does Z" pattern as a signal of forced comparison.

3. **Category 9d — Added concrete test for false contrasts**:
   - Added: "Test: cover the conjunction and read the two statements — are they complementary rather than opposed?"

4. **Category 9f — Added concrete test for opaque logic**:
   - Added: "Test: can you explain, from what is written in the text alone, each logical step from citation to conclusion?"

5. **Re-run Results — Psalm 40**: 17 changes (up from 14 in Session 301).
   - All 3 previously missed issues now caught: false contrast v.1 (9d), opaque logic v.6 (9f), weak parallel v.8 (6).
   - Category 6 now more aggressive — also removed Horace, Baudelaire, Euripides, Beckett parallels. Some may be overcorrections where the contrast itself is the insight.

6. **BiDi Fix Plan — Documented for Next Session**:
   - Approach: Use LRM (U+200E) instead of RLI/PDI. Insert after Hebrew+punctuation to create directional boundaries.
   - Detailed implementation plan with code, 5 code paths identified, safety analysis, and testing checklist.
   - Saved in `docs/session_tracking/BIDI_FIX_NOTES_SESSION_301.md` (appended Session 302 section).

**Files Modified**:
- `src/agents/copy_editor.py` — Critical reading stance, strengthened categories 6, 9d, 9f
- `output/psalm_40/psalm_040_copy_edited.md` — Re-run output (17 changes)
- `output/psalm_40/psalm_040_copy_edit_changes.md` — Change list
- `output/psalm_40/psalm_040_copy_edit_diff.md` — Diff
- `docs/session_tracking/BIDI_FIX_NOTES_SESSION_301.md` — Session 302 implementation plan appended
- `docs/session_tracking/PROJECT_STATUS.md` — Session 302 entry
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — This entry
- `CLAUDE.md` — Updated recent changes

---

## Session 301 (2026-03-14): Copy Editor Prompt Hardening (9d–9g)

**Objective**: Address 7 issues found during Psalm 40 review — 5 content quality gaps the copy editor missed, and 2 bidirectional text rendering bugs (markdown and DOCX).

**Problems Identified**:
- 5 content quality issues the copy editor should have caught: false contrast (v. 1), overclaimed scope (v. 3), opaque scholarly logic (v. 6), weak literary parallel (v. 8), factually wrong analogy (v. 13)
- 2 BiDi rendering bugs: Hebrew word order scrambled in markdown (v. 15) and DOCX (v. 9) when neutral characters (colons) appear between Hebrew words

**Changes Implemented**:

1. **Copy Editor Prompt — 4 New Sub-categories (9d–9g)**:
   - **(d) FALSE CONTRASTS**: Flags adversative conjunctions ("yet," "but") where no actual tension exists.
   - **(e) OVERCLAIMED SCOPE**: Catches totalizing language ("spans the entire cosmos") unsupported by evidence.
   - **(f) OPAQUE SCHOLARLY LOGIC**: Requires citations to include the reasoning chain, not just a reference.
   - **(g) FACTUALLY WRONG ANALOGIES**: Catches incorrect physical-world comparisons (e.g., head-hairs as "most countable").
   - Also fixed 4 typos in the existing prompt ("grammatial," "first persion," "pleural," "specificausal").

2. **Copy Editor Re-run for Psalm 40**: Re-ran with new prompt; auto-caught 2 of 5 issues (overclaimed scope in v. 3, factually wrong head-hair analogy in v. 13) plus 12 other corrections.

3. **BiDi Fixes — Attempted and Reverted**:
   - Attempted MD fix (LRM insertion after Hebrew+punctuation) and DOCX fix (RLI/PDI wrapping for bare inline Hebrew) plus code deduplication in `document_generator.py`.
   - Both introduced serious regressions and were fully reverted.
   - Detailed notes saved in `docs/session_tracking/BIDI_FIX_NOTES_SESSION_301.md` for next session.

**Files Modified**:
- `src/agents/copy_editor.py` — New sub-categories 9d–9g, typo fixes
- `output/psalm_40/psalm_040_copy_edited.md` — Copy editor re-run output (14 auto-changes)
- `docs/session_tracking/BIDI_FIX_NOTES_SESSION_301.md` — BiDi fix notes for retry next session
- `docs/session_tracking/PROJECT_STATUS.md` — Session 301 entry
- `docs/session_tracking/IMPLEMENTATION_LOG.md` — This entry
- `CLAUDE.md` — Updated recent changes

---

