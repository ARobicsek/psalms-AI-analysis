"""Restore quote pairs the old copy-editor stripper deleted (S415). Usage: repair_quotes.py N [--write]"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, r'C:\dev\personal\psalms')
from sweep_strip import OLD, PAIRS  # noqa: E402  (module runs its sweep on import only under __main__)
from src.agents.copy_editor import CopyEditor

n = int(sys.argv[1]); write = '--write' in sys.argv
d = rf'C:\dev\personal\psalms\output\psalm_{n}'
src = None
for name in ('revised', 'print_ready'):
    f = os.path.join(d, f'psalm_{n:03d}_{name}.md')
    if os.path.exists(f):
        src = open(f, encoding='utf-8').read(); break

fixes = []
for m in OLD.finditer(src):
    o, c = m.group('open'), m.group('close')
    if not any(o in p and c in p for p in PAIRS):
        continue
    kept, _ = CopyEditor._strip_quotes_around_source_text(src[max(0, m.start()-3):m.end()+3])
    if m.group(0) not in kept:
        continue
    b = src[max(0, m.start() - 12):m.start()]
    a = src[m.end():m.end() + 12]
    fixes.append((b + m.group('body') + a, b + m.group(0) + a))

for name in ('copy_edited', 'edited_intro', 'edited_verses'):
    f = os.path.join(d, f'psalm_{n:03d}_{name}.md')
    if not os.path.exists(f):
        continue
    t = open(f, encoding='utf-8').read()
    done = 0
    for bad, good in fixes:
        k = t.count(bad)
        if k == 1:
            t = t.replace(bad, good); done += 1
        elif k > 1:
            print(f'  {name}: AMBIGUOUS ({k}x): {bad!r}')
    print(f'{name}: {done} restored')
    if write and done:
        open(f, 'w', encoding='utf-8', newline='').write(t)
