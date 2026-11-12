"""Old vs new: the lifter (U+2011) and end_hebrew_quotations (nested-quote end) over all guides."""
import glob, os, re, sys
from collections import Counter
sys.path.insert(0, r'C:\dev\personal\psalms')
from src.utils import hebrew_punctuation as hp
from src.utils.document_generator import DocumentGenerator

OLD_END = re.compile(r"([.?!])[*_]*$")
NEW_END = hp._END_MARK
OLD_WORD = r"\**[א-ת][א-ת֑-ֽֿׁׂׄ-ׇ׳״'*͏]*"
OLD_Q = re.compile(
    rf"(?P<heb>{OLD_WORD}(?:{hp._SEP}{OLD_WORD})*)(?P<sep>,?)(?P<sp>[ \t]+)(?P<open>[\"“])(?P<eng>[^\"“”\n]+?)"
    rf"(?P<close>[\"”])(?P<cite>[ \t]*\([^)\n]*\))?(?P<after>[.?!])?")
OLD_WORD_RE = re.compile(OLD_WORD)


def old_end(text):
    def fix(m):
        heb = m.group("heb")
        if len(OLD_WORD_RE.findall(heb)) < hp.MIN_QUOTE_WORDS:
            return m.group(0)
        inner = OLD_END.search(m.group("eng").rstrip())
        mark = inner.group(1) if inner else m.group("after")
        if not mark:
            return m.group(0)
        return heb + mark + m.group(0)[len(heb) + len(m.group("sep")):]
    return OLD_Q.sub(fix, text)


def old_lift(gen, text):
    heb_word = r'[\u05D0-\u05EA\u05F3\u05F4](?:[\u0590-\u05FF]|\*{1,2}(?=[\u0590-\u05FF]))*'
    sep_char = r'[\s:;,./?!()\[\]"\'\-–—\u2026\u05BE\u05C0\u05C3]'
    separator = rf'\*{{0,2}}(?:{sep_char}+\*{{0,2}})+'
    pat = rf'(?<![\u05D0-\u05EA\u0590-\u05FF])({heb_word}(?:{separator}{heb_word}){{5,}})(?![\u05D0-\u05EA])'
    m = re.search(pat, text)
    return m.group(1) if m else None


gen = DocumentGenerator.__new__(DocumentGenerator)
end_changes, lift_changes = Counter(), Counter()
examples = []
for f in sorted(glob.glob(r'C:\dev\personal\psalms\output\psalm_*\psalm_*_copy_edited.md')):
    n = os.path.basename(f).split('_')[1]
    for line in open(f, encoding='utf-8').read().split('\n'):
        a, b = old_end(line), hp.end_hebrew_quotations(line)
        if a != b:
            end_changes[n] += 1
            if len(examples) < 12:
                examples.append(('END', n, b[:0] + next(
                    b[max(0, i - 60):i + 40] for i in range(len(a)) if a[i] != b[i])))
        lo = old_lift(gen, b)
        ln = gen._split_long_hebrew_block(b)
        ln = ln and ln[1]
        if (lo is None) != (ln is None) or (lo and ln and lo not in ln):
            lift_changes[n] += 1
print('end-mark lines changed:', sum(end_changes.values()), dict(end_changes))
print('lift lines changed:', sum(lift_changes.values()), dict(lift_changes))
for e in examples:
    print(e)
