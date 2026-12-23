# -*- coding: utf-8 -*-
"""PROTOTYPE (round 2): diagrams of how one verse reuses, reorders or changes another, as native Word tables.

Nothing in src/ uses this. It inserts sample figures into a COPY of a finished guide.

A figure is a set of rows, right to left; each row is a verse (or a line of one), pointed Hebrew over a
small English gloss. The author's rules (round 2), all enforced by `validate`:
    [1:text] [2:text] [3:text]   a fill colour = the SAME word or phrase in the verses compared; one colour
                                 per shared element; it covers only what is common ("fences", not "her")
    {text}                       red = an interesting DIFFERENCE; never on anything the verses share
    whole verses                 a row group quotes its whole verse, or a whole half (to/from the etnachta)
Plain text is context: neither shared nor worth pointing at.
"""
import re, sqlite3, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt
from docx.text.paragraph import Paragraph
from PIL import ImageFont
from src.utils.divine_names_modifier import DivineNamesModifier

FILL = {'1': 'FFDD75', '2': '9FCBF2', '3': 'B4DE9A'}
DARK = {'1': 'D9A300', '2': '3F8FD6'}         # the crossing lines, in the colours they join
RED, GREY = 'C00000', '6B6B6B'
MAX_WIDTH, LABEL, PAD = 10000, 1230, 130      # twips
HE_PT, EN_PT = 13, 8.5
_names = DivineNamesModifier()
_he_font = ImageFont.truetype('C:/Windows/Fonts/times.ttf', 130)
_en_font = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 85)
MARK = re.compile(r'\[(\d):([^\]]*)\]|\{([^}]*)\}|([^\[{]+)')


def parts(s):
    """[(kind, text)]: kind is '1'/'2'/'3' (shared), 'red' (different) or '' (context)."""
    return [(m[1], m[2]) if m[1] else ('red', m[3]) if m[3] is not None else ('', m[4])
            for m in MARK.finditer(s or '')]


def plain(s):
    return ''.join(t for _, t in parts(s))


# ---------- the rules, checked against tanakh.db ----------
def bare(s):
    s = re.sub(r'\{.\}', '', s)
    s = re.sub(r'[\u0591-\u05AF\u05BD\u05C0\u05C3]', '', s.replace('\u05BE', ' '))
    s = unicodedata.normalize('NFD', s.replace('\u05C7', '\u05B8'))
    return re.sub(r'\s+', ' ', s).strip()


def letters(s):
    s = re.sub(r'[^\u05D0-\u05EA]', '', unicodedata.normalize('NFD', s))
    return s.translate(str.maketrans('ךםןףץ', 'כמנפצ'))


def common(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], prev + 1 if x == y else max(row[j], row[j - 1])
    return row[-1]


def validate(fig):
    con = sqlite3.connect(ROOT / 'database' / 'tanakh.db')
    said, shared, red = {}, [], []
    for row in fig['rows']:
        if not isinstance(row, dict):
            continue
        ref = row['ref']
        for c in filter(None, row['cells']):
            said.setdefault(ref, []).append(plain(c[0]))
            shared += [(k, ref, letters(t)) for k, t in parts(c[0]) if k.isdigit()]
            red += [(ref, bare(t)) for k, t in parts(c[0]) if k == 'red']
            he_k, en_k = ({k for k, _ in parts(x) if k.isdigit()} for x in c)
            if he_k != en_k:
                raise ValueError(f'colours differ between Hebrew and gloss: {c}')
    for ref, cells in said.items():
        full = con.execute('select hebrew from verses where book_name=? and chapter=? and verse=?', ref).fetchone()[0]
        cut = re.search(r'\u0591[^ \u05BE]*[ \u05BE]', full)
        allowed = [full] + ([full[:cut.end()], full[cut.end():]] if cut else [])
        if bare(' '.join(cells)) not in map(bare, allowed):
            raise ValueError(f'{ref} is not quoted whole (or as a whole half): {" ".join(cells)}')
    for k, ref, t in shared:
        if not any(k == k2 and ref != r2 and common(t, t2) >= 2 for k2, r2, t2 in shared):
            raise ValueError(f'colour {k} on {t} in {ref} has no partner in another verse')
    for ref, t in red:
        for r2, cells in said.items():
            if r2 != ref and ' ' not in t and len(letters(t)) > 2 and f' {t} ' in f' {bare(" ".join(cells))} ':
                raise ValueError(f'red word {t} is shared by {ref} and {r2}')


# ---------- XML ----------
def el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn('w:' + k), str(v))
    return e


def add_runs(p, text, size, hebrew=False, color=None, bold=False):
    for kind, t in parts(text):
        r, pr = OxmlElement('w:r'), OxmlElement('w:rPr')
        if hebrew:
            pr.append(el('w:rFonts', ascii='Times New Roman', hAnsi='Times New Roman', cs='Times New Roman'))
        if bold or kind == 'red':
            pr.append(el('w:b')); pr.append(el('w:bCs'))
        c = RED if kind == 'red' else color
        if c:
            pr.append(el('w:color', val=c))
        pr.append(el('w:sz', val=int(size * 2))); pr.append(el('w:szCs', val=int(size * 2)))
        if kind in FILL:
            pr.append(el('w:shd', val='clear', color='auto', fill=FILL[kind]))
        if hebrew:
            pr.append(el('w:rtl'))
        tx = OxmlElement('w:t'); tx.text = t
        tx.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        r.append(pr); r.append(tx); p.append(r)


def para(tc, hebrew=False, align='center', after=0):
    p, pr = OxmlElement('w:p'), OxmlElement('w:pPr')
    for e in (el('w:pStyle', val='BodySans'), el('w:keepNext'), el('w:keepLines'),
              el('w:bidi', val=1 if hebrew else 0),
              el('w:spacing', before=0, after=after, line=240, lineRule='auto'), el('w:jc', val=align)):
        pr.append(e)
    p.append(pr); tc.append(p)
    return p


def text_width(cell):
    he = _he_font.getlength(re.sub(r'[\u0591-\u05BD\u05BF-\u05C7]', '', _names.modify_text(plain(cell[0])))) / 10
    en = _en_font.getlength(plain(cell[1])) / 10
    en *= 1.08 if '{' in cell[1] else 1        # bold
    if en > he and en > 75 and ' ' in plain(cell[1]):    # a long gloss may take two lines
        w = plain(cell[1]).split()
        en = min(max(_en_font.getlength(' '.join(w[:i])), _en_font.getlength(' '.join(w[i:]))) / 10 * 1.08
                 for i in range(1, len(w)))
    return int(max(he, en) * 20) + PAD


def layout(fig):
    """[(row, [(x0, x1, cell)])] in twips from the right. Rows with `columns` share column edges."""
    cols = {}
    for row in fig['rows']:
        if isinstance(row, dict) and row['columns']:
            for i, c in enumerate(row['cells']):
                cols[i] = max(cols.get(i, 0), text_width(c) if c else 0)
    out = []
    for row in fig['rows']:
        x, placed = LABEL, []
        if isinstance(row, dict):
            for i, c in enumerate(row['cells']):
                w = cols[i] if row['columns'] else text_width(c)
                if c:
                    placed.append((x, x + w, c))
                x += w
            if x > MAX_WIDTH:
                raise ValueError(f'{fig["title"]}: row {row["label"]} is {x} wide; split it over two rows')
        out.append((row, placed))
    return out


def centre(placed, colour):
    xs = [(a, b) for a, b, c in placed if any(k == colour for k, _ in parts(c[0]))]
    return (min(a for a, _ in xs) + max(b for _, b in xs)) // 2


def figure(doc, fig):
    validate(fig)
    rows, out = layout(fig), []
    # crossing lines: one X between two rows whose two colours change places
    for i, (row, _) in enumerate(rows):
        if row == 'cross':
            up, down = rows[i - 1][1], rows[i + 1][1]
            xs = [centre(up, '1'), centre(up, '2'), centre(down, '1'), centre(down, '2')]
            ends = sorted(((xs[0] + xs[3]) // 2, (xs[1] + xs[2]) // 2))
            # x runs from the right, so the upper row's LEFT-hand colour has the larger x
            rows[i] = ('cross', [(*ends, ('2', '1') if xs[1] > xs[0] else ('1', '2'))])
    edges = sorted({0, LABEL} | {x for _, pl in rows for a, b, _ in pl for x in (a, b)})
    snapped = []
    for x in edges:                            # Word dislikes hair-thin grid columns
        if not snapped or x - snapped[-1] > 25:
            snapped.append(x)

    def snap(x):
        return min(range(len(snapped)), key=lambda i: abs(snapped[i] - x))

    def text_par(before, after, keep):
        p = OxmlElement('w:p'); P = Paragraph(p, doc._body); P.style = doc.styles['BodySans']
        P.paragraph_format.space_before, P.paragraph_format.space_after = Pt(before), Pt(after)
        P.paragraph_format.keep_with_next = keep
        out.append(p)
        return p

    add_runs(text_par(5, 2, True), fig['title'], 9.5, bold=True)
    tbl, pr = OxmlElement('w:tbl'), OxmlElement('w:tblPr')
    pr.append(el('w:bidiVisual')); pr.append(el('w:tblW', w=snapped[-1], type='dxa'))
    pr.append(el('w:jc', val='center')); pr.append(el('w:tblLayout', type='fixed'))
    mar = OxmlElement('w:tblCellMar')
    for side in ('left', 'right'):
        mar.append(el('w:' + side, w=30, type='dxa'))
    pr.append(mar); tbl.append(pr)
    grid = OxmlElement('w:tblGrid')
    for a, b in zip(snapped, snapped[1:]):
        grid.append(el('w:gridCol', w=b - a))
    tbl.append(grid)

    for row, placed in rows:
        tr, trPr = OxmlElement('w:tr'), OxmlElement('w:trPr')
        trPr.append(el('w:cantSplit'))
        if isinstance(row, str):
            trPr.append(el('w:trHeight', val=260 if row == 'cross' else 90, hRule='exact'))
        tr.append(trPr); tbl.append(tr)
        at = 0

        def cell(i, j, cross=None):
            tc, tp = OxmlElement('w:tc'), OxmlElement('w:tcPr')
            tp.append(el('w:tcW', w=snapped[j] - snapped[i], type='dxa'))
            if j - i > 1:
                tp.append(el('w:gridSpan', val=j - i))
            if cross:
                b = OxmlElement('w:tcBorders')
                for d, k in zip(('tl2br', 'tr2bl'), cross):
                    b.append(el('w:' + d, val='single', sz=12, space=0, color=DARK[k]))
                tp.append(b)
            tp.append(el('w:vAlign', val='top'))
            tc.append(tp); tr.append(tc)
            return tc

        def blank(i, j):
            if j > i:
                add_runs(para(cell(i, j)), ' ', 2)

        if isinstance(row, dict):
            at = snap(LABEL)
            tc = cell(0, at)
            add_runs(para(tc, align='left'), row['label'], 9, bold=True)
            if row['who']:
                add_runs(para(tc, align='left'), row['who'], 8, color=GREY)
        for a, b, c in placed:
            i, j = snap(a), snap(b)
            blank(at, i)
            cross = c if row == 'cross' else None
            tc = cell(i, j, cross)
            if cross:
                add_runs(para(tc), ' ', 2)
            else:
                add_runs(para(tc, hebrew=True), _names.modify_text(c[0]), HE_PT, hebrew=True)
                add_runs(para(tc, after=50), c[1], EN_PT)
            at = j
        blank(at, len(snapped) - 1)
    out.append(tbl)
    used = sorted({k for r, _ in rows if isinstance(r, dict) for c in r['cells'] if c
                   for k, _ in parts(c[0]) if k in FILL})
    swatch = ' '.join(f'[{k}:   ]' for k in used)
    add_runs(text_par(3, 7, False), f'{swatch}  Same color: the same words.     {{Red:}}  an important difference.', 8, color=GREY)
    return out


def insert_after(doc, needle, fig, start=''):
    """Insert the figure after the one body paragraph holding `needle` (after `start`, if given)."""
    on, hits = not start, []
    for p in doc.paragraphs:
        on = on or p.text.strip() == start
        if on and needle in p.text:
            hits.append(p)
            if start:
                break
    if len(hits) != 1:
        raise ValueError(f'{len(hits)} paragraphs hold {needle!r}')
    at = hits[0]._p
    for e in figure(doc, fig):
        at.addnext(e); at = e
