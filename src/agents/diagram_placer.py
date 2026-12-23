# -*- coding: utf-8 -*-
"""Session 424: the last step before the Word file. GLM reads the finished guide and says where a diagram of
two or more verses would help; it writes the diagrams and nothing else.

The author asked whether diagram instructions would change how the writer WRITES. In the paid Ps 90 trials,
where the writer placed them itself, they did (the note on v. 13 repeated the note on v. 11 and lost two
points). So no writing, checking or editing stage hears of diagrams. This step cannot change the text either:
the model returns only blocks and paragraph numbers, the code adds one placeholder line for each
(`verse_diagrams.insert`), and `place` checks that taking those lines out gives back the guide to the letter.

Nothing here may stop a guide: without ZAI_API_KEY, or on any error, it is printed without diagrams.
Standalone, for a finished guide: scripts/run_diagrams.py.
"""
import hashlib
import json
import logging
import os
import re
import time
from pathlib import Path
from typing import Dict, List, NamedTuple, Optional, Tuple

from src.utils import glm_client
from src.utils import verse_diagrams as vd

MODEL = glm_client.MODEL
MAX_TOKENS = 65536
EFFORT = "low"                # "high" found the same comparisons for twice the money and time (Pss 85, 90)
LIT_MARKER = "---LITURGICAL-SECTION-START---"

PROMPT = """Below is a finished, printed study guide to Psalm {psalm}: its introductory essay and its notes on the verses. It has been written, checked and edited, and not a word of it will change. Your task is to decide where a small diagram would help its reader, and to make those diagrams.

## WHAT A DIAGRAM IS FOR

Some connections between verses are hard to follow in a sentence: the shared words come in a different order, several change at once, or one word passes from hand to hand. A diagram sets the verses one above another. The guide prints each verse in Hebrew, on a line of its own; the words the verses share have the same color, and the important differences are in red.

- Make one wherever the guide itself compares the wording of two or more verses, so that the reader has to hold them in mind and compare them word by word. Use as many as the reader needs, in one note or in the whole guide; there is no limit.
- Illustrate only a comparison the guide makes. Do not add a connection of your own, however good.
- Leave a passage alone where it only cites a verse, where the verses share one word that is clear in the sentence, or where the shared words are not the point.
- The diagram is Hebrew only. The reader has the English of this psalm's verses in the notes; a verse from elsewhere must be quoted in English in the same note (or in the essay, for a diagram there), and the diagram must keep to the part that is translated.
- One comparison gets one diagram. If the essay and a note make the same comparison, put it where the wording is worked through.

## THE FORM

Paragraphs that a diagram can follow have a number, such as [P12]. Return each diagram in exactly this form, and write nothing else:

```diagram
after: P12
title: Who wears the crown, and who wears the shame
verse: Ps 132:18 | the promise
[x:אוֹיְבָיו] אַלְבִּישׁ [1:בֹּשֶׁת] וְ[2:עָלָיו] יָצִיץ [3:נִזְרוֹ]
verse: Ps 89:40 | the outcome
נֵאַרְתָּה בְּרִית עַבְדֶּךָ חִלַּלְתָּ [x:לָאָרֶץ] [3:נִזְרוֹ]
verse: Ps 89:46 | the outcome
הִקְצַרְתָּ יְמֵי עֲלוּמָיו הֶעֱטִיתָ [2:עָלָיו] [1:בּוּשָׁה] סֶלָה
```

- `after:` the paragraph that makes the comparison, or finishes making it. If a quotation follows that paragraph, the diagram is printed after the quotation.
- `title:` in plain words, what to look for.
- `verse:` the reference, then after the `|` two or three words that say who or what the verse is about.
- Under each `verse:` line, the verse in Hebrew, as the Bible has it, with the marks in it. A slip in a letter or a vowel is corrected from the Bible text; leaving out or inventing a word is not.
- Quote the whole verse, including the words that play no part, so that the reader sees the context. From a long verse you may quote one complete half or clause instead.
- `[1:...]` to `[4:...]` mark what the verses share: the same word or the same root, never a synonym. One number for each shared word or phrase, the same number in every verse where it appears, and twice in a verse that has it twice. Mark only the part that is common. "Her fences" and "his fences" share only the fences: `[1:גְּדֵרֹתָ][x:יו]`.
- `[x:...]` marks a difference worth noticing. Use few, and never on a word the verses share. Leave every other word unmarked.
- Two to four verses, all from the Bible.

If no passage needs a diagram, write only: NONE

## PLACES TO LOOK AT
{offers}
## THE GUIDE

{guide}
"""

OFFERS = """
A word search found that in these places the guide cites verses that share words. (The words are in their dictionary form; the Hebrew of a verse from elsewhere follows, so quote it from here.) Many of them need no diagram, and the search misses some comparisons that do. Go through them one by one, then read the guide for others.

{found}

"""
NO_OFFERS = "\nA word search found none. Read the guide for comparisons it missed.\n\n"

RETRY = """These diagrams cannot be printed as they stand:

{bad}

Correct each one that can be corrected, keeping to every rule above, and return only the corrected diagrams, complete, in the same form. Leave out any that cannot. The other diagrams are accepted; do not return them again. If none can be corrected, write only: NONE"""


class Para(NamedTuple):
    part: int               # 0 = the essay's file, 1 = the verse notes' file
    line: int               # the line in it that a diagram goes after
    unit: int               # which essay or note it is in (index into the units' texts)


_VERSE_HEAD = re.compile(r"^\*\*Verses?\s+(\d+)(?:\s*[–-]\s*(\d+))?.*\*\*\s*$")


def number(essay: str, notes: str) -> Tuple[str, List[Para], List[Tuple[range, str]]]:
    """(the guide as the model reads it, the numbered paragraphs, [(the note's own verses, its text)]).
    The essay is unit 0. The liturgical section, the headings, quotations and lists get no number."""
    shown: List[str] = []
    paras: List[Para] = []
    units: List[Tuple[range, List[str]]] = [(range(0), [])]
    for part, text in enumerate((essay.split(LIT_MARKER)[0], notes)):
        shown.append("### THE ESSAY\n" if part == 0 else "\n### THE NOTES ON THE VERSES\n")
        lines = text.split("\n")
        for i, line in enumerate(lines):
            s = line.strip()
            head = _VERSE_HEAD.match(s) if part else None
            if head:
                units.append((range(int(head[1]), int(head[2] or head[1]) + 1), []))
            elif s and re.search(r"[A-Za-z]", s) and not re.match(r">|#|\||\[\[|```|---|[-*•]\s|\d+[.)]\s", s):
                at = i                                          # a quotation belongs to the paragraph before it
                for j in range(i + 1, len(lines)):
                    if lines[j].strip().startswith(">"):
                        at = j
                    elif lines[j].strip():
                        break
                paras.append(Para(part, at, len(units) - 1))
                line = f"[P{len(paras)}] {line}"
            units[-1][1].append(s)
            shown.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(shown)).strip(), paras, [(r, "\n".join(t)) for r, t in units]


_CHAPTER_VERSE = re.compile(r"\b(\d+):(\d+)[a-d]?((?:\s*(?:[–-]|, and |,| and )\s*\d+[a-d]?(?![\d:]))*)")
_OWN_VERSE = re.compile(r"\b(?:vv?\.|[Vv]erses?)\s*(\d+)[a-d]?((?:\s*(?:[–-]|, and |,| and )\s*\d+[a-d]?(?![\d:]))*)")


def _span(first: str, more: str) -> set:
    got, last = {int(first)}, int(first)
    for dash, n in re.findall(r"([–-])?\s*(\d+)", more):
        got |= set(range(last, int(n) + 1)) if dash else {int(n)}
        last = int(n)
    return got


def cited(text: str, psalm: int) -> set:
    """The (chapter, verse) pairs a passage names; 'v. 7' is this psalm's."""
    out = {(int(c), v) for c, a, more in _CHAPTER_VERSE.findall(text) for v in _span(a, more)}
    return out | {(psalm, v) for a, more in _OWN_VERSE.findall(text) for v in _span(a, more)}


_CHAPTER = re.compile(r"((?:[1-3] |I{1,3} )?[A-Z][a-z]+(?: of Songs)?\.?) (\d+)(?![\d:])")


def _chapters(text: str) -> set:
    """The (book, chapter) pairs a passage names without a verse: 'Psalm 6 begs ...'."""
    from src.utils.scripture_verifier import _resolve_book_name
    return {(_resolve_book_name(b.rstrip(".")), int(c)) for b, c in _CHAPTER.findall(text)}


def _check_place(fig: Dict, refs: List[Tuple[str, int, int, int]], unit: Tuple[range, str], psalm: int) -> None:
    own, text = unit
    known = cited(text, psalm) | {(psalm, v) for v in (range(own[0] - 1, own[-1] + 2) if len(own) else ())}
    where = "the note it follows" if len(own) else "the essay"
    chapters = _chapters(text) - {("Psalms", psalm)}
    for (book, ch, a, b), row in zip(refs, fig["rows"]):
        if (book, ch) not in chapters and any((ch, v) not in known for v in range(a, b + 1)):
            raise vd.DiagramError(f"{row['ref']} is not cited in {where}: illustrate only a comparison made there")


def read_reply(reply: str, paras: List[Para], units: List[Tuple[range, str]], psalm: int, db_path=vd.DB_PATH
               ) -> Tuple[List[Dict], List[str], List[str]]:
    """(usable diagrams, each with its "after" paragraph; the refused ones and why; marks repaired)."""
    good, bad, notes = [], [], []
    for m in vd.FENCE.finditer(reply):
        body = m[1]
        after = re.search(r"(?im)^\s*after\s*:\s*\[?P?(\d+)\]?\s*$", body)
        title = re.search(r"(?im)^\s*title\s*:\s*(.+)$", body)
        name = f'"{title[1].strip()}"' if title else "a diagram with no title"
        try:
            if not after or not 1 <= int(after[1]) <= len(paras):
                raise vd.DiagramError("its `after:` line does not name a numbered paragraph")
            fig, repaired = vd.build(body.replace(after[0], "", 1), psalm, db_path)
            refs = [vd.parse_ref(ln.partition(":")[2].partition("|")[0], psalm)
                    for ln in body.splitlines() if re.match(r"(?i)\s*verse\s*:", ln)]
            _check_place(fig, refs, units[paras[int(after[1]) - 1].unit], psalm)
        except vd.DiagramError as e:
            bad.append(f"{name}: {e}")
            continue
        fig["after"] = int(after[1])
        good.append(fig)
        notes += [f"{name}: {n}" for n in repaired]
    return good, bad, notes


def merge(figs: List[Dict]) -> List[Dict]:
    """In the guide's order; the same verses twice in one place are one diagram."""
    seen, out = set(), []
    for f in sorted(figs, key=lambda f: f["after"]):
        key = (f["after"], tuple(sorted(r["ref"] for r in f["rows"])))
        if key not in seen:
            seen.add(key)
            out.append(f)
    return out


def place(essay: str, notes: str, figs: List[Dict]) -> Tuple[str, str]:
    """The two texts with a placeholder line for each diagram, and nothing else changed."""
    _, paras, _ = number(essay, notes)
    lines: Tuple[List, List] = ([], [])
    for n, f in enumerate(figs, 1):
        p = paras[f["after"] - 1]
        lines[p.part].append((p.line, vd.placeholder(n, f)))
    out = vd.insert(essay, lines[0]), vd.insert(notes, lines[1])
    if (vd.strip(out[0]), vd.strip(out[1])) != (essay, notes):
        raise RuntimeError("placing the diagrams would change the guide's text")
    return out


def build_prompt(essay: str, notes: str, psalm: int, db_path=vd.DB_PATH) -> str:
    found = vd.offers(notes, psalm, essay.split(LIT_MARKER)[0], db_path)
    offers = OFFERS.format(found="\n".join(f"- {f}" for f in found)) if found else NO_OFFERS
    return PROMPT.format(psalm=psalm, offers=offers, guide=number(essay, notes)[0])


class DiagramPlacer:
    def __init__(self, cost_tracker=None, logger: Optional[logging.Logger] = None, model: str = MODEL):
        self.cost_tracker, self.model = cost_tracker, model
        self.logger = logger or logging.getLogger(__name__)

    def _call(self, messages: List[Dict]) -> Dict:
        last = None
        for attempt in range(2):
            try:
                r = glm_client.stream(messages, max_tokens=MAX_TOKENS, model=self.model, effort=EFFORT)
                u = r["usage"]
                if self.cost_tracker is not None:
                    self.cost_tracker.add_usage(model=self.model, input_tokens=u["input"], output_tokens=u["output"],
                                                thinking_tokens=0, cache_read_tokens=u["cache_read"])
                if r["finish"] != "stop" or not r["text"].strip():
                    raise RuntimeError(f"finish_reason={r['finish']}, text chars={len(r['text'])}")
                return r
            except Exception as e:                              # billed above if a reply came back
                last = e
                self.logger.warning(f"[diagrams] attempt {attempt + 1} failed: {str(e)[:200]}")
                time.sleep(0 if attempt else 20)
        raise RuntimeError(f"both attempts failed: {last}")

    def run(self, psalm: int, directory: Path, reuse: bool = True) -> List[Dict]:
        """Place diagrams in directory/psalm_NNN_edited_{intro,verses}.md. Returns the diagrams."""
        directory = Path(directory)
        files = [directory / f"psalm_{psalm:03d}_edited_{n}.md" for n in ("intro", "verses")]
        essay, notes = (vd.strip(f.read_text(encoding="utf-8")) for f in files)
        guide = hashlib.sha256(f"{essay}\0{notes}".encode("utf-8")).hexdigest()[:16]
        old = vd.saved(directory, psalm)
        if reuse and old.get("guide") == guide:
            figs = old["diagrams"]
            self.logger.info(f"[diagrams] the guide has not changed: its {len(figs)} saved diagram(s) used again ($0)")
        elif not os.environ.get("ZAI_API_KEY"):
            raise RuntimeError("ZAI_API_KEY is not set")
        else:
            figs = self._ask(psalm, directory, essay, notes)
        placed = place(essay, notes, figs)
        for f, text in zip(files, placed):
            f.write_text(text, encoding="utf-8")
        vd.save(figs, directory, psalm, guide)
        return figs

    def _ask(self, psalm: int, directory: Path, essay: str, notes: str) -> List[Dict]:
        _, paras, units = number(essay, notes)
        messages = [{"role": "user", "content": build_prompt(essay, notes, psalm)}]
        first = self._call(messages)
        figs, bad, repaired = read_reply(first["text"], paras, units, psalm)
        calls = [first]
        if bad:
            self.logger.info(f"[diagrams] {len(figs)} usable, {len(bad)} sent back: " + " | ".join(bad))
            messages += [{"role": "assistant", "content": first["text"], "reasoning_content": first["thinking"]},
                         {"role": "user", "content": RETRY.format(bad="\n".join(f"- {b}" for b in bad))}]
            try:
                calls.append(self._call(messages))
                more, bad, again = read_reply(calls[-1]["text"], paras, units, psalm)
                figs, repaired = figs + more, repaired + again
            except Exception as e:                              # the good ones are still good
                self.logger.warning(f"[diagrams] no corrections came back: {e}")
        figs = merge(figs)
        for b in bad:
            self.logger.warning(f"[diagrams] left out: {b}")
        for r in repaired:
            self.logger.info(f"[diagrams] {r}")
        (directory / f"psalm_{psalm:03d}_diagrams_call.json").write_text(json.dumps(
            {"model": self.model, "prompt": messages[0]["content"], "left_out": bad, "repaired": repaired,
             "calls": [{k: c[k] for k in ("text", "thinking", "usage", "seconds")} for c in calls]},
            ensure_ascii=False, indent=1), encoding="utf-8")
        return figs
