# -*- coding: utf-8 -*-
"""Session 424: diagrams of how one verse reuses, reorders or changes another, as native Word tables.

The author: connections between verses (shared words, changed words, a different order) are "sometimes hard
to follow" in prose. Rules the author set on the prototype (archive/verse_diagrams_prototype/):
  * quote the whole verse, or a whole section of it, uninvolved words included;
  * a fill color = what the verses SHARE, one color per shared element, covering only what is common;
  * red = an interesting DIFFERENCE, never on anything the verses share;
  * no connecting lines, and no English (the note gives it); as many diagrams as a note needs.

How one travels (the author: diagrams must not change the writing, so no writing stage knows of them):
  1. the guide is written, checked and edited; then `agents/diagram_placer.py` shows the finished text, its
     paragraphs numbered, to GLM, which returns only diagram blocks and the paragraph each one follows;
  2. `build` checks a block against tanakh.db, takes the pointed Hebrew FROM the database (the model's vowels
     are never trusted) and settles the marks by the rules above. One that cannot be used is left out;
  3. `insert` adds one placeholder line per diagram to edited_intro.md / edited_verses.md,
     `[[Diagram 1 · title · Ps 132:18, Ps 89:40]]`, and `strip` takes them out again to the letter;
     the diagrams themselves are in psalm_NNN_diagrams.json;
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

MAX_COLORS = 4
MAX_LINES = 9
MIN_MATCH = 0.92       # how close the model's letters must be to the database's (spelling slips are repaired)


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

    def words(self, a: int, b: int) -> List[Dict]:
        """The words between two word edges, as unmarked words of a row."""
        out, he = [], ""
        for i in range(a, b):
            he += self.cl[i] + (self.sep[i] if self.sep[i] != " " else "")
            if self.word_edge(i + 1):
                out.append({"he": he, "brk": self.brk[i]})
                he = ""
        return out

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


# ------------------------------------------------------------------------------- a block, read ----------
def _split_words(he: str) -> List[str]:
    """A marked-up line as marked-up words: '[1:a b]c d' -> ['[1:a]', '[1:b]c', 'd']."""
    words: List[List[Tuple[str, str]]] = [[]]
    for k, t in parts(he):
        for i, piece in enumerate(re.split(r"\s+", t)):
            if i:
                words.append([])
            if piece:
                words[-1].append((k, piece))
    return [markup(w) for w in words if letters("".join(t for _, t in w))]


def parse_block(body: str) -> Dict:
    """A block marks a difference [x:...]; from here on it is {...}."""
    body = re.sub(r"\[[xX]:([^\]]*)\]", r"{\1}", body)
    fig: Dict = {"title": "", "rows": []}
    for raw in body.splitlines():
        line = raw.strip()
        if not line:
            continue
        m = re.match(r"(?i)^(title|verse)\s*:\s*(.+)$", line)
        if m and m[1].lower() == "title":
            title = m[2].partition("|")[0].strip().strip("*")   # the "| who" belongs to the verses
            outer = re.fullmatch(r'"([^"]*)"|“([^“”]*)”', title)
            fig["title"] = (outer[1] or outer[2] or "") if outer else title
        elif m:
            ref, _, who = m[2].partition("|")
            fig["rows"].append({"ref": ref.strip(), "who": who.strip(), "cells": []})
        else:
            he, _, en = line.partition("=")                # an English gloss, if one is written, is not printed
            he = (he if letters(he) else en).strip()
            if not fig["rows"] or not letters(he):
                raise DiagramError(f"a line it cannot read: {line[:60]!r}")
            if re.search(r"[\[\]{}]", plain(he)) or len(plain(he)) != len(re.sub(r"\[\d:|[\]{}]", "", he)):
                raise DiagramError(f"marks it cannot read: {line[:60]!r}")
            fig["rows"][-1]["cells"] += _split_words(he)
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


def _take_from_database(cells: List[str], v: Verse, name: str) -> Tuple[List[Dict], bool, bool]:
    """The row's words replaced by the database's, the block's marks kept.
    Returns (cells, cut at the start?, cut at the end?)."""
    owner: List[Tuple[int, str]] = []                      # per written letter: (word, kind)
    written = ""
    for i, he in enumerate(cells):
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
    who: List[Optional[Tuple[int, str]]] = [None] * len(target)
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
    for j in range(len(who)):                              # a letter the block left out joins its neighbour
        if who[j] is None:
            who[j] = who[j - 1] if j and not v.word_edge(lo + j) else next((w for w in who[j:] if w), who[j - 1])
    seen = {w[0] for w in who}
    # a word stays whole, though the block has a space in it
    for j in range(1, len(who)):
        if not v.word_edge(lo + j) and who[j][0] != who[j - 1][0]:
            who[j] = (who[j - 1][0], who[j][1])
    out: List[Dict] = []
    for i, word in enumerate(cells):
        idx = [j for j in range(len(who)) if who[j][0] == i]
        if not idx:
            if i in seen:                                  # its letters went to the word before
                continue
            raise DiagramError(f"{name}: cannot line up {plain(word)}")
        ps: List[Tuple[str, str]] = []
        for j in idx:
            sep = v.sep[lo + j]
            last = j == idx[-1]
            k = who[j][1]
            ps.append((k, v.cl[lo + j]))
            if sep and not (last and sep == " "):
                inside = not last and who[j + 1][1] == k   # a space inside one phrase takes its color
                ps.append((k if inside else "", sep))
        out.append({"he": markup(ps), "brk": v.brk[lo + idx[-1]]})
    # quoted neither whole nor to the end of a clause: the words up to it are added, unmarked
    first, last = lo, hi
    while first > 0 and not v.brk[first - 1]:
        first -= 1
    while last < len(v.cl) and not v.brk[last - 1]:
        last += 1
    return v.words(first, lo) + out + v.words(hi, last), first > 0, last < len(v.cl)


# ----------------------------------------------------------------------------------- the rules on marks
def _demote(cell: Dict, kind: str, text: str) -> None:
    cell["he"] = markup([("", t) if (k, t) == (kind, text) else (k, t) for k, t in parts(cell["he"])])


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
                _demote(c, k, t)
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
            _demote(c, "red", t)
            notes.append(f"red taken off {t} ({ref}): the verses share it")
    order: Dict[str, str] = {}
    for _, _, k, _ in pieces():
        if k.isdigit():
            order.setdefault(k, str(len(order) + 1))
    for r in rows:
        for c in r["cells"]:
            c["he"] = markup([(order.get(k, k), t) for k, t in parts(c["he"])])
    if not order:
        raise DiagramError("no word is shared between its verses")
    return notes


def build(body: str, psalm: int, db_path=DB_PATH) -> Tuple[Dict, List[str]]:
    """A block as a checked diagram, and notes on what was repaired. Raises DiagramError."""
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
        except DiagramError as e:                          # the model gets this back once, so show the verse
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


# words that join verses only by grammar, and the names of God: sharing these is not a connection
_COMMON = set("על אל את כי לא אשר כל מן עד הוא היא אני אנכי אתה את אנחנו הם אם גם או אך רק הנה זה זאת אלה מה מי ב ל כ "
              "עם בין תחת אחר לפני כן פן אין יש היה אמר עשה יהוה אדני אלהים אלוה אל־ שם בלי לכן אז עוד".split())
_NOTE = re.compile(r"(?ms)^\*\*Verses?\s+(\d+)(?:\s*[–-]\s*(\d+))?.*?\*\*[ \t]*$(.*?)(?=^\*\*Verses?\s+\d|\Z)")
_CITED = re.compile(r"((?:[1-3] |I{1,3} )?[A-Z][a-z]+(?: of Songs)?\.?) (\d+):(\d+)")
_OWN = re.compile(r"\b(?:vv?\.|verses?) (\d+)((?:(?:, | and |, and |[–-])\d+)*)")


def offers(notes: str, psalm: int, essay: str = "", db_path=DB_PATH) -> List[str]:
    """Where the guide compares verses that share words: 'Verse 7: Ps 78:33 and v. 9 share ...'.
    Another verse of the Bible sharing two words or more with one verse of the psalm; or a word the note
    follows through three verses of the psalm. Counted by dictionary form, so it finds, it does not judge."""
    from src.utils.scripture_verifier import _resolve_book_name
    con = sqlite3.connect(Path(db_path).resolve().as_uri() + "?mode=ro", uri=True)

    def lemmas(book, ch, v):
        rows = con.execute("select lemma from concordance where book_name=? and chapter=? and verse=? "
                           "and lemma is not null order by position", (book, ch, v))
        return list(dict.fromkeys(r[0] for r in rows if r[0] not in _COMMON))

    try:
        own = {v: lemmas("Psalms", psalm, v) for (v,) in con.execute(
            "select verse from verses where book_name='Psalms' and chapter=? order by verse", (psalm,))}
        out, texts = [], {}
        places = [("Essay", range(0), essay)] + [
            (f"Verse {m[1]}" + (f"–{m[2]}" if m[2] else ""), range(int(m[1]), int(m[2] or m[1]) + 1), m[3])
            for m in _NOTE.finditer(notes)]
        for name, here, text in places:
            for book, ch, v in dict.fromkeys(_CITED.findall(text)):
                full = _resolve_book_name(book.rstrip("."))
                if not full or (full, int(ch)) == ("Psalms", psalm):
                    continue
                theirs = lemmas(full, int(ch), int(v))
                shared = {n: [w for w in theirs if w in ws] for n, ws in own.items()}
                n = max(shared, key=lambda k: (k in here and len(shared[k]) >= 2, len(shared[k])), default=None)
                if n and len(shared[n]) >= 2:
                    out.append(f"{name}: {_SHORT.get(full, full)} {ch}:{v} and v. {n} share {', '.join(shared[n])}")
                    verse = load_verse((full, int(ch), int(v), int(v)), db_path)
                    texts[out[-1]] = "".join(a + b for a, b in zip(verse.cl, verse.sep)).strip()
            cited = set(here)
            for a, more in _OWN.findall(text):
                cited |= {int(a), *map(int, re.findall(r"\d+", more))}
            for w in dict.fromkeys(w for n in here for w in own.get(n, [])):
                verses = [n for n in sorted(cited) if w in own.get(n, [])]
                if len(verses) >= 3:
                    out.append(f"{name}: {w} is in vv. {', '.join(map(str, verses))}")
        return [f + (f"\n  {texts[f]}" if f in texts else "") for f in dict.fromkeys(out)]
    finally:
        con.close()


def insert(text: str, lines: List[Tuple[int, str]]) -> str:
    """`text` with each (line number, placeholder) after that line. Nothing else is touched."""
    out = text.split("\n")
    for i, line in lines:
        out[i] += "\n\n" + line
    return "\n".join(out)


def strip(text: str) -> str:
    """The text without its placeholder lines: the exact reverse of `insert`."""
    return re.sub(r"\n\n\[\[Diagram \d+\b[^\n]*\]\](?=\n|\Z)", "", text)


def isolate(text: str) -> str:
    """Every placeholder a paragraph of its own."""
    return PLACEHOLDER.sub(lambda m: f"\n{m[0].strip()}\n", text)


def diagrams_file(directory: Path, psalm: int) -> Path:
    return Path(directory) / f"psalm_{psalm:03d}_diagrams.json"


def save(figs: List[Dict], directory: Path, psalm: int, guide: str = "") -> Path:
    """`guide`: the hash of the text they were placed in; the same text takes them back without a new call."""
    p = diagrams_file(directory, psalm)
    p.write_text(json.dumps({"guide": guide, "diagrams": figs}, ensure_ascii=False, indent=1), encoding="utf-8")
    return p


def saved(directory: Path, psalm: int) -> Dict:
    p = diagrams_file(directory, psalm)
    d = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    return {"guide": "", "diagrams": d} if isinstance(d, list) else d


def load(directory: Path, psalm: int) -> List[Dict]:
    return saved(directory, psalm).get("diagrams", [])


# --------------------------------------------------------------------------------------------- layout
FILL = {"1": "FFDD75", "2": "9FCBF2", "3": "B4DE9A", "4": "DCC3EE"}
RED, GREY = "C00000", "6B6B6B"
MAX_WIDTH, LABEL, SPACE = 10000, 2800, 80          # twips; the compact page's text block is 10080
HE_PT = 14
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
    return int(he * 20) + SPACE


def join_words(cells: List[Dict]) -> str:
    """The words as one running line; the space inside a colored phrase takes its color."""
    ps: List[Tuple[str, str]] = []
    for c in cells:
        new = parts(c["he"])
        if ps and not ps[-1][1].endswith("\u05BE"):
            ps.append((ps[-1][0] if ps[-1][0] == new[0][0] else "", " "))
        ps += new
    return markup(ps)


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
    """The diagram as Word XML: its title, the table (right to left: reference, verse), the key."""
    from src.utils.divine_names_modifier import DivineNamesModifier
    names = DivineNamesModifier()                          # printed as everywhere else, the marks kept

    label = max(_length(r["ref"], 9, "segoeuib") + _length("   " + r["who"], 8, "segoeui") for r in fig["rows"])
    label = min(int(label * 20) + 300, LABEL)
    rows = []                                              # (row, its lines)
    for r in fig["rows"]:
        cells = [dict(c, he=names.modify_text(c["he"])) for c in r["cells"]]
        if r.get("cut_start"):
            cells[0]["he"] = "… " + cells[0]["he"]         # in the word, so it can never wrap to its own line
        if r.get("cut_end"):
            cells[-1]["he"] += " …"
        rows.append((r, wrap_cells(cells, width - label - 260)))
    verse = min(max(sum(map(cell_width, ln)) for _, lines in rows for ln in lines) + 260, width - label)

    title = _para(align="left", before=100, after=40)
    _runs(title, re.sub(r"[\[\]{}]", "", fig["title"]), 9.5, bold=True)
    tbl, pr = _el("w:tbl"), _el("w:tblPr")
    pr.append(_el("w:bidiVisual")); pr.append(_el("w:tblW", w=label + verse, type="dxa"))
    pr.append(_el("w:jc", val="center")); pr.append(_el("w:tblLayout", type="fixed"))
    mar = _el("w:tblCellMar")
    for side in ("left", "right"):
        mar.append(_el("w:" + side, w=80, type="dxa"))
    pr.append(mar); tbl.append(pr)
    grid = _el("w:tblGrid")
    for w in (label, verse):
        grid.append(_el("w:gridCol", w=w))
    tbl.append(grid)
    for r, lines in rows:
        tr, trPr = _el("w:tr"), _el("w:trPr")
        trPr.append(_el("w:cantSplit")); tr.append(trPr); tbl.append(tr)

        def cell(w, *paragraphs):
            tc, tp = _el("w:tc"), _el("w:tcPr")
            tp.append(_el("w:tcW", w=w, type="dxa")); tp.append(_el("w:vAlign", val="top"))
            tc.append(tp); tr.append(tc)
            for p in paragraphs:
                tc.append(p)

        ref = _para(align="left", before=60)
        _runs(ref, r["ref"], 9, bold=True)
        if r["who"]:
            _runs(ref, "   " + r["who"], 8, color=GREY)
        cell(label, ref)
        hebrew = []
        for i, line in enumerate(lines):
            p = _para(hebrew=True, align="left", after=80 if i == len(lines) - 1 else 0)   # "left" = start = right
            _runs(p, join_words(line), HE_PT, hebrew=True)
            hebrew.append(p)
        cell(verse, *hebrew)
    kinds = {k for r in fig["rows"] for c in r["cells"] for k, _ in parts(c["he"])}
    key = _para(align="left", before=40, after=120, keep=False)
    _runs(key, " ".join(f"[{k}:   ]" for k in sorted(kinds & set(FILL))) + "  Same color: the same words."
          + ("     {Red:}  an important difference." if "red" in kinds else ""), 8, color=GREY)
    return [title, tbl, key]
