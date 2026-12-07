"""Session 421: a reading PDF for the author. Psalm 89's production essay (Gemini 4 Argon, S418, after the fact
check and Argon's revision, BEFORE the copy editor, so both essays stand at the same stage), then the GLM-5.4 essay
edited from Carbon's helper notes (S420 recipe `helper3`, after the fact check + GLM's revision), then Carbon's
notes as an appendix. Rendering as S420's render_pdf.py. The DOCX stays here; the PDF goes to the study-guide
folder."""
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

PSALM = 89
HERE = Path(__file__).resolve().parent
DOCX = HERE / "Psalm 89 - Argon essay and GLM essay with Carbon helper.docx"
DEST = ROOT / "Documents" / "Psalm study guide" / "Psalm 89 - Argon essay and GLM essay with Carbon helper.pdf"


def argon_essay() -> str:
    md = (ROOT / "output" / f"psalm_{PSALM}" / f"psalm_{PSALM:03d}_revised.md").read_text(encoding="utf-8")
    start = md.index("## Introduction")
    end = md.index("---LITURGICAL-SECTION-START---")
    # revised.md keeps one newline between paragraphs; the essay files (and the DOCX build) use a blank line
    # after every line, quote lines included
    return "\n\n".join(line for line in md[start:end].splitlines() if line.strip())


def glm_essay() -> str:
    return (HERE / "helper3" / "essay_revised.md").read_text(encoding="utf-8")


ESSAYS = [(argon_essay, "Gemini 4 Argon (production, before the copy editor)"),
          (glm_essay, "GLM-5.4, edited from Carbon's helper notes")]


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


def notes_body(md: str) -> str:
    return re.sub(r"(?m)^#{1,3}\s+", "#### ", md.strip())


def main():
    gen = DocumentGenerator(PSALM, HERE / "x", HERE / "x", HERE / "x", DOCX)
    doc = gen.document
    for i, (get, label) in enumerate(ESSAYS):
        sec = doc.sections[0] if i == 0 else doc.add_section(WD_SECTION.NEW_PAGE)
        set_header(sec, f"Psalm {PSALM} · Introduction essay · {label}")
        doc.add_heading(label, level=2)
        gen._process_introduction_content(end_hebrew_quotations(punctuate_biblical_quotations(body(get()))),
                                          style="BodySans")
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    set_header(sec, f"Psalm {PSALM} · Appendix · Gemini 4 Carbon's helper notes on the GLM draft")
    doc.add_heading("Appendix: Gemini 4 Carbon's helper notes on the GLM draft", level=2)
    gen._process_introduction_content(notes_body((HERE / "helper3" / "helper_notes.md").read_text(encoding="utf-8")),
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
