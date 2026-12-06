"""Session 420: a reading PDF for the author. The S419 GLM-5.4 essay (no edit turn), then the
three GLM edits made from each cold critic's notes (all after the fact check + GLM's revision),
then the three critiques as an appendix. Rendering is the guide's own (as S419's
render_reading_pdf.py). The DOCX stays here; the PDF goes to the study-guide folder."""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from docx.enum.section import WD_SECTION  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Pt, RGBColor  # noqa: E402

from src.utils.document_generator import DocumentGenerator, add_page_number, export_pdf  # noqa: E402
from src.utils.hebrew_punctuation import end_hebrew_quotations, punctuate_biblical_quotations  # noqa: E402

HERE = Path(__file__).resolve().parent
S419 = ROOT / "archive" / "psalm_81_S419_essay_ab"
ESSAYS = [(S419 / "glm-5.4-long", "GLM-5.4, no edit (S419)"),
          (HERE / "critic-glm", "GLM-5.4, edited from GLM-5.4's cold read"),
          (HERE / "critic-opus", "GLM-5.4, edited from Opus 5.5's cold read"),
          (HERE / "critic-carbon", "GLM-5.4, edited from Gemini 4 Carbon's cold read")]
CRITIQUES = [(HERE / "critic-glm", "GLM-5.4"), (HERE / "critic-opus", "Opus 5.5"),
             (HERE / "critic-carbon", "Gemini 4 Carbon")]
DOCX = HERE / "Psalm 81 - GLM essay with cold-read critics.docx"
DEST = ROOT / "Documents" / "Psalm study guide" / "Psalm 81 - GLM essay with cold-read critics.pdf"
NOTES_FILE = "critique.md"
if sys.argv[1:] == ["round2"]:   # the author's round 2: section titles; Carbon as a helper
    ESSAYS = [(S419 / "glm-5.4-long", "GLM-5.4, no edit (S419)"),
              (HERE / "sections", "GLM-5.4, edited: section titles only"),
              (HERE / "helper", "GLM-5.4, edited from Carbon's helper notes, with section titles")]
    CRITIQUES = [(HERE / "helper", "Gemini 4 Carbon (helper)")]
    NOTES_FILE = "helper_notes.md"
    DOCX = HERE / "Psalm 81 - GLM essay, sections and helper.docx"
    DEST = ROOT / "Documents" / "Psalm study guide" / "Psalm 81 - GLM essay, sections and helper.pdf"

if sys.argv[1:] == ["round3"]:   # round 3: + the instruction-echo check and "missed chances"
    ESSAYS = [(HERE / "helper", "Round 2: edited from Carbon's helper notes"),
              (HERE / "helper3", "Round 3: + the brief's words and missed chances")]
    CRITIQUES = [(HERE / "helper3", "Gemini 4 Carbon (helper, round 3)")]
    NOTES_FILE = "helper_notes.md"
    DOCX = HERE / "Psalm 81 - GLM essay, helper round 3.docx"
    DEST = ROOT / "Documents" / "Psalm study guide" / "Psalm 81 - GLM essay, helper round 3.pdf"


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


def critique_body(md: str) -> str:
    """Critique headings print below the critic's own heading."""
    return re.sub(r"(?m)^#{1,3}\s+", "#### ", md.strip())


def main():
    gen = DocumentGenerator(81, HERE / "x", HERE / "x", HERE / "x", DOCX)
    doc = gen.document
    first = True
    for d, label in ESSAYS:
        sec = doc.sections[0] if first else doc.add_section(WD_SECTION.NEW_PAGE)
        first = False
        set_header(sec, f"Psalm 81 · Introduction essay · {label}")
        doc.add_heading(label, level=2)
        md = body((d / "essay_revised.md").read_text(encoding="utf-8"))
        gen._process_introduction_content(end_hebrew_quotations(punctuate_biblical_quotations(md)),
                                          style="BodySans")
    for d, label in CRITIQUES:
        sec = doc.add_section(WD_SECTION.NEW_PAGE)
        set_header(sec, f"Psalm 81 · Appendix · Cold read by {label}")
        doc.add_heading(f"Appendix: the cold read by {label}", level=2)
        gen._process_introduction_content(critique_body((d / NOTES_FILE).read_text(encoding="utf-8")),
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
