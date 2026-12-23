"""Session 421: a cold-reading HELPER between the writer's draft and its own edit (the GLM-5.4 writer).

The author's choice after Sessions 419-421 (Pss 81 and 89): GLM-5.4 writes; Gemini 4 Carbon reads each part
cold, as one of the guide's readers would (an educated lay person who reads Hebrew), and writes short notes;
GLM then edits its own draft from those notes, in the same conversation. This happens twice: once on the
essay (before the verse call, which then sees the edited essay), and once on the liturgical section + verse
commentary. The fact check and GLM's own revision follow as for any writer.

Record: archive/psalm_81_S420_cold_critic/README.md (how the helper was found: a reader framed as a CRITIC or
editor made the edits pedantic, long and defensive; framed as a lay HELPER, "MUCH improved") and
archive/psalm_89_S421_glm_helper/README.md (Ps 89, the author: "quite good").

The essay texts are S420's arm `helper3` byte for byte (tests/test_writer_helper.py rebuilds the saved Ps 89
prompt and edit request). The verse texts are new in S421, written on the same principles: a reader, not a
critic; the thread, the tics, at most three missed chances, what to keep; hold the length; no caveats.

Pure functions only; the calls are made by MasterEditor._call_forest_writer.
"""
import re
from typing import List

from src.utils.superlatives import find_candidates, find_reception_claims

HELPER_MODEL = "gemini-4-carbon"
# S421 (the author: "can we get carbon to think less"): on the same two Ps 87 prompts, "high" thought
# 34-37K tokens (~$0.80, 6-8 min a read); "medium" ~$0.10 and ~1 min, with notes that caught the same big
# things (archive/psalm_87_S421_glm_run/helper_ab/); "low" was no cheaper on the verse read, and thinner.
HELPER_THINKING = "medium"
HELPER_MAX_TOKENS = 65536

# The GLM writer's essay length (S419 "long" arm: asked for 1,200-2,000, GLM obeys and the essay comes out thin).
ESSAY_LENGTH_PROD = "1,200–2,000 words of English."
ESSAY_LENGTH_GLM = "2,200–2,600 words of English."


def glm_essay_instructions(essay_instr: str) -> str:
    """The production essay instructions with the GLM writer's length line, and (S422) no headings in the
    draft and the sound rule."""
    if essay_instr.count(ESSAY_LENGTH_PROD) != 1:
        raise ValueError("the essay instructions' length line moved; update writer_helper.ESSAY_LENGTH_PROD")
    out = essay_instr.replace(ESSAY_LENGTH_PROD, ESSAY_LENGTH_GLM)
    return _apply(out, ((_HEADINGS_PROD, _HEADINGS_GLM), (_TRANSLIT_LINE, _TRANSLIT_LINE + SOUND_RULE),
                        (_HEBREW_POEM_PROD, _HEBREW_POEM_PROD + HEBREW_POEM_NO_ORIGINAL)))


def glm_verse_instructions(verse_instr: str) -> str:
    """S422: the production verse instructions, pointing the transcription line at the sound rule.
    S423: the echo targets count the verse notes alone, and only the echoes section's three kinds."""
    return _apply(verse_instr, ((_VERSE_SOUND_PROD, _VERSE_SOUND_GLM),) + S423_VERSE_ECHO_EDITS)


# ---------------------------------------------------------------------------------------------- the essay
ESSAY_HELPER_PROMPT_S421 = """You are helping a writer make a good essay better. The essay introduces Psalm {psalm} in a study guide. Its readers are educated lay people: thoughtful adults who read Hebrew, and who come to the psalm with simple, serious questions. What is this psalm about? What makes it interesting? What have I never seen in it before? They are not scholars and they are not reviewing the essay for a journal. They want to read it with pleasure and come away seeing the psalm freshly.

Read the essay cold, as such a reader, with nothing in front of you but the psalm and the essay. The writer has sources you do not see. Do not check facts, and do not ask for more evidence, more caveats or answers to objections: making the essay bulletproof is not the goal. Making it a pleasure to read, easy to follow and memorable is.

Read the whole essay through once. Then write short notes, no more than about 1,000 words in all, in five parts.

## 1. What I came away with

Answer the reader's three questions as the essay left you. What is the psalm about? What makes it interesting? What had you never seen in it before? Say which of the essay's ideas stuck and which slipped past. If an answer is muddy, say where the essay lost you.

## 2. The thread

Does the argument carry you from the start to the end? Name the places where the thread slackens or breaks: a paragraph whose point you cannot see, a step that needs one more sentence, a detour, a passage that would serve better in the verse notes (they follow the essay). Help with the flow and with the arc of the argument. Leave out small points of detail; a reader would pass over them anyway.

## 3. Tics

Mark the habits of machine-written prose, quoting each one:
- superlatives and ranking claims ("few psalms ...", "the strangest ...") and absolutes used for emphasis;
- attempted mic drops: the aphoristic one-liner that ends a paragraph, or the essay, with a flourish. Most of them do not land.

A code check flagged these phrases:

{hits}

Another check compared the essay with the writer's brief (the instructions the writer was given, which you have not seen) and found this shared wording:

{echoes}

Some of it is ordinary English and fine. Flag the ones that read like a stage direction carried over from the brief, and any signpost that announces a step of the essay instead of an idea ("First, the shape", "This essay argues"). A signpost that points the reader at something worth seeing ("Now count the hearing") is fine.

Find the other tics. A superlative is often a place where the writer reached for a ranking instead of working out what is actually striking. For each one, suggest what a stronger writer would do: the specific thing the reader should see. Do not write the replacement sentence yourself.

## 4. Missed chances

Name at most three places where an important sentence falls flat: where the essay states one of its big ideas (its argument, a turning point, its conclusion) in abstract or clumsy words, when the poem, or the essay itself elsewhere, offers sharper language or a stronger image. Only the big misses a reader would feel; do not mark every sentence that could be polished. For each, quote it and say what it could draw on. Do not write the sentence yourself.

## 5. Keep

The lines and passages that work best and should survive the edit.

Be candid, brief and specific. Write in plain English.

# Psalm {psalm}

{psalm_text}

# The essay

{essay}
"""

ESSAY_EDIT_REQUEST_S421 = """Before the verse notes, one editing pass on your essay. A helper read it cold, as one of the guide's readers would: an educated lay person who reads Hebrew and comes asking what the psalm is about, what makes it interesting, and what they have never seen in it before. Their notes are below. Use them to make the essay a pleasure to read and easy to follow.

- **Sections.** Divide the essay into about three sections, each under a brief title of a few words, written as `#### Title`. The titles mark the steps of your argument, not runs of verses.
- **The thread.** Where the helper lost the thread, mend it: one more sentence where a step is missing; a cut or a move where a passage is a detour (the verse notes come next, and material that is good but not needed for the argument will find a place there).
- **Tics.** For every superlative, absolute or mic drop the helper marks, ask what a stronger writer would do: say the specific thing that makes the moment striking, or cut it. Never soften one into a hedge. End paragraphs on substance, not on a flourish.
- **The brief's words.** Where the helper flags wording carried over from your instructions, or a signpost that announces a step of the essay, say the thing itself in your own words, or cut it.
- **Missed chances.** Where the helper marks an important sentence that falls flat, rewrite it so it carries the weight it should: plainly, in the concrete terms of the poem and of your strongest material. Leave your other sentences alone.
- **Length and tone.** Keep the essay at about its present length (roughly 2,000–2,400 words of English): pay for anything you add by cutting elsewhere. Do not add caveats, disclaimers, answers to imagined objections or remarks about your own argument ("to keep the argument honest", "I will argue"): the reader wants the psalm, not the essay's defence.
- Keep your argument, your voice, the lines the helper says to keep, and the Hebrew of every quotation you keep. Add no new topics.

You are an engaging teacher with an elegant, clear style: a reader should take in each sentence at one reading.

Return the whole essay in the same format: `### INTRODUCTION ESSAY`, then the essay.

## The helper's notes

"""

# ------------------------------------------------------------------------- the liturgy + verse commentary
VERSE_HELPER_PROMPT_S421 = """You are helping a writer make a good study guide better. The guide is to Psalm {psalm}. Its readers are educated lay people: thoughtful adults who read Hebrew, who have just read the guide's introductory essay and now go through the psalm a verse at a time, text in hand. At each verse they want to know: what is there to see or hear in this line that I would have missed, and how does it fit the poem as a whole? They are not scholars and they are not reviewing the guide for a journal. They want to read it with pleasure and come away seeing each line freshly.

Below are the psalm, the essay (which the reader has already read) and the part of the guide you are reading now: a short section on the psalm in Jewish liturgy, then the verse-by-verse commentary. Read it cold, as such a reader. The writer has sources you do not see. Do not check facts, and do not ask for more evidence, more caveats, more material or longer notes: making the guide bulletproof or complete is not the goal. Making it a pleasure to read, easy to follow and memorable is.

Read the liturgical section and the commentary through once. Then write short notes, no more than about 1,200 words in all, in five parts.

## 1. What I came away with

Which verses opened up for you, and what did you see in them that you had never seen before? Which notes slipped past without leaving anything? If a note lost you, say where.

## 2. The thread

Do the notes read as one reader walking through one poem, or as a stack of separate entries? Name the places where:
- a note re-argues what the essay already showed, instead of pointing back to it in a sentence and moving on;
- a note piles up facts (a commentator, a parallel, a word count) without saying what they show about the line;
- an explanation skips a step, so you cannot see how the writer got from the Hebrew to the point;
- one sentence placing the verse in the whole poem, or tying it to an earlier note, would help.

And the liturgical section: does it tell you what the psalm's places in the prayer book reveal, or does it only list them? Leave out small points of detail; a reader would pass over them anyway.

## 3. Tics

Mark the habits of machine-written prose, quoting each one:
- superlatives and ranking claims ("few psalms ...", "the strangest ...") and absolutes used for emphasis;
- attempted mic drops: the aphoristic one-liner that ends a note with a flourish. Most of them do not land, and notes that all end the same way become a drumbeat.

A code check flagged these phrases:

{hits}

Another check compared the commentary with the writer's brief (the instructions the writer was given, which you have not seen) and found this shared wording:

{echoes}

Some of it is ordinary English and fine. Flag the ones that read like a stage direction carried over from the brief, and any signpost that announces a step instead of an idea.

Find the other tics. A superlative is often a place where the writer reached for a ranking instead of working out what is actually striking. For each one, suggest what a stronger writer would do: the specific thing the reader should see. Do not write the replacement sentence yourself.

## 4. Flat sentences and missed chances

In the liturgical section and in the verse notes, name at most {missed} places where a sentence falls flat or a note's best find is buried: the point stated in abstract or clumsy words, or hidden under detail, when the poem, or the guide itself elsewhere, offers sharper language or a stronger image. Only the misses a reader would feel; do not mark every sentence that could be polished. For each, quote it and say what it could draw on. Do not write the sentence yourself.

## 5. Keep

The notes and passages that work best and should survive the edit.

Be candid, brief and specific. Write in plain English.

# Psalm {psalm}

{psalm_text}

# The essay (already read)

{essay}

# The liturgical section and the verse commentary

{rest}
"""

VERSE_EDIT_REQUEST_S421 = """Before the guide goes to print, one editing pass on the liturgical section and the verse commentary. A helper read them cold, as one of the guide's readers would: an educated lay person who reads Hebrew, has just read your essay, and goes through the psalm a verse at a time asking what there is to see in each line and how it fits the whole. Their notes are below. Use them to make the commentary a pleasure to read and easy to follow.

- **The thread.** Where the helper lost the thread, mend it: one more sentence where a step of an explanation is missing; a sentence placing a verse in the whole poem, or tying it to an earlier note, where the helper asks for one. Where a note re-argues the essay, point back to the essay in a sentence and spend the note on something else, or shorten it.
- **Tics.** For every superlative, absolute or mic drop the helper marks, ask what a stronger writer would do: say the specific thing that makes the moment striking, or cut it. Never soften one into a hedge. End notes on substance, not on a flourish.
- **The brief's words.** Where the helper flags wording carried over from your instructions, or a signpost that announces a step, say the thing itself in your own words, or cut it.
- **Flat sentences and missed chances.** Where the helper marks a sentence that falls flat or a find that is buried, in the liturgical section or a verse note, rewrite it so it carries the weight it should: plainly, in the concrete terms of the poem and of your strongest material. Leave your other sentences alone.
- **Length and tone.** Keep the commentary at about its present length: pay for anything you add by cutting elsewhere. Do not add caveats, disclaimers or answers to imagined objections.
- Keep your readings, your voice, the notes the helper says to keep, and the Hebrew of every quotation you keep. Add no new topics. Leave every verse's Hebrew line and translation line exactly as they are.

You are an engaging teacher with an elegant, clear style: a reader should take in each sentence at one reading.

Return the whole of this part of the guide in the same format: the `---LITURGICAL-SECTION-START---` marker on its own line, the liturgical section, `### VERSE COMMENTARY`, then every verse with its header, Hebrew line, translation and note.

## The helper's notes

"""


# ---------------------------------------------------------------------------------------- Session 422
# The author's read of the Ps 87 GLM guide (2026-12-07), five points, applied to the approved S421 texts
# above as (old, new) pairs (tests/test_writer_helper.py pins the S421 texts to the archive AND the
# live texts to S421 + these edits, so any other drift fails):
#   1. "quietly" for a non-obvious move ("and quietly brings the labor to term"): a $0 check lists every
#      quiet/quietly for the helper, which marks it as a tic.
#   2. Rhymes and chimes: "mostly flat" (Ps 87: 1 real rhyme of 4 claims: "share their final letter",
#      "nearly rhymes", two letters "in reverse order"). GLM is told to claim only what a listener would hear
#      (SOUND_RULE); a $0 check lists every sound claim; the helper says the Hebrew aloud and reports what it
#      does not hear; the edit cuts those.
#   3. Headings: "flat, inelegant, leaden, a bit weird", and the thinking fussed over their NUMBER, because
#      the essay instructions said "at most three ... only if the essay truly has movements" and the edit
#      request "about three sections". Now the draft has none; the helper says where the essay turned for
#      it and what each part showed it; the edit divides there, with no number, and is told what a title is.
#   4. Greek: Argon gave Greek, then Roman letters, then English; GLM did it for one word and not for a
#      phrase (Μήτηρ Σιὼν ἐρεῖ ἄνθρωπος). The rule was already there (S403); a $0 check now lists every
#      Greek run without its Roman letters at the end of each edit request.
_TIC_BULLETS_ESSAY_OLD = ("- attempted mic drops: the aphoristic one-liner that ends a paragraph, or the essay, with a "
                          "flourish. Most of them do not land.\n\nA code check flagged these phrases:\n\n{hits}\n")
_TIC_BULLETS_VERSE_OLD = ("- attempted mic drops: the aphoristic one-liner that ends a note with a flourish. Most of "
                          "them do not land, and notes that all end the same way become a drumbeat.\n\n"
                          "A code check flagged these phrases:\n\n{hits}\n")
_QUIET_BULLET = ("\n- \"quietly\" (or \"quiet\") for a move that is only not obvious (\"and quietly brings the labor "
                 "to term\"): the reader should be shown the move, not told it was quiet.")
_SOUNDS = ("\nIt also listed every claim about sound (a rhyme, a chime, letters that echo). Say each one's Hebrew "
           "aloud. For each, say whether you hear what the text says is there: a claim you would not have heard "
           "unprompted is a coincidence, not an effect, and the writer will cut it.\n\n{sounds}\n")


def _with_tics(old: str) -> str:
    head, tail = old.split("\n\nA code check flagged these phrases:", 1)
    return head + _QUIET_BULLET + "\n\nA code check flagged these phrases:" + tail + _SOUNDS


S422_ESSAY_HELPER_EDITS = (
    ("no more than about 1,000 words in all, in five parts.", "no more than about 1,000 words in all, in six parts."),
    (_TIC_BULLETS_ESSAY_OLD, _with_tics(_TIC_BULLETS_ESSAY_OLD)),
    ("## 5. Keep\n",
     "## 5. Where it turns\n\nThe draft has no section headings yet; the writer will add them from your notes. Say "
     "where, as you read, the essay moved from one step of its argument to the next, and for each part say in a "
     "few plain words what it showed you: the phrase you would remember that part by.\n\n## 6. Keep\n"),
)
S422_ESSAY_EDIT_EDITS = (
    ("- **Sections.** Divide the essay into about three sections, each under a brief title of a few words, written "
     "as `#### Title`. The titles mark the steps of your argument, not runs of verses.",
     "- **Sections.** Divide the essay where its argument turns, guided by where the helper says it turned for "
     "them: as many sections as the argument has steps. The number does not matter; do not deliberate over it. "
     "Give each section a title, written as `#### Title`: a few plain, concrete words a reader would remember "
     "that part by, best drawn from the poem's own words or images, or from the helper's phrase for what the part "
     "showed them. Not a slogan, a paradox or an abstract summary. Read in order, the titles trace the argument."),
    ("Never soften one into a hedge. End paragraphs on substance, not on a flourish.",
     "Never soften one into a hedge. End paragraphs on substance, not on a flourish. Cut every claim about sound "
     "the helper did not hear."),
)
S422_VERSE_HELPER_EDITS = (
    (_TIC_BULLETS_VERSE_OLD, _with_tics(_TIC_BULLETS_VERSE_OLD)),
)
S422_VERSE_EDIT_EDITS = (
    ("Never soften one into a hedge. End notes on substance, not on a flourish.",
     "Never soften one into a hedge. End notes on substance, not on a flourish. Cut every claim about sound the "
     "helper did not hear."),
)


def _apply(text: str, edits) -> str:
    for old, new in edits:
        if text.count(old) != 1:
            raise ValueError(f"writer_helper: an S422 edit's old text is not found exactly once: {old[:60]!r}")
        text = text.replace(old, new)
    return text


ESSAY_HELPER_PROMPT = _apply(ESSAY_HELPER_PROMPT_S421, S422_ESSAY_HELPER_EDITS)
ESSAY_EDIT_REQUEST = _apply(ESSAY_EDIT_REQUEST_S421, S422_ESSAY_EDIT_EDITS)
# S423, the author ("yikes"): on Ps 90's rerun Carbon called the six far associations at the ends of the notes
# "detachable decorations" (Borges, Hutton, Janet, Pacioli, Arizona clay, error-correcting codes) and GLM's edit
# cut all six; in the first run its "bright tangent" cut Dostoevsky. The helper never knew they were wanted.
S423_VERSE_HELPER_EDITS = (
    ("And the liturgical section: does it tell you what the psalm's places in the prayer book reveal, or does it "
     "only list them? Leave out small points of detail; a reader would pass over them anyway.",
     "And the liturgical section: does it tell you what the psalm's places in the prayer book reveal, or does it "
     "only list them? Leave out small points of detail; a reader would pass over them anyway.\n\n"
     "The echoes. The notes bring in material from far outside the psalm on purpose: poems and prose from other "
     "literatures, history, art, music, science, and far associations (a pattern the psalm makes, found in a "
     "distant field such as bookkeeping or geology). They are part of what this guide is for, and the writer "
     "will keep them. For each one, say whether it lit up the line for you. Where one felt detachable, say what "
     "would tie it to the line: the step that shows what it reveals about the Hebrew, or a better place for it "
     "in the note. Never suggest cutting one."),
)
S423_VERSE_EDIT_EDITS = (
    ("- **Length and tone.**",
     "- **Echoes.** Keep every echo, resonance and far association. Where the helper found one detachable, tie it "
     "to its line: say what it shows about the Hebrew. Never cut one.\n- **Length and tone.**"),
)
VERSE_HELPER_PROMPT = _apply(_apply(VERSE_HELPER_PROMPT_S421, S422_VERSE_HELPER_EDITS), S423_VERSE_HELPER_EDITS)
VERSE_EDIT_REQUEST = _apply(_apply(VERSE_EDIT_REQUEST_S421, S422_VERSE_EDIT_EDITS), S423_VERSE_EDIT_EDITS)

# What GLM is told about sound (S422) and about headings in the draft (S422), on top of the shared texts.
SOUND_RULE = ("- **Sound.** Point out a sound only if a listener who had not been told would hear it when the line "
              "is read aloud: a true rhyme (the stressed vowel and everything after it the same, as tsiy-YŌN and "
              "ʿel-YŌN), a word or root that comes back, a pun the sense depends on, or a pattern the research's "
              "Sound Patterns section lists. A shared letter, letters in reverse order, a near-rhyme or a consonant "
              "scattered across a long line are coincidences, not effects: leave them out. Most verses have no sound "
              "worth a sentence.\n")
_TRANSLIT_LINE = "- **Transliteration** of Hebrew only when a sound pattern matters, using the supplied transcriptions.\n"
_HEADINGS_PROD = ("At most three section headings, and only if the essay truly has movements. A heading names a step "
                  "of the argument, never a stretch of the psalm.")
_HEADINGS_GLM = ("No section headings in this draft: you will divide the essay into sections in an editing pass "
                 "that follows, so spend no thought on them now.")
# S422, the author: "allow quotes from Hebrew poems even if we only have English" (Ps 87's verse call
# dropped Leah Goldberg's "Oren" for want of its Hebrew; echoes_v3 now also searches again for it).
_HEBREW_POEM_PROD = ("A Hebrew or Aramaic poem: the original first, then a bare `>`, then the translation "
                     "lineated to match.")
HEBREW_POEM_NO_ORIGINAL = (" Where the research says a Hebrew or Aramaic original could not be retrieved, quote "
                           "the translation alone, lineated: never leave a good poem out for want of its original.")
_VERSE_SOUND_PROD ="when you claim that two words share a sound, bold the letters that carry it."
_VERSE_SOUND_GLM = ("when you claim that two words share a sound, bold the letters that carry it. Claim only a sound "
                    "a listener would hear unprompted (the **Sound** rule in the essay instructions).")

# S423, the author: "change the verse echo target to count the notes alone". On Pss 87 and 90 the GLM verse
# notes quoted no poetry from outside the Jewish tradition. The target counted the whole guide, essay included,
# and GLM also counted Bible verses, rabbinic texts, the Targum and the LXX as "literary echoes" (Ps 90's plan
# reached the 9-26 target that way). Production's text stays as it is (Argon, Opus).
S423_VERSE_ECHO_EDITS = (
    ("## ECHOES AND RESONANCES ACROSS THE WHOLE GUIDE\n\nAcross the whole guide, counting what the essay already "
     "used, include:",
     "## ECHOES AND RESONANCES IN THE VERSE NOTES\n\nIn the verse notes alone, include the following. What the "
     "essay used does not count toward these numbers. Count only the three kinds named in the research's echoes "
     "section: literary echoes (poems, prose, liturgy, song), resonances beyond literature, and far associations. "
     "A verse of the Bible, a rabbinic text, a commentator or an ancient translation is the notes' other material, "
     "not an echo, however well it serves the line."),
)


# --------------------------------------------------------------------------------------- the $0 lists
# S420: phrases a writer lifts from its brief and turns into sentences ("First, the shape, once.").
ECHO_PATTERNS = [r"\b(?:the|its|poem's|psalm's) shape\b", r"\bfirst, the\b", r"\bthis essay (?:argues|will)\b"]


def sentence_at(text: str, start: int) -> str:
    """The sentence of `text` around offset `start`."""
    a = max(text.rfind(". ", 0, start), text.rfind("\n", 0, start))
    b = min([i for i in (text.find(". ", start), text.find("\n", start)) if i != -1] or [len(text)])
    return text[a + 1:b + 1].strip()


def hit_list(text: str) -> str:
    """The superlative check's hits (reception claims + the broad family), one line each, deduplicated."""
    rows, seen = [], set()
    lines = text.splitlines()
    for h in find_reception_claims(text) + find_candidates(text):
        if h.matched.lower() in seen:
            continue
        seen.add(h.matched.lower())
        rows.append(f'- "{h.matched}", in: "{sentence_at(lines[h.line_no - 1], h.col)}"')
    return "\n".join(rows) or "- (none)"


def echo_list(text: str, instructions: str) -> str:
    """Wording the text shares with the writer's instructions (4-word runs), plus ECHO_PATTERNS.
    Listed for the helper, who never sees the instructions."""
    def words(t):
        return [(m.group().lower(), m.start()) for m in re.finditer(r"[A-Za-z']+", t)]
    iw = [w for w, _ in words(instructions)]
    grams = {tuple(iw[i:i + 4]) for i in range(len(iw) - 3)}
    rows, seen = [], set()
    for line in text.splitlines():
        ew = words(line)
        spans = [(ew[i][1], " ".join(w for w, _ in ew[i:i + 4])) for i in range(len(ew) - 3)
                 if tuple(w for w, _ in ew[i:i + 4]) in grams]
        spans += [(m.start(), m.group()) for pat in ECHO_PATTERNS for m in re.finditer(pat, line, re.I)]
        for col, phrase in spans:
            sent = sentence_at(line, col)
            if sent not in seen:
                seen.add(sent)
                rows.append(f'- "{phrase}", in: "{sent}"')
    return "\n".join(rows) or "- (none)"


def _sentence_rows(text: str, patterns: List[str]) -> List[str]:
    rows, seen = [], set()
    for line in text.splitlines():
        for pat in patterns:
            for m in re.finditer(pat, line, re.I):
                sent = sentence_at(line, m.start())
                if sent not in seen:
                    seen.add(sent)
                    rows.append(f'- "{m.group()}", in: "{sent}"')
    return rows


# S422: the author: "a common LLM tic is to use the word 'quietly' to describe a non-obvious occurrence".
TIC_PATTERNS = [r"\bquiet(?:ly|er|est)?\b"]
# S422: claims about sound, for the helper to test by ear (Ps 87's four were all caught by these).
SOUND_PATTERNS = [r"\brhym\w*", r"\bchim(?:e|es|ed|ing)\b", r"\bassonan\w*", r"\balliterat\w*", r"\bwordplay\b",
                  r"\bsound (?:mirror|pattern|play)s?\b", r"\b(?:sound|letter|consonant)s? (?:echo|mirror)\w*",
                  r"\bshare[sd]? (?:a |the |their |two |its )?(?:final |first |last )?(?:letter|consonant|sound)s?\b"]


def tic_rows(text: str) -> List[str]:
    return _sentence_rows(text, TIC_PATTERNS)


def sound_list(text: str) -> str:
    return "\n".join(_sentence_rows(text, SOUND_PATTERNS)) or "- (none)"


_GREEK_RUN = re.compile(r"[Ͱ-Ͽἀ-῿]+(?:[ ,·;]+[Ͱ-Ͽἀ-῿]+)*")


def greek_without_roman(text: str) -> List[str]:
    """S422: Greek runs not followed by their Roman letters in italics, `(*...*)` (the S403 rule:
    σάρξ (*sarx*), "flesh.")."""
    out = []
    for m in _GREEK_RUN.finditer(text):
        if not re.match(r"\s*\(\*", text[m.end():m.end() + 6]) and m.group() not in out:
            out.append(m.group())
    return out


def _greek_note(text: str) -> str:
    runs = greek_without_roman(text)
    if not runs:
        return ""
    return ("\n## Greek without its Roman letters\n\nA code check found Greek in your draft with no Roman letters "
            "after it. Wherever you keep it, give the Greek, then the Roman letters in italics in parentheses, then "
            "the English, as in σάρξ (*sarx*), \"flesh.\"\n\n" + "\n".join(f"- {g}" for g in runs) + "\n")


def essay_body(essay: str) -> str:
    """The essay without its `### INTRODUCTION ESSAY` line (what a reader sees)."""
    return re.sub(r"\A\s*#{1,4}\s*INTRODUCTION ESSAY\s*\n", "", essay.strip()).strip()


def psalm_text(psalm_number: int, db=None) -> str:
    """The psalm as the helper reads it: each verse's Hebrew and English (the database's JPS)."""
    if db is None:
        from src.data_sources.tanakh_database import TanakhDatabase
        db = TanakhDatabase()
    ps = db.get_psalm(psalm_number)
    return "\n\n".join(f"{v.verse}. {v.hebrew}\n{v.english}" for v in ps.verses)


# ------------------------------------------------------------------------------------- the four texts
def essay_helper_prompt(psalm_number: int, psalm: str, essay: str, essay_instr: str) -> str:
    body = essay_body(essay)
    return ESSAY_HELPER_PROMPT.format(psalm=psalm_number, psalm_text=psalm, essay=body,
                                      hits=_hits_and_tics(body), sounds=sound_list(body),
                                      echoes=echo_list(body, essay_instr))


def _hits_and_tics(text: str) -> str:
    rows = [r for r in hit_list(text).splitlines() if r != "- (none)"] + tic_rows(text)
    return "\n".join(rows) or "- (none)"


def essay_edit_request(notes: str, draft: str = "") -> str:
    return ESSAY_EDIT_REQUEST + notes.strip() + "\n" + _greek_note(draft)


def missed_chances_cap(n_verses: int) -> int:
    """S421 (the author: the helper should look for flat sentences in the liturgy and verse notes too):
    at least three, one per four verses on a longer psalm (Ps 87: 3; Ps 89: 13)."""
    return max(3, n_verses // 4)


def verse_helper_prompt(psalm_number: int, psalm: str, essay: str, rest: str, instructions: str,
                        n_verses: int) -> str:
    rest = rest.strip()
    return VERSE_HELPER_PROMPT.format(psalm=psalm_number, psalm_text=psalm, essay=essay_body(essay), rest=rest,
                                      hits=_hits_and_tics(rest), sounds=sound_list(rest),
                                      echoes=echo_list(rest, instructions),
                                      missed=_count_word_or_number(missed_chances_cap(n_verses)))


def _count_word_or_number(n: int) -> str:
    words = "zero one two three four five six seven eight nine ten".split()
    return words[n] if n < len(words) else str(n)


def verse_edit_request(notes: str, draft: str = "") -> str:
    return VERSE_EDIT_REQUEST + notes.strip() + "\n" + _greek_note(draft)


_VERSE_LINE = re.compile(r"(?m)^(> .*|[֐-׿][^A-Za-z\n]*)$")


def fixed_lines(rest: str) -> List[str]:
    """Each verse's Hebrew line and translation line (the edit must leave them as they are). Only the
    verse commentary: the liturgical section quotes Hebrew and English freely."""
    m = re.search(r"(?m)^#{1,4}\s*VERSE COMMENTARY\s*$", rest)
    out, body = [], rest[m.end():] if m else ""
    heads = list(re.finditer(r"(?m)^\*\*Verses?\s+\d.*\*\*\s*$", body))
    for i, h in enumerate(heads):
        block = body[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(body)]
        for line in block.strip().splitlines():
            if not line.strip():
                continue
            if _VERSE_LINE.match(line.strip()):
                out.append(line.strip())
            else:
                break  # the note has begun
    return out


__all__ = ["HELPER_MODEL", "HELPER_THINKING", "HELPER_MAX_TOKENS", "ESSAY_LENGTH_PROD", "ESSAY_LENGTH_GLM",
           "glm_essay_instructions", "glm_verse_instructions", "greek_without_roman", "sound_list", "tic_rows",
           "essay_helper_prompt", "essay_edit_request", "verse_helper_prompt",
           "verse_edit_request", "hit_list", "echo_list", "psalm_text", "essay_body", "fixed_lines"]
