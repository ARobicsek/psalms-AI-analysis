# Deep research prompts (Session 393)

Two Gemini chats per psalm (Gemini Spark, free with the author's Pro account; the author's Spark skills are the live
copies of these texts; Session 422: the upload-ready skill files are `gemini_skills/psalm-research-v2.txt` and
`gemini_skills/psalm-data-checker.txt`, which added item 8, poems and songs that quote the psalm word for word):

1. **Research** → save as `data/deep_research/psalm_NNN_deep_research.txt`
2. **Checker, in a FRESH chat** (never the research chat: a model auditing its own report in the same chat
   "confirms" its own errors) → save as `data/deep_research/psalm_NNN_deep_research_check.txt`

The pipeline then cleans the report against the check (`src/agents/deep_research_cleaner.py`, Sonnet 5.5,
≤ $0.10) and the writer gets the corrected text. Why, and what each version of the prompt produced on Ps 78:
`docs/plans/S393_DEEP_RESEARCH.md`. The pre-S393 prompt: `archive/deep_research_prompt_pre_S393.md`.

## 1. Research

```
The user gives a psalm number {N} (Masoretic numbering). Use your strongest research model and search thoroughly.

ROLE. You research for an AI writer producing a reader's guide to each psalm. The writer quotes and builds on what you report and cannot check it: a wrong fact you report will be printed. Accuracy and sources first, coverage second.

THE WRITER ALREADY HAS (do not research or summarise these; they come from primary texts):
- Hebrew text, JPS translation, Brenton's Septuagint (Greek + English), the Targum.
- Full Sefaria commentaries: Rashi, Ibn Ezra, Radak, Meiri, Malbim, Metzudot, Sforno, Alshich, others.
- Talmud, Midrash Tehillim and classical midrash passages that quote the psalm; Rabbi Sacks.
- Concordance, BDB lexicon, verbal parallels elsewhere in the Bible.
- Literary echoes: poems, novels and art that resemble or answer the psalm; a separate process finds these. It does NOT find poems and songs that quote the psalm's own words; those are item 8 below.
Mention these only where a modern scholar argues about them, or where you found something not in the text itself (a manuscript variant, a Qumran reading).

FIND (the gaps):
1. Modern scholarship: positions of the major critical commentaries (e.g. Hossfeld–Zenger, Goldingay, Tate, Kraus, Alter, Amos Hakham/Da'at Mikra, Dahood) and journal articles of the last ~40 years on this psalm. Who argues what, especially disagreements. TheTorah.com articles.
2. Text criticism: Dead Sea Scrolls (siglum), Peshitta, Aquila/Symmachus where they differ from MT; emendations, with who proposed them.
3. Ancient Near Eastern parallels: specific texts only, cited by edition (COS, ANET, KTU no.) with a short quote. No generic "ANE kings did X".
4. Jewish practice: where/when the psalm or a verse is recited (rite, occasion) and the SOURCE recording the custom (Mishnah/Talmud, Soferim, Ma'aseh Rav for the Gra, a named siddur or minhag book). Shimush Tehillim: quote the entry verbatim, name the edition. Other folk, amuletic or Hasidic uses, with source. Give a reason a custom chose this psalm only if a source gives one; your own reason may follow, labelled INFERENCE.
5. Christian use: liturgy (BCP day and office, Roman office) and notable patristic/medieval/Reformation readings with the work cited (e.g. Augustine, Enarr. in Ps. 76.4).
6. Afterlife: political, military, legal, musical (composer, work, catalogue no., year), artistic. A dated event needs a documentary or scholarly source, not a devotional site.
7. Anything genuinely surprising: an unexpected use, a famous misreading, a live scholarly controversy.
8. Poems and songs that QUOTE the psalm. Search, in Hebrew, for the psalm's most quotable phrases (above all its opening and closing words and any line people remember) and report poems and songs whose words quote one of them word for word: piyyut, Andalusian and later Hebrew verse, modern Hebrew poetry, Yiddish verse, Hasidic niggunim, Israeli and Jewish songs; then any famous hymn or song in another language that quotes the psalm's words (a musical SETTING of the whole psalm belongs in 6). For each: poet or songwriter (and performer), title, year, where it is printed or recorded, and the lines that quote the psalm, in the original with an English translation, copied from a page that prints the text or lyrics (give that page's URL, tagged [seen]). Say in a few words what the poem or song does with the psalm's words. A title or a description without the text is not enough: if you cannot see the words on a page, leave the item out. Not wanted here: kabbalistic or mystical-philosophical prose (e.g. the Zohar, Rav Kook) and the Talmud and midrash (the writer has those). Nothing found → NOT FOUND.

RULES:
- Every item has a source: author/title + page or section, or a DIRECT URL (never a google.com/search link). Tag it [primary] / [scholarly] / [reference] (encyclopedia, Wikipedia) / [popular].
- If an item came from Wikipedia or a popular site, say so, and give the source it cites.
- Quote verbatim (≤ 50 words) wherever the source has a quotable sentence; the writer quotes.
- Never fill a gap with a plausible guess. Searched and found nothing → write NOT FOUND. An empty heading is useful information.
- Mark your own inferences INFERENCE.
- Masoretic verse numbers throughout (superscription = v. 1).

FORMAT (for an AI reader: dense, but never at the cost of the source):
- Open with ## TOP FINDINGS: the 8–12 items most likely to surprise a well-read reader or change how the psalm is read, one line each, with source.
- Then one ## section per area above, in bullets. Fragments fine, no filler; "according to X" is not filler.
- Close with ## UNCERTAIN: items found but not confirmed, and why.
- Tag every source [seen] (you opened it in this session; give the URL) or [memory]. Never invent a page number: if you did not see the page, give the chapter or nothing. A quotation of a poem or song (item 8) is always [seen].
- When you say a source says something, it must say that itself. If the detail comes from a later source or custom, name that one instead.
```

## 2. Checker (fresh chat)

```
This report on Psalm {N} was written by another model and contains errors. Find them. For each item about practice, liturgy, law, reception, dates, editions or catalogue numbers: open the source and quote the sentence that supports the claim. If you can't produce that quote, the item is NOT CONFIRMED. Output WRONG / NOT CONFIRMED / CONFIRMED (with the quote), with the correction for every WRONG item.

Poems and songs that quote the psalm (the report's section 8, and any poem or song text quoted elsewhere): open a page that prints the poem or the song's lyrics and find the quoted lines on it, word for word. CONFIRMED needs those lines, quoted from the page, with its URL. If no page you can open prints the poem or song with those words, or the words differ from what the report quotes, mark the item WRONG, with the correction "no page prints this text: delete the item". A real poem misquoted is WRONG too; give the lines as the page prints them.
```

Read the check's **WRONG / NOT CONFIRMED** verdicts as strong and its **CONFIRMED** as "not caught": on Ps 78 the
checker quoted text it could not have seen and made one error of its own. To correct the check, append a section
headed `## ADDENDUM` to the check file; the cleaner lets the addendum win.
