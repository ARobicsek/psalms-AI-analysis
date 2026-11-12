"""Where did the OLD quote stripper delete a pair the new one keeps, in finished guides?"""
import glob, os, re, sys
sys.path.insert(0, r'C:\dev\personal\psalms')
from src.agents.copy_editor import CopyEditor

OLD = re.compile(
    r'(?<![֐-׿Ͱ-Ͽἀ-῿])'
    r'(?P<open>["\u201C\u201D\u2018\u2019\'])'
    r'(?P<body>[^"\u201C\u201D\u2018\u2019\'A-Za-z\n]*'
    r'[\u0590-\u05FF\u0370-\u03FF\u1F00-\u1FFF]'
    r'[^"\u201C\u201D\u2018\u2019\'A-Za-z\n]*)'
    r'(?P<close>["\u201C\u201D\u2018\u2019\'])'
    r'(?![֐-׿Ͱ-Ͽἀ-῿])'
)
PAIRS = [{'"'}, {'\u201C', '\u201D'}, {"'"}, {'\u2018', '\u2019'}]


def old_strip(text):
    def rep(m):
        o, c = m.group('open'), m.group('close')
        if not any(o in p and c in p for p in PAIRS):
            return m.group(0)
        return m.group('body')
    return OLD.sub(rep, text)


def main():
  root = r'C:\dev\personal\psalms\output'
  for d in sorted(glob.glob(os.path.join(root, 'psalm_*')), key=lambda p: (len(p), p)):
      n = os.path.basename(d).split('_')[1]
      if not n.isdigit():
          continue
      ce = os.path.join(d, f'psalm_{int(n):03d}_copy_edited.md')
      if not os.path.exists(ce):
          continue
      final = open(ce, encoding='utf-8').read()
      # the copy editor's input: revised (S401+) else print_ready
      src = None
      for name in ('revised', 'print_ready'):
          f = os.path.join(d, f'psalm_{int(n):03d}_{name}.md')
          if os.path.exists(f):
              src = open(f, encoding='utf-8').read()
              break
      if src is None:
          continue
      new, _ = CopyEditor._strip_quotes_around_source_text(src)
      old = old_strip(src)
      if new == old:
          continue
      # find spans the old stripped but new kept
      for m in OLD.finditer(src):
          o, c = m.group('open'), m.group('close')
          if not any(o in p and c in p for p in PAIRS):
              continue
          whole = m.group(0)
          kept, _ = CopyEditor._strip_quotes_around_source_text(src[max(0, m.start()-3):m.end()+3])
          if whole in kept:
              ctx_before = src[max(0, m.start() - 25):m.start()]
              ctx_after = src[m.end():m.end() + 25]
              damaged = ctx_before[-12:] + m.group('body') + ctx_after[:12]
              in_final = damaged in final
              print(f'Ps {n}: in_final_damaged={in_final} :: ...{ctx_before}[{whole}]{ctx_after}...'.replace('\n', ' '))


if __name__ == '__main__':
    main()
