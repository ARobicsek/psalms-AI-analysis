"""Session 419: one DOCX (+ PDF) holding the three revised Ps 81 essays, labelled, with a summary
table. Each essay goes through the guide's own introduction rendering (punctuation, divine-name
converter, Hebrew runs) exactly as DocumentGenerator.generate does it."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from docx.shared import Pt  # noqa: E402

from src.utils.document_generator import DocumentGenerator, export_pdf  # noqa: E402
from src.utils.hebrew_punctuation import end_hebrew_quotations, punctuate_biblical_quotations  # noqa: E402

HERE = Path(__file__).resolve().parent
ARMS = [("gemini-4-argon", "Gemini 4 Argon (control; retires Dec 15)"),
        ("gemini-4-carbon", "Gemini 4 Carbon (Argon's replacement)"),
        ("gpt-6.2-sol", "GPT-6.2 Sol"),
        ("gpt-6.2-sol-long", "GPT-6.2 Sol, asked for 2,200–2,600 words")]
OUT = ROOT / "Documents" / "Psalm study guide" / "Psalm 81 - Essay test (Argon, Carbon, Sol, Sol long).docx"


def body(md: str) -> str:
    md = re.sub(r"(?m)^# Commentary on Psalm \d+\s*$", "", md)
    md = re.sub(r"(?m)^## Introduction\s*$", "", md)
    return md.strip()


def main():
    gen = DocumentGenerator(81, HERE / "x", HERE / "x", HERE / "x", OUT)
    doc = gen.document
    doc.add_heading("Psalm 81: the introduction essay, four versions", level=1)
    doc.styles["Heading 1"].paragraph_format.space_after = Pt(12)
    rows = []
    for key, label in ARMS:
        r = json.loads((HERE / key / "result.json").read_text(encoding="utf-8"))
        f = json.loads((HERE / key / "finish_result.json").read_text(encoding="utf-8"))
        v = f["verdicts"]
        rows.append((label, r["final"]["words"], r["edit"].split(" (")[0],
                     f"{f['claims']} claims, {v.get('contradicted', 0)} contradicted",
                     f"${r['total_cost_usd'] + f['tracker_total_usd']:.2f}"))
    intro = ("The same prompt (production's essay instructions on Psalm 81's saved dossier), the essay call "
             "and its editing turn, then the fact check and the writer's own revision. "
             "Word counts are before the revision. Costs: writer, edit, fact check and revision. "
             "The last essay is Sol again, with the length line changed to 2,200–2,600 words (and the edit turn "
             "firing above 2,800 words instead of 2,400); everything else is the same prompt.")
    gen._add_paragraph_with_soft_breaks(intro, style="BodySans")
    t = doc.add_table(rows=1, cols=5)
    t.style = "Table Grid"
    for c, h in zip(t.rows[0].cells, ("Writer", "Words", "Edit turn", "Fact check", "Cost")):
        c.text = h
    for row in rows:
        cells = t.add_row().cells
        for c, x in zip(cells, row):
            c.text = str(x)
    for key, label in ARMS:
        doc.add_page_break()
        doc.add_heading(label, level=2)
        md = body((HERE / key / "essay_revised.md").read_text(encoding="utf-8"))
        md = re.sub(r"(?m)^#{3,4}\s*INTRODUCTION ESSAY\s*$", "", md).strip()
        gen._process_introduction_content(end_hebrew_quotations(punctuate_biblical_quotations(md)),
                                          style="BodySans")
    doc.save(OUT)
    print(OUT)
    print(export_pdf(OUT))


if __name__ == "__main__":
    main()
