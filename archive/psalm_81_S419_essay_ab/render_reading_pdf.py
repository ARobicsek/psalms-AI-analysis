"""Session 419: a reading PDF for the author: Psalm 81 (Hebrew | English, as the guide prints it),
then the four revised essays, each in its own section whose page header names the writer model.
Rendering is the guide's own (DocumentGenerator internals, including its final RTL/end-mark/font
passes). The DOCX stays here; only the PDF goes to the study-guide folder."""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from docx.enum.section import WD_SECTION  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Pt, RGBColor  # noqa: E402

from src.data_sources.tanakh_database import TanakhDatabase  # noqa: E402
from src.utils.document_generator import DocumentGenerator, add_page_number, export_pdf  # noqa: E402
from src.utils.hebrew_punctuation import end_hebrew_quotations, punctuate_biblical_quotations  # noqa: E402

HERE = Path(__file__).resolve().parent
ARMS = [("gemini-4-argon", "Gemini 4 Argon"),
        ("gemini-4-carbon", "Gemini 4 Carbon"),
        ("gpt-6.2-sol", "GPT-6.2 Sol"),
        ("gpt-6.2-sol-long", "GPT-6.2 Sol (asked for 2,200–2,600 words)")]
DOCX = HERE / "Psalm 81 - Four essays with the psalm.docx"
DEST = ROOT / "Documents" / "Psalm study guide" / "Psalm 81 - Four essays with the psalm.pdf"
TITLE = "Psalm 81: four introduction essays"
WITH_PSALM = True
if sys.argv[1:] == ["glm"]:   # the GLM-5.4 essay alone, same layout
    ARMS = [("glm-5.4-long", "GLM-5.4 (asked for 2,200–2,600 words)")]
    DOCX = HERE / "Psalm 81 - Essay test (GLM-5.4).docx"
    DEST = ROOT / "Documents" / "Psalm study guide" / "Psalm 81 - Essay test (GLM-5.4).pdf"
    TITLE = "Psalm 81: the introduction essay by GLM-5.4"
    WITH_PSALM = False   # the author: no psalm at the start of this one


def set_header(section, text):
    h = section.header
    h.is_linked_to_previous = False
    p = h.paragraphs[0] if h.paragraphs else h.add_paragraph()
    p.text = ""
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run(text)
    r.font.name = "Aptos"
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)


def body(md: str) -> str:
    md = re.sub(r"(?m)^# Commentary on Psalm \d+\s*$", "", md)
    md = re.sub(r"(?m)^## Introduction\s*$", "", md)
    md = re.sub(r"(?m)^#{3,4}\s*INTRODUCTION ESSAY\s*$", "", md)
    return md.strip()


def main():
    gen = DocumentGenerator(81, HERE / "x", HERE / "x", HERE / "x", DOCX)
    doc = gen.document
    psalm = TanakhDatabase().get_psalm(81)
    text = {v.verse: {"hebrew": v.hebrew, "english": v.english} for v in psalm.verses}

    if WITH_PSALM:
        set_header(doc.sections[0], "Psalm 81")
        doc.add_heading(TITLE, level=1)
        gen._format_psalm_text(81, text)

    for i, (key, label) in enumerate(ARMS):
        sec = doc.add_section(WD_SECTION.NEW_PAGE) if (WITH_PSALM or i) else doc.sections[0]
        set_header(sec, f"Psalm 81 · Introduction essay · Writer: {label}")
        doc.add_heading(f"Writer: {label}", level=2)
        md = body((HERE / key / "essay_revised.md").read_text(encoding="utf-8"))
        gen._process_introduction_content(end_hebrew_quotations(punctuate_biblical_quotations(md)),
                                          style="BodySans")

    f = doc.sections[0].footer
    add_page_number(f.paragraphs[0] if f.paragraphs else f.add_paragraph())
    gen._join_rtl_runs_across_whitespace()
    gen._attach_hebrew_end_marks()
    gen._mirror_bold_to_complex_script()
    gen._fix_complex_script_fonts()
    doc.save(DOCX)
    pdf = Path(export_pdf(DOCX))
    shutil.copyfile(pdf, DEST)
    print(DEST)


if __name__ == "__main__":
    main()
