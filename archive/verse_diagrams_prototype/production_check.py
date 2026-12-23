# -*- coding: utf-8 -*-
"""S424, $0: the six Ps 89 samples as ```diagram blocks in a copy of the finished guide's text, through the
production path (diagram_placer.read_reply -> place -> DocumentGenerator -> PDF).
python archive/verse_diagrams_prototype/production_check.py OUT_DIR"""
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent), str(HERE)]
import psalm_89_samples as s  # noqa: E402
from src.agents import diagram_placer as dp  # noqa: E402
from src.utils import verse_diagrams as vd  # noqa: E402
from src.utils.document_generator import DocumentGenerator, export_pdf  # noqa: E402


def block(fig):
    out = [f"title: {fig['title']}"]
    ref = who = None
    for r in fig['rows']:
        if isinstance(r, str):
            continue
        b, c, v = r['ref']
        if r['label'].strip():
            who = r['who'] or who
            out.append(f"verse: {b} {c}:{v}" + (f" | {who}" if who else ''))
        for cell in r['cells']:
            if cell:
                out.append(re.sub(r"\{([^}]*)\}", r"[x:\1]", " = ".join(cell)))
    return "```diagram\n" + "\n".join(out) + "\n```"


def after(shown, find, start=None):
    """The number of the paragraph that holds `find`."""
    at = shown.index(find, shown.index(start) if start else 0)
    return re.findall(r"(?m)^\[P(\d+)\]", shown[:at])[-1]


if __name__ == '__main__':
    out, src, stem = Path(sys.argv[1]).resolve(), Path('output/psalm_89'), 'psalm_089_'
    out.mkdir(parents=True, exist_ok=True)
    texts = [vd.strip((src / f"{stem}{n}.md").read_text(encoding='utf-8')) for n in ('edited_intro', 'edited_verses')]
    shown, paras, units = dp.number(*texts)
    reply = ""
    for find, fig, start in (('To avoid saying', s.VOW, None),
                             ('Look at the verb pair opening Lamentations 2:7', s.TEMPLE, None),
                             ('swaps the costumes', s.COSTUMES, None),
                             ('Our poet lifts both lines almost intact', s.FENCES, None),
                             ('He has made the enemy rejoice over you', s.MIRROR, '**Verse 43**'),
                             ('namely, the ancient covenant curses', s.THREAD, None)):
        reply += block(fig).replace("```diagram\n", f"```diagram\nafter: P{after(shown, find, start)}\n") + "\n\n"
    figs, bad, log = dp.read_reply(reply, paras, units, 89)
    print(len(figs), "of 6 used")
    print("\n".join(bad + log))
    figs = dp.merge(figs)
    placed = dp.place(*texts, figs)                        # raises if the guide's own text would change
    vd.save(figs, out, 89)
    for n, t in zip(('edited_intro', 'edited_verses'), placed):
        (out / f"{stem}{n}.md").write_text(t, encoding='utf-8')
    docx = out / 'Psalm 89 - with verse diagrams (sample).docx'
    stats = src / f"{stem}pipeline_stats.json"
    DocumentGenerator(89, out / f"{stem}edited_intro.md", out / f"{stem}edited_verses.md", stats, docx).generate()
    print(export_pdf(docx))
