# -*- coding: utf-8 -*-
"""Session 424: diagrams of how one verse reuses, reorders or changes another, as native Word tables.

The author: connections between verses (shared words, changed words, a different order) are "sometimes hard
to follow" in prose. Rules the author set on the prototype (archive/verse_diagrams_prototype/):
  * quote the whole verse, or a whole section of it, uninvolved words included;
  * a fill color = what the verses SHARE, one color per shared element, covering only what is common;
  * red = an interesting DIFFERENCE, never on anything the verses share;
  * no connecting lines.

How one travels (the point of the design: after the writer, no model can touch it):
  1. the forest writer puts a ```diagram block after a paragraph (forest_writer.S424_DIAGRAM_EDITS);
  2. `extract` checks each block against tanakh.db, takes the pointed Hebrew FROM the database (the writer's
     vowels are never trusted), settles the marks by the rules above, and saves psalm_NNN_diagrams.json. The
     guide's text keeps one placeholder line, `[[Diagram 1 · title · Ps 132:18, Ps 89:40]]`. A block that
     cannot be used is dropped and logged; the writer is told its prose must make sense without the diagram;
  3. the fact check, revision and copy edit see only that line; none of them may change it;
  4. DocumentGenerator draws the table in its place, last, so no text post-processing reaches it.
"""
import difflib
import json
import re
import sqlite3
import unicodedata
from pathlib import Path
from typing import Dict, List, Optional, Tuple

DB_PATH = Path(__file__).resolve().parents[2] / "database" / "tanakh.db"

FENCE = re.compile(r"(?ms)^```[ \t]*diagram[ \t]*\n(.*?)(?:^```[ \t]*$|(?=^\*\*Verses?\s+\d)|(?=^#{1,4}\s)|\Z)")
PLACEHOLDER = re.compile(r"(?m)^[ \t]*\[\[Diagram (\d+)\b[^\n]*\]\][ \t]*$")
MARK = re.compile(r"\[(\d):([^\]]*)\]|\{([^}]*)\}|([^\[{]+)")
_UNIT = re.compile(r"(?m)^(?:\*\*Verses?\s+\d.*\*\*\s*$|---LITURGICAL-SECTION-START---|#{1,4}\s*VERSE COMMENTARY\s*$)")

MAX_COLORS = 4
MAX_LINES = 9
MIN_MATCH = 0.92       # how close the writer's letters must be to the database's (spelling slips are repaired)


class DiagramError(ValueError):
    """A diagram that cannot be used; the message says why."""


# ---------------------------------------------------------------------------------------------- markup
def parts(s: str) -> List[Tuple[str, str]]:
    """[(kind, text)]: '1'..'4' = shared, 'red' = different, '' = context."""
    return [(m[1], m[2]) if m[1] else ("red", m[3]) if m[3] is not None else ("", m[4])
            for m in MARK.finditer(s or "") if (m[2] or m[3] or m[4])]


def markup(ps: List[Tuple[str, str]]) -> str:
    out: List[List[str]] = []
    for k, t in ps:                      # neighbours of one kind are one piece
        if out and out[-1][0] == k:
            out[-1][1] += t
        else:
            out.append([k, t])
    return "".join(t if not k else "{" + t + "}" if k == "red" else f"[{k}:{t}]" for k, t in out)


def plain(s: str) -> str:
    return "".join(t for _, t in parts(s))


# ---------------------------------------------------------------------------------------------- Hebrew
_FINALS = str.maketrans("ךםןףץ", "כמנפצ")


def letters(s: str) -> str:
    """The consonants alone, final forms folded."""
    return re.sub(r"[^\u05D0-\u05EA]", "", unicodedata.normalize("NFD", s)).translate(_FINALS)


def _as_written_in_the_bible(s: str) -> str:
    """Undo a printed divine name (ה׳, אלקים, a split א-ל) so the letters can be matched."""
    s = re.sub(r"[\u2010\u2011-]", "", s)
    s = re.sub(r"(?<![\u05D0-\u05EA\u05B0-\u05C7])ה[\u05B0-\u05C7]*['’׳](?![\u05D0-\u05EA])", "יהוה", s)
    return re.sub(r"(א[\u05B0-\u05C7]*ל[\u05B0-\u05C7]*ו?[\u05B0-\u05C7]*)ק", r"\1ה", s)


def _common(a: str, b: str) -> int:
    """Length of the longest common subsequence."""
    row = [0] * (len(b) + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], prev + 1 if x == y else max(row[j], row[j - 1])
    return row[-1]


# disjunctive accents that end a clause: etnachta (the half), then the lesser ones a colon can end on
_HALF, _CLAUSE = "\u0591", "\u0592\u0594\u0595\u0597"


class Verse:
    """A database verse (or run of verses) as letter clusters: .cl[i] = letter + vowels, .sep[i] = what
    follows it ('' inside a word, ' ' or a maqaf), .brk[i] = 3 verse end, 2 half, 1 clause, 0 none."""

    def __init__(self, rows: List[str]):
        self.cl, self.sep, self.brk = [], [], []
        for text in rows:
            text = re.sub(r"\*?\([^)]*\)", " ", text)                    # ketiv and notes: keep the qere
            text = re.sub(r"\{.\}|[\[\]*\u05C0\u05C3\u05C6\u034F\u200D]", "", text.replace("\u2014", " "))
            ole = False
            for word, sep in re.findall(r"([^\s\u05BE]+)(\u05BE|\s*)", text):
                level = 2 if _HALF in word else 1 if any(a in word for a in _CLAUSE) else 0
                if "\u05A5" in word and (ole or "\u05AB" in word):       # ole ve-yored
                    level = max(level, 1)
                ole = "\u05AB" in word and "\u05A5" not in word
                got = re.findall(r"[\u05D0-\u05EA][^\u05D0-\u05EA]*", word)
                for c in got:
                    self.cl.append(re.sub(r"[^\u05D0-\u05EA\u05B0-\u05BC\u05BF\u05C1\u05C2\u05C7]", "", c))
                    self.sep.append("")
                    self.brk.append(0)
                if got:
                    self.sep[-1] = "\u05BE" if sep == "\u05BE" else " "
                    self.brk[-1] = level
            if self.brk:
                self.brk[-1], self.sep[-1] = 3, " "
        self.letters = "".join(c[0] for c in self.cl).translate(_FINALS)

    def word_edge(self, i: int) -> bool:
        """Does a word begin at cluster i (or the text end there)?"""
        return i == 0 or i >= len(self.cl) or self.sep[i - 1] != ""


# ------------------------------------------------------------------------------------------ references
_SHORT = {"Psalms": "Ps", "Lamentations": "Lam", "Genesis": "Gen", "Exodus": "Exod", "Leviticus": "Lev",
          "Numbers": "Num", "Deuteronomy": "Deut", "Joshua": "Josh", "Judges": "Judg", "I Samuel": "1 Sam",
          "II Samuel": "2 Sam", "I Kings": "1 Kgs", "II Kings": "2 Kgs", "Isaiah": "Isa", "Jeremiah": "Jer",
          "Ezekiel": "Ezek", "Hosea": "Hos", "Obadiah": "Obad", "Micah": "Mic", "Nahum": "Nah", "Habakkuk": "Hab",
          "Zephaniah": "Zeph", "Haggai": "Hag", "Zechariah": "Zech", "Malachi": "Mal", "Proverbs": "Prov",
          "Song of Songs": "Song", "Ecclesiastes": "Eccl", "Esther": "Esth", "Daniel": "Dan", "Nehemiah": "Neh",
          "I Chronicles": "1 Chr", "II Chronicles": "2 Chr"}
_REF = re.compile(r"^(?:(?P<book>.*?[A-Za-z]\.?)\s+)?(?P<ch>\d+):(?P<a>\d+)[a-d]?(?:\s*[–-]\s*(?P<b>\d+)[a-d]?)?$")
_VERSE_REF = re.compile(r"^(?:vv?\.?|verses?)\s*(?P<a>\d+)[a-d]?(?:\s*[–-]\s*(?P<b>\d+)[a-d]?)?$", re.I)


def parse_ref(s: str, psalm: int) -> Tuple[str, int, int, int]:
    """'Ps 132:18' / '132:18' / 'v. 40' / 'Lam 2:7a' / 'Ps 89:41–42' -> (database book, chapter, first, last)."""
    from src.utils.scripture_verifier import _resolve_book_name
    s = s.strip()
    m = _VERSE_REF.match(s)
    if m:
        book, ch = "Psalms", psalm
    else:
        m = _REF.match(s)
        if not m:
            raise DiagramError(f"not a Bible reference: {s!r}")
        book, ch = _resolve_book_name(m["book"].rstrip(".")) if m["book"] else "Psalms", int(m["ch"])
        if not book:
            raise DiagramError(f"not a book of the Bible: {s!r}")
    a, b = int(m["a"]), int(m["b"] or m["a"])
    if not a <= b <= a + 3:
        raise DiagramError(f"too many verses in one row: {s!r}")
    return book, ch, a, b


def load_verse(ref: Tuple[str, int, int, int], db_path=DB_PATH) -> Verse:
    con = sqlite3.connect(Path(db_path).resolve().as_uri() + "?mode=ro", uri=True)
    try:
        rows = [r[0] for r in con.execute("select hebrew from verses where book_name=? and chapter=? and verse "
                                          "between ? and ? order by verse", ref)]
    finally:
        con.close()
    if len(rows) != ref[3] - ref[2] + 1:
        raise DiagramError(f"no such verse: {ref[0]} {ref[1]}:{ref[2]}")
    return Verse(rows)


# ------------------------------------------------------------------------------- the writer's block, read
def parse_block(body: str) -> Dict:
    """The writer marks a difference [x:...] (its instructions may hold no braces); from here on it is {...}."""
    body = re.sub(r"\[[xX]:([^\]]*)\]", r"{\1}", body)
    fig: Dict = {"title": "", "rows": []}
    for raw in body.splitlines():
        line = raw.strip()
        if not line:
            continue
        m = re.match(r"(?i)^(title|verse)\s*:\s*(.+)$", line)
        if m and m[1].lower() == "title":
            fig["title"] = m[2].strip().strip("*\"“”")
        elif m:
            ref, _, who = m[2].partition("|")
            fig["rows"].append({"ref": ref.strip(), "who": who.strip(), "cells": []})
        else:
            he, eq, en = line.partition("=")
            if not eq or not fig["rows"]:
                raise DiagramError(f"a line it cannot read: {line[:60]!r}")
            if not letters(he) and letters(en):
                he, en = en, he
            he, en = he.strip(), en.strip()
            for s in (he, en):
                if re.search(r"[\[\]{}]", plain(s)) or len(plain(s)) != len(re.sub(r"\[\d:|[\]{}]", "", s)):
                    raise DiagramError(f"marks it cannot read: {line[:60]!r}")
            if not letters(he) or not plain(en).strip():
                raise DiagramError(f"a line without its Hebrew or its English: {line[:60]!r}")
            fig["rows"][-1]["cells"].append([he, en])
    if not fig["title"] or len(fig["rows"]) < 2 or not all(r["cells"] for r in fig["rows"]):
        raise DiagramError("needs a title and at least two verses, each with its words")
    return fig


def _find_section(verse: str, written: str) -> Tuple[int, int]:
    """Where in the verse the written letters belong: the stretch they align with best (all of `written`
    against any part of `verse`). A stray letter must not pull in an earlier part of a long verse."""
    prev = [(0.0, j) for j in range(len(verse) + 1)]       # (score, where the stretch began)
    for i, x in enumerate(written, 1):
        row = [(-float(i), 0)]
        for j, y in enumerate(verse, 1):
            row.append(max((prev[j - 1][0] + (2 if x == y else -1.5), prev[j - 1][1]),
                           (prev[j][0] - 1, prev[j][1]), (row[j - 1][0] - 1, row[j - 1][1])))
        prev = row
    end = max(range(len(prev)), key=lambda j: prev[j][0])
    return prev[end][1], end


def _take_from_database(cells: List[List[str]], v: Verse, name: str) -> Tuple[List[Dict], bool, bool]:
    """The row's cells with their Hebrew replaced by the database's, the writer's marks kept.
    Returns (cells, cut at the start?, cut at the end?)."""
    owner: List[Tuple[int, str]] = []                      # per written letter: (cell, kind)
    written = ""
    for i, (he, _) in enumerate(cells):
        for k, t in parts(_as_written_in_the_bible(he)):
            ls = letters(t)
            written += ls
            owner += [(i, k)] * len(ls)
    at = v.letters.find(written)
    lo, hi = (at, at + len(written)) if at >= 0 else _find_section(v.letters, written)
    if hi <= lo:
        raise DiagramError(f"{name}: the Hebrew is not this verse's")
    if at < 0:
        while not v.word_edge(lo):
            lo -= 1
        while not v.word_edge(hi):
            hi += 1
    elif not (v.word_edge(lo) and v.word_edge(hi)):
        raise DiagramError(f"{name}: cut in the middle of a word")
    target = v.letters[lo:hi]
    sm = difflib.SequenceMatcher(None, target, written, autojunk=False)
    if sm.ratio() < MIN_MATCH:
        raise DiagramError(f"{name}: the Hebrew is not this verse's, or words are missing "
                           f"({sm.ratio():.0%} of its letters match)")
    if not (lo == 0 or v.brk[lo - 1]) or not (hi == len(v.cl) or v.brk[hi - 1]):
        raise DiagramError(f"{name}: quoted neither whole nor to the end of a clause")
    who: List[Optional[Tuple[int, str]]] = [None] * len(target)
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        for b in range(b1, b2) if op == "insert" else ():                            # an "and" the verse does not have: out of the English too
            i = owner[b][0]
            if written[b] == "\u05D5" and (b == 0 or owner[b - 1][0] != i):
                cells[i] = [cells[i][0], re.sub(r"(?i)^((?:\[\d:|\{)?)and\s+", r"\1", cells[i][1])]
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        for j in range(a1, a2):
            if op in ("equal", "replace"):
                who[j] = owner[min(b1 + (j - a1), b2 - 1)]
    start = 0
    for j in range(1, len(who) + 1):                       # a word with no letter written is a word left out
        if v.word_edge(lo + j):
            if not any(who[start:j]):
                raise DiagramError(f"{name}: a word is missing: {''.join(v.cl[lo + start:lo + j])}")
            start = j
    for j in range(len(who)):                              # a letter the writer left out joins its neighbour
        if who[j] is None:
            who[j] = who[j - 1] if j and not v.word_edge(lo + j) else next((w for w in who[j:] if w), who[j - 1])
    seen = {w[0] for w in who}
    # a word belongs to one cell: the one its first letter is in
    for j in range(1, len(who)):
        if not v.word_edge(lo + j) and who[j][0] != who[j - 1][0]:
            who[j] = (who[j - 1][0], who[j][1])
    out: List[Dict] = []
    for i, (_, en) in enumerate(cells):
        idx = [j for j in range(len(who)) if who[j][0] == i]
        if not idx:                                        # its letters went to the cell before
            if out and i in seen:
                out[-1]["en"] += " " + en
                continue
            raise DiagramError(f"{name}: cannot line up {plain(cells[i][0])}")
        ps: List[Tuple[str, str]] = []
        for j in idx:
            sep = v.sep[lo + j]
            last = j == idx[-1]
            k = who[j][1]
            ps.append((k, v.cl[lo + j]))
            if sep and not (last and sep == " "):
                inside = not last and who[j + 1][1] == k   # a space inside one phrase takes its color
                ps.append((k if inside else "", sep))
        out.append({"he": markup(ps), "en": en, "brk": v.brk[lo + idx[-1]]})
    return out, lo > 0, hi < len(v.cl)


# ----------------------------------------------------------------------------------- the rules on marks
def _demote(cell: Dict, kind: str, key: str = "", text: str = None) -> None:
    for k in ((key,) if key else ("he", "en")):
        cell[k] = markup([("", t) if kk == kind and (text is None or t == text) else (kk, t)
                          for kk, t in parts(cell[k])])


def _words(s: str) -> List[str]:
    return [w for w in re.split(r"[\s\u05BE]+", s) if w]


def settle_marks(rows: List[Dict]) -> List[str]:
    """Apply the author's rules in place; returns what was changed. A color with no partner in another
    verse, and red on a word the verses share, become plain text."""
    notes = []

    def pieces():
        return [(r["ref"], c, k, t) for r in rows for c in r["cells"] for k, t in parts(c["he"])]

    changed = True
    while changed:                                         # losing one partner can orphan another
        changed = False
        for ref, c, k, t in pieces():
            if not k.isdigit():
                continue
            a = letters(t)
            ok = any(k == k2 and ref != r2 and _common(a, letters(t2)) >= max(2, min(len(a), len(letters(t2))) / 2)
                     for r2, _, k2, t2 in pieces())
            if not ok or int(k) > MAX_COLORS:
                _demote(c, k, "he", t)
                if k not in {kk for kk, _ in parts(c["he"])}:
                    _demote(c, k, "en")
                notes.append(f"color {k} taken off {t} ({ref}): nothing in the other verses matches it")
                changed = True
                break
    def said_in(he):                                       # a word with "and" on it is still that word
        ws = [letters(w) for w in _words(plain(he))]
        return set(ws) | {w[1:] for w in ws if len(w) > 3 and w[0] == "\u05D5"}

    said = {}
    for r in rows:
        said.setdefault(r["ref"], set()).update(*(said_in(c["he"]) for c in r["cells"]))
    for ref, c, k, t in pieces():
        ws = [letters(w) for w in _words(t)]
        whole = set(ws) <= said_in(c["he"])
        if k == "red" and whole and any(r2 != ref and set(ws) <= s for r2, s in said.items()):
            _demote(c, "red", "he", t)
            _demote(c, "red", "en")
            notes.append(f"red taken off {t} ({ref}): the verses share it")
    for r in rows:                                         # Hebrew and English must say the same thing
        for c in r["cells"]:
            he = {k for k, _ in parts(c["he"]) if k}
            en = {k for k, _ in parts(c["en"]) if k}
            for k in en - he - {"red"}:
                _demote(c, k, "en")
            if he and not en & he and len(he) == 1:
                k = next(iter(he))
                c["en"] = markup([(k, plain(c["en"]))])
    order: Dict[str, str] = {}
    for _, _, k, _ in pieces():
        if k.isdigit():
            order.setdefault(k, str(len(order) + 1))
    for r in rows:
        for c in r["cells"]:
            for key in ("he", "en"):
                c[key] = markup([(order.get(k, k), t) for k, t in parts(c[key])])
    if not order:
        raise DiagramError("no word is shared between its verses")
    return notes


def build(body: str, psalm: int, db_path=DB_PATH) -> Tuple[Dict, List[str]]:
    """A writer's block as a checked diagram, and notes on what was repaired. Raises DiagramError."""
    raw = parse_block(body)
    refs = [parse_ref(r["ref"], psalm) for r in raw["rows"]]
    if len(set(refs)) != len(refs):
        raise DiagramError("the same verse twice")
    elsewhere = any((b, c) != ("Psalms", psalm) for b, c, _, _ in refs)
    rows = []
    for r, ref in zip(raw["rows"], refs):
        b, c, v1, v2 = ref
        span = f"{v1}" if v1 == v2 else f"{v1}–{v2}"
        label = f"{_SHORT.get(b, b)} {c}:{span}" if elsewhere else f"{'v.' if v1 == v2 else 'vv.'} {span}"
        verse = load_verse(ref, db_path)
        try:
            cells, cut_a, cut_b = _take_from_database(r["cells"], verse, label)
        except DiagramError as e:                          # the writer gets this back (fix_note), so show the verse
            raise DiagramError(f"{e}. The verse reads: {''.join(a + s for a, s in zip(verse.cl, verse.sep)).strip()}")
        rows.append({"ref": label, "who": r["who"][:40], "cells": cells, "cut_start": cut_a, "cut_end": cut_b})
    notes = settle_marks(rows)
    fig = {"title": raw["title"], "rows": rows}
    n = sum(len(wrap_cells(r["cells"], MAX_WIDTH - LABEL)) for r in rows)
    if n > MAX_LINES:
        raise DiagramError(f"too long: {n} lines")
    return fig, notes


# --------------------------------------------------------------------------------- the guide's text
def placeholder(n: int, fig: Dict) -> str:
    title = re.sub(r"[\[\]\n]", "", fig["title"])
    return f"[[Diagram {n} · {title} · {', '.join(r['ref'] for r in fig['rows'])}]]"


def extract(text: str, psalm: int, db_path=DB_PATH) -> Tuple[str, List[Dict], List[str]]:
    """(text with placeholders, diagrams, log lines). At most one diagram in the essay and in each note."""
    figs: List[Dict] = []
    log: List[str] = []
    used = set()
    starts = [m.start() for m in _UNIT.finditer(text)]

    def swap(m):
        unit = sum(s <= m.start() for s in starts)
        first = next((ln.strip() for ln in m[1].splitlines() if ln.strip()), "")[:70]
        try:
            if unit in used:
                raise DiagramError("a second diagram in one note")
            fig, notes = build(m[1], psalm, db_path)
        except DiagramError as e:
            log.append(f"DROPPED ({first}): {e}")
            return "\n"
        used.add(unit)
        figs.append(fig)
        log.extend(f"{fig['title']}: {n}" for n in notes)
        return f"\n{placeholder(len(figs), fig)}\n"

    out = FENCE.sub(swap, text)
    return re.sub(r"\n{3,}", "\n\n", out) if FENCE.search(text) else text, figs, log


def fix_note(draft: str, psalm: int, db_path=DB_PATH) -> str:
    """For the editing turn: the draft's diagrams that would be dropped, and why ('' when all are good)."""
    bad = [ln[len("DROPPED "):] for ln in extract(draft, psalm, db_path)[2] if ln.startswith("DROPPED ")]
    if not bad:
        return ""
    return ("\nThese diagrams cannot be printed as they stand. Correct each one, or take it out:\n\n"
            + "\n".join(f"- {b}" for b in bad) + "\n")


def for_reader(text: str) -> str:
    """The text as the cold reader (and the word counts) should meet it: a line saying what is printed."""
    def swap(m):
        try:
            raw = parse_block(m[1])
        except DiagramError:
            return ""
        return (f'[Printed here: a small diagram, "{raw["title"]}". It sets {", ".join(r["ref"] for r in raw["rows"])}'
                " one above another, Hebrew over English, the words they share in matching colors.]\n")
    return FENCE.sub(swap, text)


def count_blocks(text: str) -> int:
    return len(FENCE.findall(text))


KEEP_NOTE = ("\n\n## Diagrams\n\nYour draft has {n} ```diagram block{s}. Return each one exactly as it is, straight "
             "after the paragraph it belongs to. The reader sees its words side by side, in color, so where the prose "
             "around it still walks through the same words one by one, keep the point and cut the walk.\n")


def keep_note(draft: str) -> str:
    """What an editing turn is told about the draft's diagrams ('' when it has none)."""
    n = count_blocks(draft)
    return KEEP_NOTE.format(n=n, s="" if n == 1 else "s") if n else ""


def isolate(text: str) -> str:
    """Every placeholder a paragraph of its own."""
    return PLACEHOLDER.sub(lambda m: f"\n{m[0].strip()}\n", text)


def restore(before: str, after: str) -> Tuple[str, List[int]]:
    """Put back any placeholder line an edit lost or changed: after the line that followed its old
    predecessor most closely, inside the same verse note. Returns (text, the numbers put back)."""
    old = before.splitlines()
    want = {int(m[1]): m[0].strip() for m in PLACEHOLDER.finditer(before)}
    lines = [ln for ln in after.splitlines()
             if not (ln.strip().startswith("[[Diagram") and ln.strip() not in want.values())]
    back = []
    for n, line in want.items():
        if any(ln.strip() == line for ln in lines):
            continue
        i = next(k for k, ln in enumerate(old) if ln.strip() == line)
        prev = next((old[k] for k in range(i - 1, -1, -1) if old[k].strip()), "")
        scores = [difflib.SequenceMatcher(None, prev, ln).quick_ratio() if ln.strip() else 0 for ln in lines]
        k = max(range(len(lines)), key=scores.__getitem__) if lines else -1
        if k >= 0 and scores[k] >= 0.5:
            lines.insert(k + 1, line)
            back.append(n)
    changed = back or len(lines) != len(after.splitlines())
    return ("\n".join(lines) + ("\n" if after.endswith("\n") else "") if changed else after), back


def diagrams_file(directory: Path, psalm: int) -> Path:
    return Path(directory) / f"psalm_{psalm:03d}_diagrams.json"


def save(figs: List[Dict], directory: Path, psalm: int) -> Path:
    """Always written, so a rerun with no diagrams cannot print an old run's."""
    p = diagrams_file(directory, psalm)
    p.write_text(json.dumps(figs, ensure_ascii=False, indent=1), encoding="utf-8")
    return p


def load(directory: Path, psalm: int) -> List[Dict]:
    p = diagrams_file(directory, psalm)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


# --------------------------------------------------------------------------------------------- layout
FILL = {"1": "FFDD75", "2": "9FCBF2", "3": "B4DE9A", "4": "DCC3EE"}
RED, GREY = "C00000", "6B6B6B"
MAX_WIDTH, LABEL, PAD = 10000, 1230, 130          # twips; the compact page's text block is 10080
HE_PT, EN_PT = 13, 8.5
_fonts: Dict[str, object] = {}


def _length(text: str, pt: float, font: str) -> float:
    """Width in points. Segoe UI stands in for Aptos (close, a little wider); without the fonts, an estimate."""
    if font not in _fonts:
        try:
            from PIL import ImageFont
            _fonts[font] = ImageFont.truetype(f"C:/Windows/Fonts/{font}.ttf", 100)
        except Exception:
            _fonts[font] = None
    f = _fonts[font]
    return f.getlength(text) * pt / 100 if f else len(text) * pt * 0.55


def cell_width(cell: Dict) -> int:
    he = _length(re.sub(r"[\u05B0-\u05BC\u05BF-\u05C7]", "", plain(cell["he"])), HE_PT, "times")
    text = plain(cell["en"])
    bold = 1.08 if "{" in cell["en"] else 1
    en = _length(text, EN_PT, "segoeui") * bold
    if en > he and en > 75 and " " in text:                # a long gloss may take two lines
        w = text.split()
        en = min(max(_length(" ".join(w[:i]), EN_PT, "segoeui"), _length(" ".join(w[i:]), EN_PT, "segoeui"))
                 for i in range(1, len(w))) * 1.08
    return int(max(he, en) * 20) + PAD


def wrap_cells(cells: List[Dict], room: int) -> List[List[Dict]]:
    """The verse as one line, or broken where the verse itself breaks: a verse end or the half first, then
    a clause, else wherever it fits."""
    w = [cell_width(c) for c in cells]
    if sum(w) <= room or len(cells) == 1:
        return [cells]
    fits = [i for i in range(1, len(cells)) if sum(w[:i]) <= room] or [1]
    best = max(fits, key=lambda i: (sum(w[i:]) <= room, cells[i - 1].get("brk", 0),
                                    -abs(sum(w[:i]) - sum(w[i:]))))
    return [cells[:best]] + wrap_cells(cells[best:], room)


# ----------------------------------------------------------------------------------------------- Word
def _el(tag, **attrs):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn("w:" + k), str(v))
    return e


def _runs(p, text: str, size: float, hebrew=False, color=None, bold=False) -> None:
    for kind, t in parts(text):
        r, pr = _el("w:r"), _el("w:rPr")
        if hebrew:
            pr.append(_el("w:rFonts", ascii="Times New Roman", hAnsi="Times New Roman", cs="Times New Roman"))
        if bold or kind == "red":
            pr.append(_el("w:b")); pr.append(_el("w:bCs"))
        c = RED if kind == "red" else color
        if c:
            pr.append(_el("w:color", val=c))
        pr.append(_el("w:sz", val=int(size * 2))); pr.append(_el("w:szCs", val=int(size * 2)))
        if kind in FILL:
            pr.append(_el("w:shd", val="clear", color="auto", fill=FILL[kind]))
        if hebrew:
            pr.append(_el("w:rtl"))
        tx = _el("w:t")
        tx.text = t
        tx.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        r.append(pr); r.append(tx); p.append(r)


def _para(hebrew=False, align="center", before=0, after=0, keep=True):
    p, pr = _el("w:p"), _el("w:pPr")
    pr.append(_el("w:pStyle", val="BodySans"))
    if keep:                                               # a diagram stays on one page
        pr.append(_el("w:keepNext"))
    pr.append(_el("w:keepLines"))
    pr.append(_el("w:bidi", val=1 if hebrew else 0))
    pr.append(_el("w:spacing", before=before, after=after, line=240, lineRule="auto"))
    pr.append(_el("w:jc", val=align))
    p.append(pr)
    return p


def render(fig: Dict, width: int = MAX_WIDTH) -> List:
    """The diagram as Word XML: its title, the table (right to left), the key."""
    from src.utils.divine_names_modifier import DivineNamesModifier
    names = DivineNamesModifier()

    def shown(he: str) -> str:
        """The divine names printed as everywhere else, the marks kept."""
        return names.modify_text(he)

    lines = []                                             # (label, who, [(x0, x1, he, en)], new verse?)
    for r in fig["rows"]:
        cells = [dict(c, he=shown(c["he"])) for c in r["cells"]]
        if r.get("cut_start"):
            cells[0]["he"] = "… " + cells[0]["he"]         # in the cell, so it can never wrap to its own line
        if r.get("cut_end"):
            cells[-1]["he"] += " …"
        for i, line in enumerate(wrap_cells(cells, width - LABEL)):
            x, placed = LABEL, []
            for c in line:
                w = cell_width(c)
                placed.append((x, x + w, c["he"], c["en"]))
                x += w
            lines.append(("" if i else r["ref"], "" if i else r["who"], placed))
    edges: List[int] = []
    for x in sorted({0, LABEL} | {x for *_, pl in lines for a, b, _, _ in pl for x in (a, b)}):
        if not edges or x - edges[-1] > 25:                # Word dislikes hair-thin grid columns
            edges.append(x)

    def snap(x):
        return min(range(len(edges)), key=lambda i: abs(edges[i] - x))

    title = _para(align="left", before=100, after=40)
    _runs(title, re.sub(r"[\[\]{}]", "", fig["title"]), 9.5, bold=True)
    tbl, pr = _el("w:tbl"), _el("w:tblPr")
    pr.append(_el("w:bidiVisual")); pr.append(_el("w:tblW", w=edges[-1], type="dxa"))
    pr.append(_el("w:jc", val="center")); pr.append(_el("w:tblLayout", type="fixed"))
    mar = _el("w:tblCellMar")
    for side in ("left", "right"):
        mar.append(_el("w:" + side, w=30, type="dxa"))
    pr.append(mar); tbl.append(pr)
    grid = _el("w:tblGrid")
    for a, b in zip(edges, edges[1:]):
        grid.append(_el("w:gridCol", w=b - a))
    tbl.append(grid)
    for label, who, placed in lines:
        tr, trPr = _el("w:tr"), _el("w:trPr")
        trPr.append(_el("w:cantSplit")); tr.append(trPr); tbl.append(tr)

        def cell(i, j):
            tc, tp = _el("w:tc"), _el("w:tcPr")
            tp.append(_el("w:tcW", w=edges[j] - edges[i], type="dxa"))
            if j - i > 1:
                tp.append(_el("w:gridSpan", val=j - i))
            tp.append(_el("w:vAlign", val="top"))
            tc.append(tp); tr.append(tc)
            return tc

        def fill(tc, text, size, **kw):
            p = _para(**{k: kw.pop(k) for k in ("hebrew", "align", "after") if k in kw})
            _runs(p, text, size, **kw)
            tc.append(p)

        at = snap(LABEL)
        tc = cell(0, at)
        fill(tc, label or " ", 9, align="left", bold=True)
        if who:
            fill(tc, who, 8, align="left", color=GREY)
        for a, b, he, en in placed:
            i, j = max(at, snap(a)), snap(b)
            tc = cell(i, j)
            p = _para(hebrew=True)
            _runs(p, he, HE_PT, hebrew=True)
            tc.append(p)
            fill(tc, en, EN_PT, after=70)
            at = j
        if at < len(edges) - 1:
            fill(cell(at, len(edges) - 1), " ", 2)
    used = sorted({k for *_, pl in lines for _, _, he, _ in pl for k, _ in parts(he) if k in FILL})
    red = any(k == "red" for *_, pl in lines for _, _, he, en in pl for k, _ in parts(he) + parts(en))
    key = _para(align="left", before=40, after=120, keep=False)
    _runs(key, " ".join(f"[{k}:   ]" for k in used) + "  Same color: the same words."
          + ("     {Red:}  an important difference." if red else ""), 8, color=GREY)
    return [title, tbl, key]
