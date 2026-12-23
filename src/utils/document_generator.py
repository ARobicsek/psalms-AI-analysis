"""
Generates a print-ready Microsoft Word (.docx) document from the pipeline outputs.
This is designed to mirror the structure and content of the print_ready.md file.

This script takes the final edited introduction and verse commentaries,
parses them, and uses the python-docx library to create a well-formatted
Word document that preserves bidirectional text formatting for Hebrew and English.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, ns 

# Handle imports for both module and script usage
if __name__ == '__main__' and __package__ is None:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
    from src.data_sources.tanakh_database import TanakhDatabase
    from src.utils.divine_names_modifier import DivineNamesModifier
    from src.utils import verse_diagrams
    from src.utils.hebrew_punctuation import end_hebrew_quotations, punctuate_biblical_quotations
    from src.data_sources.sefaria_client import strip_sefaria_footnotes
    from src.utils.pipeline_summary import concordance_methods_summary, echoes_methods_lines, WRITER_HELPER_METHODS_LABEL, deep_research_methods_value, reception_methods_lines, intertext_methods_line
else:
    from ..data_sources.tanakh_database import TanakhDatabase
    from .divine_names_modifier import DivineNamesModifier
    from . import verse_diagrams
    from .hebrew_punctuation import end_hebrew_quotations, punctuate_biblical_quotations
    from ..data_sources.sefaria_client import strip_sefaria_footnotes
    from .pipeline_summary import concordance_methods_summary, echoes_methods_lines, WRITER_HELPER_METHODS_LABEL, deep_research_methods_value, reception_methods_lines, intertext_methods_line



def _commentator_label(name: str) -> str:
    """Bibliography label for a commentator, e.g. "Chomat Anakh" -> "Chomat Anakh (Chida)".

    Imported lazily and defensively: the methodological summary must never be the
    reason a document fails to build, so an import problem degrades to the raw key
    rather than raising.
    """
    try:
        from src.agents.commentary_librarian import display_name
        return display_name(name)
    except Exception:
        return name

def add_page_number(paragraph):
    """
    Adds a page number field to the given paragraph.
    The paragraph should be in a footer.
    """
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    
    # Create the run that will contain the page number field
    run = paragraph.add_run()
    
    # Create the complex field for the page number
    fldChar_begin = OxmlElement('w:fldChar')
    fldChar_begin.set(ns.qn('w:fldCharType'), 'begin')
    
    instrText = OxmlElement('w:instrText')
    instrText.set(ns.qn('xml:space'), 'preserve')
    instrText.text = 'PAGE'
    
    fldChar_end = OxmlElement('w:fldChar')
    fldChar_end.set(ns.qn('w:fldCharType'), 'end')

    run._r.append(fldChar_begin)
    run._r.append(instrText)
    run._r.append(fldChar_end)

class DocumentGenerator:
    """Generates a .docx commentary from pipeline artifacts."""

    # Complex-script font used for native-RTL Hebrew runs. Times New Roman ships with
    # full Hebrew + nikud coverage and matches the surrounding serif body text.
    HEBREW_FONT = 'Times New Roman'

    # Session 387: the writer's summarized reasoning, appended after the methods page.
    APPENDIX_NOTE = (
        "The summarized reasoning the writer (Claude) returned while writing this guide: the API's "
        "thinking display, a summary and not a verbatim trace. It shows what the writer weighed and set "
        "aside. The guide above was afterwards fact-checked and copy edited, so where the two differ, "
        "the guide is the later text.")
    # Session 407: a Gemini writer's appendix is Google's thought summaries, not Claude's.
    APPENDIX_NOTE_GEMINI = (
        "The summarized reasoning the writer ({model}) returned while writing this guide: Google's "
        "thought summaries, written as the model thought, and not a verbatim trace. It shows what the "
        "writer weighed and set aside. The guide above was afterwards fact-checked and copy edited, so "
        "where the two differ, the guide is the later text.")
    # Session 421: GLM-5.4 returns its reasoning as written, and drafts twice, editing from a helper's notes.
    APPENDIX_NOTE_GLM = (
        "The reasoning the writer (GLM-5.4) returned while writing this guide, as the model wrote it. It "
        "shows what the writer weighed and set aside. Each part was drafted, read cold by a second model "
        "(Gemini 4 Carbon), and then edited by the writer from that reader's notes; the writer's reasoning "
        "about the notes follows the words \"Editing pass\". The guide above was afterwards fact-checked and "
        "copy edited, so where the two differ, the guide is the later text.")

    def appendix_note(self) -> str:
        model = writer_model(self.psalm_num)
        if model and model.lower().startswith("glm-"):
            return self.APPENDIX_NOTE_GLM
        if model and model.lower().startswith("gemini-"):
            name = " ".join(w if w[:1].isdigit() else w.capitalize() for w in model.split("-"))
            return self.APPENDIX_NOTE_GEMINI.format(model=name)
        return self.APPENDIX_NOTE

    # Session 387: the compact print layout is the default (the author: the old layout "takes more space
    # on the page than needed"). Same fonts and structure; smaller body, tighter spacing, no forced page
    # breaks, the methods page and the appendix in two columns. compact=False restores the old layout.
    COMPACT_BODY_PT = 10.5
    COMPACT_SMALL_PT = 8      # methods summary and appendix

    def __init__(self, psalm_num: int, intro_path: Path, verses_path: Path, stats_path: Path, output_path: Path,
                 *, appendix_parts: Optional[List[tuple]] = None, compact: bool = True):
        # Session 394: the reader-questions argument (6th, positional) is gone, and the options
        # are keyword-only so an old call still passing a questions file fails loudly.
        self.appendix_parts = [(h, x) for h, x in (appendix_parts or []) if x and x.strip()]
        self.compact = compact
        self.psalm_num = psalm_num
        self.intro_path = intro_path
        self.verses_path = verses_path
        self.stats_path = stats_path
        self.output_path = output_path
        self.document = Document()
        self._set_default_styles()
        self.modifier = DivineNamesModifier()
        # Session 424: the diagrams, beside the text that holds their placeholder lines
        self.diagrams = verse_diagrams.load(Path(intro_path).parent, psalm_num)
        self._diagram_slots: List[tuple] = []

    def _add_diagram_slot(self, line: str):
        """An empty paragraph where diagram N goes. The table replaces it last (_draw_diagrams), so neither
        the compact layout's scaling nor the Hebrew post-processing touches it."""
        n = int(verse_diagrams.PLACEHOLDER.match(line)[1])
        if 1 <= n <= len(self.diagrams):
            self._diagram_slots.append((self.document.add_paragraph(style='BodySans'), self.diagrams[n - 1]))
        else:
            print(f"WARNING: no saved diagram {n} for Psalm {self.psalm_num}; its placeholder is not printed")

    def _draw_diagrams(self):
        width = verse_diagrams.MAX_WIDTH if self.compact else 9300     # the standard page is narrower
        for paragraph, figure in self._diagram_slots:
            slot = paragraph._p
            for element in verse_diagrams.render(figure, width):
                slot.addprevious(element)
            slot.getparent().remove(slot)



    @staticmethod
    def _is_primarily_hebrew(text: str) -> bool:
        """
        Detect if a line is a standalone Hebrew verse line (not mixed Hebrew/English).
        
        A line is a standalone Hebrew verse if:
        - Contains sof-pasuq (׃) - the Hebrew end-of-verse marker
        - Has very few or no ASCII letters (< 5% of total letters)
        
        This is intentionally strict to avoid triggering on English commentary
        paragraphs that contain many Hebrew quotations.
        """
        if not text.strip():
            return False
        
        # Must have sof-pasuq to be considered a complete Hebrew verse line
        has_sof_pasuq = '׃' in text
        if not has_sof_pasuq:
            return False
        
        # Count Hebrew letters (U+05D0-U+05EA)
        hebrew_letters = len(re.findall(r'[\u05D0-\u05EA]', text))
        # Count ASCII letters
        ascii_letters = len(re.findall(r'[a-zA-Z]', text))
        
        total_letters = hebrew_letters + ascii_letters
        if total_letters == 0:
            return False
        
        # Require very low ASCII ratio (< 5%) to be considered primarily Hebrew
        # This excludes mixed paragraphs like "This is the psalm's theological center..."
        ascii_ratio = ascii_letters / total_letters
        
        return ascii_ratio < 0.05





    # ------------------------------------------------------------------
    # Native bidirectional rendering (logical order + w:rtl). This replaces
    # the legacy "reverse the Hebrew + LEFT-TO-RIGHT OVERRIDE" approach, which
    # garbled word order across markdown spans and broke line-wrapping. Word's
    # own bidi engine handles ordering, nikud, and wrapping correctly when each
    # Hebrew run carries w:rtl — exactly how the verse table and Arabic already work.
    # ------------------------------------------------------------------
    @staticmethod
    def _is_hebrew_only_line(text: str) -> bool:
        """True when a whole LINE is quoted Hebrew — Hebrew letters and not one Latin one.

        Markdown emphasis markers (`*`, `_`, backtick) and the punctuation the Hebrew
        brought with it are not Latin letters, so a fully italicised quote line still
        answers True. Callers must pass the WHOLE line: the test is meaningless on a
        markdown fragment, because splitting `the lot (גּוֹרָל), and` on its emphasis
        markers yields a Latin-free fragment out of a line that is ordinary English prose.
        """
        return bool(re.search(r'[֐-׿]', text)) and not re.search(r'[A-Za-z]', text)

    @staticmethod
    def _segment_by_script(text: str, hebrew_line: bool = False) -> List[tuple]:
        """Split text (kept in LOGICAL order — NOT reversed) into [(segment, is_hebrew), ...].

        Whitespace / maqqef / ASCII-hyphen that sits *between* two Hebrew words is glued
        into the Hebrew segment, so a multi-word Hebrew phrase becomes a single RTL run
        (and a trailing space before English correctly stays with the English run).

        `hebrew_line` says the caller's whole LINE is quoted Hebrew (see
        `_is_hebrew_only_line`), and then the fragment is emitted as ONE RTL run with its
        own punctuation inside it. Splitting the trailing `.` / `,` / `;` / `?` into its
        own LTR run — which is what the character walk below does — makes Word's bidi
        engine resolve that mark at the paragraph's LTR level and park it at the RIGHT edge
        of the island, hard against the line's FIRST word, so it reads as if it OPENED the
        sentence instead of closing it. Measured in Word's own PDF output: Amichai's
        `בְּעֶרֶב שַׁבָּת.` drew its Hebrew at x=108.05 and its period at x=155.83 — after
        `בְּעֶרֶב`, not after `שַׁבָּת`. 502 such lines across 38 finished guides.

        Same reasoning `_add_primarily_hebrew_line` already documents for verse headers;
        that path only fires on lines carrying a sof-pasuq, and not one of the 502 has one.
        MIXED prose is deliberately left alone: there the mark after a Hebrew term is the
        ENGLISH sentence's own (`אֱלֹקִים, "God"`), and the island's right edge is exactly
        where an English reader expects it."""
        def is_heb(c: str) -> bool:
            return '֐' <= c <= '׿'

        if hebrew_line:
            stripped = text.strip()
            if stripped and DocumentGenerator._is_hebrew_only_line(stripped):
                lead = text[:len(text) - len(text.lstrip())]
                trail = text[len(text.rstrip()):]
                segs: List[tuple] = []
                if lead:
                    segs.append((lead, False))
                segs.append((stripped, True))
                if trail:
                    segs.append((trail, False))
                return segs

        GLUE = {' ', ' ', '־', '-', '\u2011'}  # space, nbsp, maqqef, ASCII hyphen, and the non-breaking
        # hyphen that splits a converted divine name (S398, divine_names_modifier.SPLIT)
        APOS = {"'", "’"}  # ASCII / curly apostrophe used as a Hebrew abbreviation mark
        n = len(text)
        segs: List[tuple] = []
        cur: List[str] = []
        cur_heb: Optional[bool] = None
        for i, c in enumerate(text):
            if is_heb(c):
                ch = True
            elif c in APOS and i > 0 and is_heb(text[i - 1]):
                ch = True  # geresh-style abbreviation mark stays with its Hebrew letter
            elif c in GLUE and cur_heb:
                j = i + 1
                while j < n and (text[j] in GLUE or text[j] in APOS):
                    j += 1
                ch = (j < n and is_heb(text[j]))
            else:
                ch = False
            if cur_heb is None:
                cur_heb = ch
            if ch == cur_heb:
                cur.append(c)
            else:
                segs.append((''.join(cur), bool(cur_heb)))
                cur, cur_heb = [c], ch
        if cur:
            segs.append((''.join(cur), bool(cur_heb)))
        return segs

    def _mark_run_hebrew(self, run, font_size: Optional[int] = None):
        """Mark a run as native RTL Hebrew: complex-script font + w:rtl (no reversal)."""
        rPr = run._element.get_or_add_rPr()
        rFonts = rPr.find(ns.qn('w:rFonts'))
        if rFonts is None:
            rFonts = OxmlElement('w:rFonts')
            rPr.insert(0, rFonts)
        rFonts.set(ns.qn('w:cs'), self.HEBREW_FONT)
        if rPr.find(ns.qn('w:rtl')) is None:
            rPr.append(OxmlElement('w:rtl'))
        if font_size is not None:
            szCs = rPr.find(ns.qn('w:szCs'))
            if szCs is None:
                szCs = OxmlElement('w:szCs')
                rPr.append(szCs)
            szCs.set(ns.qn('w:val'), str(int(font_size * 2)))

    def _add_inline_runs(self, paragraph, text: str, *, bold: bool = False, italic: bool = False,
                          set_font: bool = False, font_name: str = 'Aptos', font_size: int = 12,
                          hebrew_line: bool = False):
        """Add `text` to `paragraph`, emitting Hebrew as native RTL runs (logical order)
        and everything else as ordinary LTR runs.

        This is the single funnel that all prose/markdown code paths use for mixed
        Hebrew/English text. `text` must already have divine-name modification applied.
        `hebrew_line` is the caller's whole-line verdict — see `_segment_by_script`.
        """
        for seg_text, is_heb in self._segment_by_script(text, hebrew_line=hebrew_line):
            if not seg_text:
                continue
            run = paragraph.add_run(seg_text)
            run.bold = bold
            run.italic = italic
            if is_heb:
                # Hebrew sits 1pt OVER the Latin size everywhere in this document (13pt
                # against the 12pt body) because Times New Roman Hebrew reads visually
                # smaller than Aptos at the same point size — the same convention
                # _set_style_complex_size applies to the Normal / BodySans styles. Passing
                # the LATIN size straight through wrote szCs=24 on every Hebrew run in a
                # block quote or bullet (the two set_font=True callers), so a Hebrew or
                # Yiddish poem rendered a point smaller than the Hebrew in the prose
                # around it — Psalm 1's Manger quatrain was the reported case.
                self._mark_run_hebrew(run, font_size=(font_size + 1) if set_font else None)
            elif set_font:
                run.font.name = font_name
                run.font.size = Pt(font_size)

    @staticmethod
    def _set_style_complex_size(style, pt: int):
        """Set the complex-script size (w:szCs) on a paragraph style. python-docx's
        font.size only sets w:sz (Latin); without a matching szCs, Hebrew (a complex
        script) falls back to Word's default size and renders too small."""
        rPr = style.element.get_or_add_rPr()
        szCs = rPr.find(ns.qn('w:szCs'))
        if szCs is None:
            szCs = OxmlElement('w:szCs')
            rPr.append(szCs)
        szCs.set(ns.qn('w:val'), str(int(pt * 2)))

    def _add_primarily_hebrew_line(self, text: str, style: str = 'Normal', font_size: int = 13):
        """Render a standalone primarily-Hebrew line (e.g. a verse header) as native RTL
        run(s) — one per soft-break line — at `font_size`. The whole line is a single RTL
        run so internal punctuation (';', sof-pasuq) between cola keeps correct R->L order;
        segmenting it in an LTR paragraph would split the punctuation into its own LTR run
        and make Word reorder the cola as separate islands."""
        p = self.document.add_paragraph(style=style)
        self._set_paragraph_ltr(p)
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if line.strip():
                run = p.add_run(line)
                self._mark_run_hebrew(run, font_size=font_size)
                run.font.size = Pt(font_size)
            if i < len(lines) - 1:
                p.add_run().add_break()
        return p

    def _set_default_styles(self):
        """Set default font for the document."""
        # Set default font
        font = self.document.styles['Normal'].font
        font.name = 'Times New Roman'
        font.size = Pt(12)
        
        # Set complex-script fallback font on Normal style so Arabic/Persian text
        # renders correctly (Aptos and Times New Roman lack Arabic glyphs in some installs)
        normal_rPr = self.document.styles['Normal'].element.get_or_add_rPr()
        normal_rFonts = normal_rPr.find(ns.qn('w:rFonts'))
        if normal_rFonts is None:
            normal_rFonts = OxmlElement('w:rFonts')
            normal_rPr.append(normal_rFonts)
        normal_rFonts.set(ns.qn('w:cs'), 'Times New Roman')
        # Hebrew (Times New Roman) reads visually smaller than the Aptos body text at the
        # same point size, so set the complex-script size 1pt larger (13 vs 12pt body) to
        # match. python-docx's font.size sets w:sz (Latin) but not w:szCs (complex script).
        self._set_style_complex_size(self.document.styles['Normal'], 13)

        # Create a new style for the sans-serif body text (intro and commentary)
        style = self.document.styles.add_style('BodySans', 1) # 1 for paragraph style
        style.base_style = self.document.styles['Normal']
        style.font.name = 'Aptos'
        style.font.size = Pt(12) # Aptos 12pt for intro and commentary

        # Set complex-script fallback on BodySans too (Aptos is Latin-only)
        body_rPr = style.element.get_or_add_rPr()
        body_rFonts = body_rPr.find(ns.qn('w:rFonts'))
        if body_rFonts is None:
            body_rFonts = OxmlElement('w:rFonts')
            body_rPr.append(body_rFonts)
        body_rFonts.set(ns.qn('w:cs'), 'Times New Roman')
        self._set_style_complex_size(style, 13)  # Hebrew in BodySans (intro/commentary) = 13pt (1pt over 12pt Latin)

        # Create a new style for the methodological summary
        summary_style = self.document.styles.add_style('SummaryText', 1) # 1 for paragraph style
        summary_style.base_style = self.document.styles['Normal']
        summary_style.font.name = 'Times New Roman'
        summary_style.font.size = Pt(9) # Times New Roman 9pt for summary
        self._set_style_complex_size(summary_style, 10)  # Hebrew in summary = 10pt (1pt over 9pt Latin)
        summary_style.paragraph_format.line_spacing = 0.8 # 70% line spacing

        # Set spacing for all heading levels to be tighter
        for i in range(1, 5):
            style = self.document.styles[f'Heading {i}']
            style.paragraph_format.space_before = Pt(12)
            style.paragraph_format.space_after = Pt(4)

        # Set paragraph spacing to be tighter (soft breaks)
        style = self.document.styles['Normal']
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(8)
        
        # Set document margins to 1 inch on all sides
        for section in self.document.sections:
            section.top_margin = Pt(72)  # 1 inch = 72 points
            section.bottom_margin = Pt(72)
            section.left_margin = Pt(72)
            section.right_margin = Pt(72)

        if getattr(self, 'compact', False):
            self._apply_compact_styles()

    def _apply_compact_styles(self):
        """The compact print layout's styles (Session 387; first built for the S383 Ps 76 print copy,
        which it took from 25 pages to 15)."""
        st = self.document.styles
        body = self.COMPACT_BODY_PT
        for name in ('Normal', 'BodySans'):
            st[name].font.size = Pt(body)
            self._set_style_complex_size(st[name], body + 1)
            st[name].paragraph_format.space_after = Pt(4)
        st['SummaryText'].font.size = Pt(self.COMPACT_SMALL_PT)
        self._set_style_complex_size(st['SummaryText'], self.COMPACT_SMALL_PT + 1)
        st['SummaryText'].paragraph_format.space_after = Pt(1.5)
        for name, size, before, after in (('Heading 1', 16, 0, 4), ('Heading 2', 12.5, 10, 3),
                                          ('Heading 3', 11, 6, 1), ('Heading 4', body, 5, 1)):
            h = st[name]
            h.font.size = Pt(size)
            h.paragraph_format.space_before = Pt(before)
            h.paragraph_format.space_after = Pt(after)
            h.paragraph_format.keep_with_next = True
        # A hairline under the section heads carries the structure the page breaks used to.
        ppr = st['Heading 2'].element.get_or_add_pPr()
        bdr = OxmlElement('w:pBdr')
        bottom = OxmlElement('w:bottom')
        for k, v in (('w:val', 'single'), ('w:sz', '4'), ('w:space', '1'), ('w:color', 'A6A6A6')):
            bottom.set(ns.qn(k), v)
        bdr.append(bottom)
        ppr.append(bdr)
        for s in self.document.sections:
            s.left_margin = s.right_margin = Pt(0.75 * 72)
            s.top_margin = Pt(0.7 * 72)
            s.bottom_margin = Pt(0.65 * 72)
            s.footer_distance = Pt(0.35 * 72)

    def _compact_body(self, start: int = 0):
        """Scale the explicit run sizes the renderers wrote (they assume a 12pt body), halve explicit
        paragraph spacing, narrow block-quote indents, and fit tables to the narrower text block."""
        body = self.document.element.body
        scale = self.COMPACT_BODY_PT / 12
        for el in list(body)[start:]:
            for tag in ('w:sz', 'w:szCs'):
                for sz in el.iter(ns.qn(tag)):
                    sz.set(ns.qn('w:val'), str(max(15, int(round(int(sz.get(ns.qn('w:val'))) * scale)))))
            for sp in el.iter(ns.qn('w:spacing')):
                for k in ('w:before', 'w:after'):
                    if sp.get(ns.qn(k)) is not None:
                        sp.set(ns.qn(k), str(int(sp.get(ns.qn(k))) // 2))
            for ind in el.iter(ns.qn('w:ind')):
                for k in ('w:left', 'w:start', 'w:right', 'w:end'):
                    if ind.get(ns.qn(k)) == '720':
                        ind.set(ns.qn(k), '504')
            for tbl in el.iter(ns.qn('w:tbl')):
                cols = list(tbl.iter(ns.qn('w:gridCol')))
                width = 10080 // max(1, len(cols))   # a 7-inch text block
                for gc in cols:
                    gc.set(ns.qn('w:w'), str(width))
                for tcw in tbl.iter(ns.qn('w:tcW')):
                    tcw.set(ns.qn('w:type'), 'dxa')
                    tcw.set(ns.qn('w:w'), str(width))

    def _columns(self, n: int, gap_twips: int = 288):
        """Start a continuous section with `n` columns; returns the body index where it starts."""
        from docx.enum.section import WD_SECTION
        sec = self.document.add_section(WD_SECTION.CONTINUOUS)
        cols = sec._sectPr.find(ns.qn('w:cols'))
        if cols is None:
            cols = OxmlElement('w:cols')
            sec._sectPr.append(cols)
        cols.set(ns.qn('w:num'), str(n))
        cols.set(ns.qn('w:space'), str(gap_twips))
        return len(self.document.element.body)

    def _set_sizes(self, start: int, pt: float):
        for el in list(self.document.element.body)[start:]:
            for sz in el.iter(ns.qn('w:sz')):
                sz.set(ns.qn('w:val'), str(int(round(pt * 2))))
            for sz in el.iter(ns.qn('w:szCs')):
                sz.set(ns.qn('w:val'), str(int(round((pt + 1) * 2))))

    @staticmethod
    def _split_text_by_script(text: str, arabic_pattern) -> List[dict]:
        """Split text into segments of Arabic vs non-Arabic content.

        Returns a list of dicts: [{"text": "...", "is_arabic": bool}, ...]
        Adjacent characters of the same type are grouped together.
        """
        segments = []
        current_text = []
        current_is_arabic = None

        for char in text:
            is_arabic = bool(arabic_pattern.search(char))
            if current_is_arabic is None:
                current_is_arabic = is_arabic

            if is_arabic == current_is_arabic:
                current_text.append(char)
            else:
                segments.append({"text": ''.join(current_text), "is_arabic": current_is_arabic})
                current_text = [char]
                current_is_arabic = is_arabic

        if current_text:
            segments.append({"text": ''.join(current_text), "is_arabic": current_is_arabic})

        return segments

    def _join_rtl_runs_across_whitespace(self):
        """Post-pass: a *neutral-only* run (whitespace + punctuation such as the ';' or
        ':' between two Hebrew cola, with no Latin letters or digits) sitting between two
        RTL (Hebrew) runs must itself be RTL. Otherwise Word treats the two Hebrew runs as
        separate bidi islands and reorders them, garbling word order — e.g. when a
        bold/italic marker splits a Hebrew phrase, or a semicolon separates two cola.
        Runs containing Latin letters/digits, and Hebrew<->English boundary punctuation
        (only one neighbour is RTL), are left LTR (correct)."""
        def is_rtl(run):
            rPr = run._element.find(ns.qn('w:rPr'))
            return rPr is not None and rPr.find(ns.qn('w:rtl')) is not None

        def process(paragraph):
            runs = [r for r in paragraph.runs if r.text]
            for i, run in enumerate(runs):
                if re.search(r'[A-Za-z0-9]', run.text):
                    continue  # skip runs with strong-LTR content; only neutral runs qualify
                prev_rtl = i > 0 and is_rtl(runs[i - 1])
                next_rtl = i < len(runs) - 1 and is_rtl(runs[i + 1])
                if prev_rtl and next_rtl:
                    rPr = run._element.get_or_add_rPr()
                    if rPr.find(ns.qn('w:rtl')) is None:
                        rPr.append(OxmlElement('w:rtl'))

        for paragraph in self.document.paragraphs:
            process(paragraph)
        for table in self.document.tables:
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        process(paragraph)

    HEBREW_END_MARK_MIN_WORDS = 3

    def _attach_hebrew_end_marks(self):
        """Post-pass (Session 405): the `.` `?` `!` that closes a Hebrew QUOTATION joins the Hebrew,
        so Word draws it at the Hebrew's end (its left edge) instead of its start.

        In mixed prose `_segment_by_script` leaves a mark after Hebrew in the English run, which
        is right for a term (`אֱלֹקִים, "God"`: the English sentence's comma) and wrong for a
        quotation that ends its own sentence. The author, reading Ps 81 arm D: the lines
        `שְׁמַע עַמִּי … תִּשְׁמַע־**לִי**. (v. 9)` "all show periods at the RIGHT side of the hebrew"
        (Word's PDF: the period at x=244, right of שְׁמַע at 237; לִי at 79). The line-level
        verdict cannot catch these: `(v. 9)` has Latin letters, and the bold לִי puts the period
        in a different markdown fragment. So this works on the finished runs: a mark that
        follows HEBREW_END_MARK_MIN_WORDS+ Hebrew words in consecutive RTL runs, and is followed
        by a citation `(`, a quotation mark, or the end of the paragraph, moves into its own RTL
        run. A mark followed by more English is the English sentence's and stays.
        Runs after `_join_rtl_runs_across_whitespace`, so a stretch is a row of RTL runs."""
        import copy

        from docx.text.run import Run

        def is_rtl(run):
            rPr = run._element.find(ns.qn('w:rPr'))
            return rPr is not None and rPr.find(ns.qn('w:rtl')) is not None

        def hebrew_words(s: str) -> int:
            return len([w for w in re.split(r'[\s־]+', s) if re.search(r'[א-ת]', w)])

        def process(paragraph):
            runs = [r for r in paragraph.runs if r.text]
            stretch = ""
            for i, run in enumerate(runs):
                if is_rtl(run):
                    stretch += run.text
                    continue
                m = re.match(r'([.?!])(.*)$', run.text, re.S)
                if m and hebrew_words(stretch) >= self.HEBREW_END_MARK_MIN_WORDS:
                    follow = (m.group(2) + "".join(r.text for r in runs[i + 1:])).lstrip()
                    if not follow or follow[0] in '("“\'‘':
                        new_r = copy.deepcopy(run._r)
                        run._r.addprevious(new_r)
                        mark = Run(new_r, run._parent)
                        mark.text = m.group(1)
                        self._mark_run_hebrew(mark)
                        run.text = m.group(2)
                stretch = ""

        for paragraph in self.document.paragraphs:
            process(paragraph)

    def _mirror_bold_to_complex_script(self):
        """Post-pass: mirror w:b onto w:bCs for every complex-script (Hebrew) run.

        Word applies w:b to LATIN text only. For a run marked w:rtl — which is every
        Hebrew run this generator emits — bold comes from the *complex script* property
        w:bCs. python-docx's `run.bold = True` writes only w:b, so RULE 3b-2's whole
        technique 1 ("bold the exact letters inside the Hebrew") was invisible in Word:
        the DOCX carried the bold and Word ignored it. Psalm 71 arm E shipped with nine
        correctly-split, correctly-bolded letters (מִ | יַּ | ד) and not one of them
        rendered. Same failure mode as w:sz vs w:szCs, which _set_style_complex_size
        already handles.

        Done as a post-pass rather than inside _mark_run_hebrew because several code
        paths set run.bold AFTER marking the run Hebrew, and a post-pass cannot be
        defeated by ordering.

        BOLD ONLY — italic is deliberately NOT mirrored. Hebrew has no italic form, so
        w:iCs makes Word synthesise an oblique. Quote-block runs are set italic wholesale
        (_apply_quote_format), and mirroring would slant the Hebrew inside a quoted piyyut
        for the first time — a visual change nobody asked for. Leaving w:iCs unset keeps
        Hebrew upright, exactly as every guide to date has rendered it.

        w:val is copied too, so an explicit `<w:b w:val="0"/>` turns bold OFF for the
        complex script as well rather than leaving it inherited from the style.
        """
        # w:rtl covers the inline path; the character test covers _add_hebrew_block_paragraph,
        # whose runs get their direction from the paragraph's w:bidi and carry no w:rtl.
        complex_chars = re.compile(r'[֐-׿؀-ۿݐ-ݿיִ-﷿ﹰ-﻿]')

        def process(paragraph):
            for run in paragraph.runs:
                rPr = run._element.find(ns.qn('w:rPr'))
                if rPr is None:
                    continue
                if rPr.find(ns.qn('w:rtl')) is None and not complex_chars.search(run.text):
                    continue
                for latin, complex_script in (('w:b', 'w:bCs'),):
                    src = rPr.find(ns.qn(latin))
                    if src is None:
                        continue
                    dst = rPr.find(ns.qn(complex_script))
                    if dst is None:
                        dst = OxmlElement(complex_script)
                        rPr.append(dst)
                    val = src.get(ns.qn('w:val'))
                    if val is None:
                        dst.attrib.pop(ns.qn('w:val'), None)
                    else:
                        dst.set(ns.qn('w:val'), val)

        for paragraph in self.document.paragraphs:
            process(paragraph)
        for table in self.document.tables:
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        process(paragraph)

    def _fix_complex_script_fonts(self):
        """Post-processing pass: fix fonts for Arabic/Persian/Urdu text in all runs.

        python-docx's font.name setter overrides the CS (complex script) font attribute,
        causing Arabic text to render as boxes when the Latin font (e.g. Aptos) lacks
        Arabic glyphs. This method iterates all runs and explicitly sets the CS font
        to 'Times New Roman' on any run containing Arabic-range characters.

        For runs containing ONLY Arabic text, we also set w:rtl to trigger correct
        shaping. For MIXED runs (Arabic + Latin/Hebrew), we split the run into
        separate runs so that w:rtl applies only to the Arabic segments — preventing
        Word's bidi algorithm from jumbling the non-Arabic text.
        """
        import copy
        # Arabic/Persian/Urdu range
        arabic_pattern = re.compile(r'[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]')
        # CJK Unified Ideographs (4E00-9FFF), Hiragana (3040-309F), Katakana (30A0-30FF)
        cjk_pattern = re.compile(r'[\u4E00-\u9FFF\u3040-\u309F\u30A0-\u30FF]')

        fixed_count = 0
        split_count = 0

        def _has_non_arabic_letters(text, arabic_pat):
            """Check if text contains any non-Arabic letter characters."""
            for ch in text:
                if ch.isalpha() and not arabic_pat.search(ch):
                    return True
            return False

        def process_paragraph_runs(paragraph):
            """Process all runs in a paragraph, splitting mixed Arabic/non-Arabic runs."""
            nonlocal fixed_count, split_count

            # Collect runs to process (iterate over a snapshot since we may modify the XML)
            runs_to_process = list(paragraph.runs)

            for run in runs_to_process:
                if not run.text:
                    continue

                text = run.text
                has_arabic = bool(arabic_pattern.search(text))
                has_non_arabic = _has_non_arabic_letters(text, arabic_pattern)

                # CJK processing (independent of Arabic handling)
                if cjk_pattern.search(text):
                    rPr = run._element.get_or_add_rPr()
                    rFonts = rPr.find(ns.qn('w:rFonts'))
                    if rFonts is None:
                        rFonts = OxmlElement('w:rFonts')
                        rPr.insert(0, rFonts)
                    rFonts.set(ns.qn('w:eastAsia'), 'DengXian')
                    fixed_count += 1

                if not has_arabic:
                    continue

                if has_arabic and not has_non_arabic:
                    # Pure Arabic run — apply CS font + RTL directly
                    rPr = run._element.get_or_add_rPr()
                    rFonts = rPr.find(ns.qn('w:rFonts'))
                    if rFonts is None:
                        rFonts = OxmlElement('w:rFonts')
                        rPr.insert(0, rFonts)
                    rFonts.set(ns.qn('w:cs'), 'Times New Roman')
                    if rPr.find(ns.qn('w:rtl')) is None:
                        rtl_elem = OxmlElement('w:rtl')
                        rPr.append(rtl_elem)
                    fixed_count += 1
                else:
                    # MIXED run — split into Arabic vs non-Arabic segments
                    segments = self._split_text_by_script(text, arabic_pattern)
                    if len(segments) <= 1:
                        # Shouldn't happen given the checks above, but handle gracefully
                        rPr = run._element.get_or_add_rPr()
                        rFonts = rPr.find(ns.qn('w:rFonts'))
                        if rFonts is None:
                            rFonts = OxmlElement('w:rFonts')
                            rPr.insert(0, rFonts)
                        rFonts.set(ns.qn('w:cs'), 'Times New Roman')
                        fixed_count += 1
                        continue

                    # Get the original run's XML element and its parent
                    original_r = run._element
                    parent = original_r.getparent()

                    # Save the original run properties (deep copy)
                    original_rPr = original_r.find(ns.qn('w:rPr'))

                    # Insert new runs BEFORE the original, then remove the original
                    for seg in segments:
                        new_r = OxmlElement('w:r')

                        # Copy run properties from original
                        if original_rPr is not None:
                            new_rPr = copy.deepcopy(original_rPr)
                        else:
                            new_rPr = OxmlElement('w:rPr')

                        if seg["is_arabic"]:
                            # Set CS font on Arabic segment
                            rFonts = new_rPr.find(ns.qn('w:rFonts'))
                            if rFonts is None:
                                rFonts = OxmlElement('w:rFonts')
                                new_rPr.insert(0, rFonts)
                            rFonts.set(ns.qn('w:cs'), 'Times New Roman')
                            # Add w:rtl for Arabic segment
                            if new_rPr.find(ns.qn('w:rtl')) is None:
                                rtl_elem = OxmlElement('w:rtl')
                                new_rPr.append(rtl_elem)
                        else:
                            # Non-Arabic segment: ensure NO w:rtl
                            existing_rtl = new_rPr.find(ns.qn('w:rtl'))
                            if existing_rtl is not None:
                                new_rPr.remove(existing_rtl)

                        new_r.append(new_rPr)

                        # Add the text element
                        new_t = OxmlElement('w:t')
                        new_t.text = seg["text"]
                        # Preserve whitespace
                        new_t.set(ns.qn('xml:space'), 'preserve')
                        new_r.append(new_t)

                        parent.insert(list(parent).index(original_r), new_r)

                    # Remove the original run
                    parent.remove(original_r)
                    split_count += 1
                    fixed_count += 1

        for paragraph in self.document.paragraphs:
            process_paragraph_runs(paragraph)

        # Also check table cells
        for table in self.document.tables:
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        process_paragraph_runs(paragraph)

        if fixed_count > 0:
            print(f"  Fixed complex-script fonts on {fixed_count} run(s) containing Arabic/CJK text.")
        if split_count > 0:
            print(f"  Split {split_count} mixed-script run(s) into separate Arabic/non-Arabic segments.")

    def _set_paragraph_ltr(self, paragraph):
        """
        Explicitly set paragraph direction to LTR at the XML level.
        This prevents Word's bidi algorithm from reordering runs when there's mixed Hebrew/English.
        """
        pPr = paragraph._element.get_or_add_pPr()

        # Set bidi to 0 (LTR) - if the element exists and is 1, it means RTL
        bidi_elem = pPr.find(ns.qn('w:bidi'))
        if bidi_elem is not None:
            pPr.remove(bidi_elem)
        # Not setting w:bidi or setting it to 0 means LTR
        # We'll explicitly set it to 0 for clarity
        bidi_elem = OxmlElement('w:bidi')
        bidi_elem.set(ns.qn('w:val'), '0')
        pPr.append(bidi_elem)

    def _set_run_font_xml(self, run, font_name='Aptos', font_size=12):
        """
        Set font and size at the XML level for comprehensive coverage.
        This ensures the font applies to all character ranges (ASCII, complex script, etc.).
        This approach is more reliable than the high-level API for Hebrew text.
        """
        rPr = run._element.get_or_add_rPr()

        # Set rFonts element with all font attributes
        rFonts = rPr.find(ns.qn('w:rFonts'))
        if rFonts is None:
            rFonts = OxmlElement('w:rFonts')
            rPr.insert(0, rFonts)

        # Set font for all ranges: ascii, hAnsi (high ANSI), and cs (complex scripts)
        rFonts.set(ns.qn('w:ascii'), font_name)
        rFonts.set(ns.qn('w:hAnsi'), font_name)
        rFonts.set(ns.qn('w:cs'), font_name)

        # Set size at XML level
        sz = rPr.find(ns.qn('w:sz'))
        if sz is None:
            sz = OxmlElement('w:sz')
            rPr.append(sz)
        sz.set(ns.qn('w:val'), str(font_size * 2))  # Word uses half-points

        # Set complex script size
        szCs = rPr.find(ns.qn('w:szCs'))
        if szCs is None:
            szCs = OxmlElement('w:szCs')
            rPr.append(szCs)
        szCs.set(ns.qn('w:val'), str(font_size * 2))  # Word uses half-points

    def _split_long_hebrew_block(self, text: str):
        """
        Check if text contains a bare Hebrew segment of 6+ words.

        Long inline Hebrew segments wrap awkwardly in LTR paragraphs because
        the LRO-reversed text wraps top-to-bottom (English style), making the
        beginning of the Hebrew quote appear on the LOWER line. For these long
        segments, it's better to extract them into standalone RTL paragraphs
        where Word handles Hebrew line-wrapping natively.

        Returns (before, hebrew, after) tuple if found, or None.
        """
        # S413: emphasis glued INSIDE a word (an acrostic's bold first letters, `**X**YZ`) is part of
        # the word, and a bare `**` alone separates nothing: Ps 85's four-word acrostic line counted as
        # eight words, reached the 6-word threshold and was lifted, printing `X**YZ` for its last word.
        # S415: the non-breaking hyphen that splits a converted divine name (U+2011,
        # divine_names_modifier.SPLIT) is INSIDE the word too. It matched neither a letter nor a
        # separator, so Ps 86's quotations were lifted up to the first half of the name, and the
        # rest was lifted again as a second block, the hyphen thrown to its far end.
        heb_word = (r'[\u05D0-\u05EA\u05F3\u05F4](?:[\u0590-\u05FF]|\u2011(?=\*{0,2}[\u05D0-\u05EA])'
                    r'|\*{1,2}(?=[\u0590-\u05FF]))*')
        sep_char = r'[\s:;,./?!()\[\]"\'\-–—\u2026\u05BE\u05C0\u05C3]'
        separator = rf'\*{{0,2}}(?:{sep_char}+\*{{0,2}})+'
        # Match 6+ consecutive Hebrew words
        bare_hebrew = (rf'(?<![\u05D0-\u05EA\u0590-\u05FF\u2011])({heb_word}(?:{separator}{heb_word}){{5,}})'
                       rf'(?![\u05D0-\u05EA\u2011])')

        match = re.search(bare_hebrew, text)
        if not match:
            return None

        hebrew = match.group(1).strip()

        # Skip verse quotations — a sof-pasuq (׃) marks a complete verse, which is rendered
        # inline as native RTL runs (matching every other verse header), not as a standalone
        # block. The ׃ can sit just past the matched Hebrew when a ketiv/qere closes the verse
        # (e.g. "…[וַעֲנֵנִי]׃"): the closing bracket ends the Hebrew run before the sof-pasuq,
        # so it falls outside group(1). Check a short trailing window too, not just the match.
        trailing = text[match.end():match.end() + 5]
        if '׃' in hebrew or '׃' in trailing:
            return None

        before = text[:match.start()].rstrip()
        end = match.end()

        # A geresh/gershayim written as a bare ASCII ' or " belongs to the Hebrew word it
        # is glued to — מה' (= "from God"), ג"כ — but heb_word only spans U+0590-U+05FF,
        # so a TRAILING one falls outside the match and gets pushed into the English
        # continuation, which then opens with a stray mark: `', "so Your righteousness…`
        # (Psalm 71 v.19). Pull it back into the Hebrew block where it belongs.
        #
        # Guard: if the span is WRAPPED in quotes, that trailing mark is the closing
        # half, and absorbing it would leave the block ending in an unmatched quote.
        # Only an unwrapped span can have an abbreviation mark on its tail.
        QUOTES = '\'"‘’“”׳״'
        wrapped = match.start() > 0 and text[match.start() - 1] in QUOTES
        if not wrapped:
            while end < len(text) and text[end] in QUOTES:
                end += 1
        # Session 405: a quotation's own end mark (`X. "Translation."`, from
        # hebrew_punctuation.end_hebrew_quotations) belongs to the Hebrew block; left in
        # `after`, it opened the next line (Ps 81 arm D, the author: "it would be better if the
        # periods came inline with the hebrew rather than on the NEXT line").
        # A bold ending (`בְּמוֹעֲצוֹתֵי**הֶם**.`) leaves its closing `**` past the match: take it
        # first, when the span opened one, so the mark is reached.
        start = match.start()
        if text[end:end + 2] == '**' and text[start:end].count('**') % 2 == 1:
            end += 2
        # S413: and a bold that opens just BEFORE the match (`—**י**וֹמָם…`) is taken too, or
        # the block holds an odd number of markers and one prints literally.
        if text[start - 2:start] == '**' and text[start:end].count('**') % 2 == 1:
            start -= 2
            before = text[:start].rstrip()
        if end < len(text) and text[end] in '.?!':
            end += 1
        hebrew = text[start:end].strip()

        after = text[end:].lstrip()
        # Session 405: a quotation wrapped in emphasis and/or parentheses — `(*X…Y*), celebrating`
        # in the Ps 81 writer's reasoning — left `(*` closing the line before the block and `*)`
        # opening the line after it, printed literally. A quotation set on its own line needs
        # no italics: drop a matching emphasis pair; keep a matching pair of parentheses with
        # the Hebrew.
        for mk in ('**', '*'):
            if before.endswith(mk) and after.startswith(mk):
                before, after = before[:-len(mk)].rstrip(), after[len(mk):].lstrip()
                break
        if before.endswith('(') and after.startswith(')'):
            before, after = before[:-1].rstrip(), after[1:].lstrip()
            hebrew = '(' + hebrew + ')'
        # Strip orphaned leading comma/punctuation from the continuation text
        # (the Hebrew was inline, so the original often had ", translation...")
        after = re.sub(r'^[,;:]\s*', '', after)
        # A parenthesis that opens before the Hebrew and closes after its translation —
        # `Tishri (אֵיזֶהוּ חַג…, "On which festival…?"), the poem` — would dangle at the end of
        # the line before the block; it opens the translation instead.
        if before.endswith('(') and after:
            before, after = before[:-1].rstrip(), '(' + after
        return (before, hebrew, after)

    def _add_hebrew_block_paragraph(self, hebrew_text: str, style: str = 'Normal', font_name: str = 'Times New Roman'):
        """
        Add a standalone RTL paragraph for long Hebrew text.

        Uses native RTL paragraph direction (w:bidi=1) so Word handles
        line-wrapping correctly — first line on the right, continuation
        wrapping to the next line from the right, matching natural Hebrew
        reading direction.
        """
        from docx.shared import Inches

        p = self.document.add_paragraph(style=style)

        # Set paragraph to RTL for native Hebrew rendering
        pPr = p._element.get_or_add_pPr()
        bidi_elem = pPr.find(ns.qn('w:bidi'))
        if bidi_elem is not None:
            pPr.remove(bidi_elem)
        bidi_elem = OxmlElement('w:bidi')
        bidi_elem.set(ns.qn('w:val'), '1')  # RTL
        pPr.append(bidi_elem)

        # Right-align for RTL block
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT

        # Indent slightly to distinguish as a quotation
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.right_indent = Inches(0.3)

        # Add RLM if the block ends in a period, colon, or semicolon 
        # so Word's native bidi engine doesn't incorrectly send it to the right side
        hebrew_count = len(re.findall(r'[\u05D0-\u05EA]', hebrew_text))
        if hebrew_count >= 3 and re.search(r'[.;:,!?]\s*$', hebrew_text):
            hebrew_text = hebrew_text.rstrip() + '\u200F'

        # Parse **bold** markers and create separate runs
        parts = re.split(r'\*\*(.+?)\*\*', hebrew_text)
        for i, part in enumerate(parts):
            if not part:
                continue
            run = p.add_run(part)
            self._set_run_font_xml(run, font_name=font_name, font_size=13)
            if i % 2 == 1:  # Odd indices are the bold-captured groups
                run.bold = True

    @staticmethod
    def _collect_quote_block(lines, i):
        """
        Collect one block quote starting at lines[i], returning (quote_lines, next_i).

        Markdown here usually separates the lines of a quoted poem with BLANK lines
        ("> line\\n\\n> line"). Treating each as its own block would give every line
        a trailing space_after and reintroduce the double-spaced look, so a blank
        line is absorbed when the next non-blank line is still part of the quote.

        A BARE `>` line is different from a blank markdown line: the writer uses it to
        separate the original-language stanza from its English translation (see the
        literary-echoes quotation format). It is kept as an empty string so
        _render_quote_block can turn it into a stanza gap; dropping it — as this used
        to — ran the original and the translation together as one undifferentiated
        slab of italics.
        """
        quote_lines = []
        while i < len(lines):
            stripped = lines[i].strip()
            if stripped.startswith('>'):
                quote_lines.append(stripped[1:].lstrip())
                i += 1
            elif not stripped and i + 1 < len(lines) and lines[i + 1].strip().startswith('>'):
                i += 1  # blank line *inside* the quote block
            else:
                break
        # Leading/trailing separators carry no meaning — only interior ones do.
        while quote_lines and not quote_lines[0]:
            quote_lines.pop(0)
        while quote_lines and not quote_lines[-1]:
            quote_lines.pop()
        return quote_lines, i

    def _apply_quote_format(self, paragraph, last_in_block: bool = False):
        """
        Format a block-quote paragraph: keep the indent and offset, tighten the leading.

        Each line of a quoted poem is its own paragraph, so the Normal style's
        8pt space_after opens a gap between EVERY line of the poem — verse ends up
        looking double-spaced. Quoted lines get single line spacing and no inter-line
        space; only the final line of a block keeps space_after so the quote still
        separates from the prose that follows.
        """
        from docx.shared import Inches, Pt

        pf = paragraph.paragraph_format
        pf.left_indent = Inches(0.5)
        pf.line_spacing = 1.0
        pf.space_before = Pt(0)
        pf.space_after = Pt(8) if last_in_block else Pt(0)

    # ------------------------------------------------------------------
    # Quoted poems: original, translation, attribution
    #
    # A quoted poem in these guides has up to four parts, in this order:
    #   the original-language lines, a bare `>` separator, the English
    #   translation, and sometimes an attribution opening with an em dash.
    # They are one visual unit — shared 0.5" indent, single leading — but the
    # TRANSLATION IS SET UPRIGHT against the italic original, so the reader can
    # see at a glance which is which instead of meeting eighteen identical lines
    # of italics. Rendering them all the same way was the reported problem.
    # ------------------------------------------------------------------
    _QUOTE_OPENERS = ('"', '“', '«')
    _ATTRIB_OPENERS = ('—', '–', '--')

    @classmethod
    def _classify_quote_lines(cls, quote_lines: List[str]) -> List[str]:
        """Tag each collected quote line 'original' | 'translation' | 'attribution' | 'break'.

        The translation begins at the first line that OPENS with a double quote and
        has at least one original line before it, and runs to the end of the block or
        to an attribution line. A block whose very first line is quoted is an ordinary
        English quotation, not an original-plus-translation pair, and stays italic.
        """
        tags: List[str] = []
        seen_original = False
        in_translation = False
        for line in quote_lines:
            s = line.strip()
            if not s:
                tags.append('break')
                continue
            if s.startswith(cls._ATTRIB_OPENERS):
                in_translation = False
                tags.append('attribution')
                continue
            if not in_translation and seen_original and s.startswith(cls._QUOTE_OPENERS):
                in_translation = True
            if in_translation:
                tags.append('translation')
            else:
                seen_original = True
                tags.append('original')
        return tags

    def _lift_following_translation(self, lines: List[str], i: int, quote_block: List[str]) -> List[str]:
        """Pull a translation that the writer left in the prose INTO the quote block.

        The literary-echoes format asks for the translation inside the block quote, and
        about two thirds of the guides do that. The rest print the poem and then open the
        next paragraph with the whole translation in quotation marks — which renders as
        body prose glued to the commentary, so the reader never sees it as the poem's
        other half. Those get lifted here: the quoted span becomes the block's final,
        upright lines and the commentary after it starts a fresh paragraph.

        Deliberately narrow (a multi-line block, no translation already present, a quoted
        span of 40+ characters immediately after): over the 26 finished guides this fires
        on 12 spans, all of them genuine translations, and never on the short quoted
        phrases that ordinary commentary opens with.

        `lines` is mutated in place — the caller re-reads it for the remaining prose.
        """
        if len([q for q in quote_block if q.strip()]) < 2:
            return quote_block
        if 'translation' in self._classify_quote_lines(quote_block):
            return quote_block

        k = i
        while k < len(lines) and not lines[k].strip():
            k += 1
        if k >= len(lines):
            return quote_block

        candidate = lines[k].strip()
        match = re.match(r'^["“]([^"“”]{40,})["”]', candidate)
        if not match:
            return quote_block

        translation = match.group(1).strip()
        lines[k] = candidate[match.end():].lstrip()
        return quote_block + ['', f'"{translation}"']

    def _add_quote_text(self, paragraph, text: str, lineate: bool):
        """Add one quote line's text, honouring the writer's own line-break marks.

        Inside a quoted poem, ' / ' is a line break, not a slash: it is how the literary
        echoes dossier lineates verse that has been written onto a single line, and the
        writer carries the convention through to both the original and the translation.
        Rendered literally it drops a stray slash into the middle of a line of verse.

        Over the finished guides 24 quote lines carry the mark and 23 are verse. The
        exception is a chiasm DIAGRAM whose pairing is the point (`**A** — deceit /
        **B** — darkness`), which the bold markers identify: a line of verse does not
        carry them, so `lineate` is withheld from any line containing `**`.
        """
        parts = re.split(r'\s+/\s+', text) if lineate else [text]
        for idx, part in enumerate(parts):
            if part:
                self._process_markdown_formatting(paragraph, part, set_font=True)
            if idx < len(parts) - 1:
                paragraph.add_run().add_break()

    def _render_quote_block(self, quote_lines: List[str], style: str = 'Normal'):
        """Render one collected block quote as a single visual unit."""
        from docx.shared import Pt as _Pt

        tags = self._classify_quote_lines(quote_lines)
        renderable = [k for k, t in enumerate(tags) if t != 'break']
        if not renderable:
            return
        last_k = renderable[-1]

        pending_gap = False
        prev_tag = None
        for k, (line, tag) in enumerate(zip(quote_lines, tags)):
            if tag == 'break':
                # A stanza separator is 6pt of air, NOT an empty paragraph — an empty
                # paragraph adds a full line height plus the style's 8pt space_after.
                pending_gap = True
                continue
            # The original -> translation seam always gets the gap, whether or not the
            # writer marked it: some guides separate the two with a bare `>`, some with
            # a blank markdown line (which is absorbed as invisible), some with nothing.
            if tag == 'translation' and prev_tag == 'original':
                pending_gap = True
            prev_tag = tag
            p = self.document.add_paragraph(style=style)
            self._apply_quote_format(p, last_in_block=(k == last_k))
            if pending_gap:
                p.paragraph_format.space_before = _Pt(6)
                pending_gap = False
            self._set_paragraph_ltr(p)
            self._add_quote_text(
                p, line,
                lineate=(tag in ('original', 'translation') and '**' not in line),
            )
            if tag != 'translation':
                for run in p.runs:
                    run.italic = True

    def _add_paragraph_with_markdown(self, text: str, style: str = 'Normal'):
        """Adds a paragraph, parsing basic markdown for bold/italics, including nested formatting."""
        # Apply divine name modification to the entire paragraph text first.
        modified_text = self.modifier.modify_text(text)

        # Handle markdown headers first (check from most specific to least specific)
        if modified_text.startswith('####'):
            self.document.add_heading(modified_text.replace('####', '').strip(), level=4)
            return
        elif modified_text.startswith('###'):
            self.document.add_heading(modified_text.replace('###', '').strip(), level=3)
            return
        elif modified_text.startswith('##'):
            self.document.add_heading(modified_text.replace('##', '').strip(), level=2)
            return

        # Check for long bare Hebrew segments — render as standalone RTL block
        split = self._split_long_hebrew_block(modified_text)
        if split:
            before, hebrew, after = split
            
            # If 'before' or 'after' are merely orphaned punctuation, whitespace, 
            # or verse references with no English words, merge them back into the Hebrew 
            # block to prevent empty vertical space and orphaned dots on their own lines.
            if before and not re.search(r'[a-zA-Z]', before):
                hebrew = before + hebrew
                before = ""
                
            if after and not re.search(r'[a-zA-Z]', after):
                hebrew = hebrew + after
                after = ""
                
            # Keep all standalone Hebrew blocks in the Times New Roman complex-script font for
            # visual consistency with the rest of the document's Hebrew.
            font_to_use = self.HEBREW_FONT
                
            if before:
                self._add_paragraph_with_markdown(before, style=style)
            self._add_hebrew_block_paragraph(hebrew, style=style, font_name=font_to_use)
            if after:
                self._add_paragraph_with_markdown(after, style=style)
            return

        # A standalone primarily-Hebrew line renders as native RTL run(s) at 13pt so its
        # cola stay ordered (internal ';'/punctuation would otherwise split the run and
        # make Word reorder the cola as separate islands).
        if self._is_primarily_hebrew(modified_text):
            self._add_primarily_hebrew_line(modified_text, style=style, font_size=13)
            return

        # Handle bullet lists (lines starting with "- ")
        is_bullet = False
        if modified_text.startswith('- '):
            modified_text = modified_text[2:]  # Remove "- " prefix
            is_bullet = True

        # Handle block quotes (lines starting with ">")
        is_quote = False
        if modified_text.startswith('>'):
            # Check if it's an empty quote line (just ">" with optional spaces)
            quote_text = modified_text[1:].lstrip()  # Remove ">" and any leading spaces
            if not quote_text:
                # Empty quote line - just add a blank paragraph and return
                self.document.add_paragraph()
                return
            modified_text = quote_text
            is_quote = True

        p = self.document.add_paragraph(style=style)

        # Apply bullet formatting if this is a list item
        if is_bullet:
            p.style = 'List Bullet'

        # Apply quote formatting if this is a block quote
        if is_quote:
            # Single-line path: no block context, so keep the trailing gap.
            self._apply_quote_format(p, last_in_block=True)

        # Explicitly set paragraph to LTR to prevent Word's bidi algorithm from reordering runs
        self._set_paragraph_ltr(p)

        # Use the centralized formatting method with font setting for bullets
        self._process_markdown_formatting(p, modified_text, set_font=is_bullet)

        # Make block quotes italic
        if is_quote:
            for run in p.runs:
                run.italic = True

    def _process_introduction_content(self, text: str, style: str = 'Normal'):
        """
        Process introduction content, preserving headers while properly handling blockquotes.
        This method processes line by line, treating headers specially but using
        _add_commentary_with_bullets logic for blockquotes.
        """
        lines = text.split('\n')
        i = 0

        while i < len(lines):
            line = lines[i].strip()

            # Skip empty lines
            if not line:
                i += 1
                continue

            if verse_diagrams.PLACEHOLDER.match(line):   # Session 424
                self._add_diagram_slot(line)
                i += 1
                continue

            # Handle liturgical section marker - convert to proper heading
            if line == '---LITURGICAL-SECTION-START---':
                self.document.add_heading('Modern Jewish Liturgical Use', level=2)
                i += 1
                continue

            # Handle headers
            if line.startswith('####'):
                self.document.add_heading(line.replace('####', '').strip(), level=4)
                i += 1
                continue
            elif line.startswith('###'):
                self.document.add_heading(line.replace('###', '').strip(), level=3)
                i += 1
                continue
            elif line.startswith('##'):
                self.document.add_heading(line.replace('##', '').strip(), level=2)
                i += 1
                continue

            # Handle blockquotes - collect consecutive blockquote lines
            if line.startswith('>'):
                quote_block, i = self._collect_quote_block(lines, i)
                quote_block = self._lift_following_translation(lines, i, quote_block)
                self._render_quote_block(quote_block, style=style)
                continue

            # Handle regular paragraphs
            # Only treat as bullet if it's a true markdown list item with clear list markers
            # and not regular text that happens to start with dash
            # True bullets typically are short, start with lowercase, or are part of a clear list pattern
            original_line = lines[i]  # Keep original line for indentation detection
            is_true_bullet = (
                original_line.lstrip().startswith('- ') and
                len(original_line.strip()) > 5 and
                # Don't treat as bullet if it starts with uppercase letter followed by common sentence patterns
                not (
                    original_line.lstrip()[2:3].isupper() and
                    (':' in original_line[:50] or 'In ' in original_line[:10] or 'As ' in original_line[:10] or 'For ' in original_line[:10])
                )
            )

            if is_true_bullet:
                # Bullet point - detect leading indentation
                leading_spaces = len(original_line) - len(original_line.lstrip())
                p = self.document.add_paragraph(style='List Bullet')
                self._set_paragraph_ltr(p)

                # Apply indentation if present (convert spaces to inches)
                if leading_spaces > 0:
                    from docx.shared import Inches
                    # Approximately 6 spaces = 0.25 inch, scale accordingly
                    indent_inches = leading_spaces * 0.04  # Rough conversion: 1 space ≈ 0.04 inches
                    p.paragraph_format.left_indent = Inches(indent_inches)

                bullet_text = original_line.lstrip()[2:]  # Remove leading spaces and "- " prefix
                self._process_markdown_formatting(p, bullet_text, set_font=True)
            else:
                # Regular paragraph - use _add_paragraph_with_markdown which handles dash characters properly
                self._add_paragraph_with_markdown(line, style=style)

            i += 1

    def _add_commentary_with_bullets(self, text: str, style: str = 'Normal', is_verse_commentary: bool = False):
        """
        Adds commentary text, intelligently handling bullet lists and regular text.
        Bullet list items (lines starting with "- ") are converted to proper Word bullets.
        Regular text blocks use soft breaks, with empty lines creating paragraph breaks.
        """
        lines = text.split('\n')
        i = 0

        while i < len(lines):
            line = lines[i]

            # Check if this is an empty line (paragraph break)
            if not line.strip():
                i += 1
                continue

            if verse_diagrams.PLACEHOLDER.match(line):   # Session 424
                self._add_diagram_slot(line)
                i += 1
                continue

            # Check if this is a true bullet item (not just regular text starting with dash)
            original_line = line  # Keep original line for indentation detection
            line_stripped = line.strip()
            is_true_bullet = (
                line_stripped.startswith('- ') and
                len(line_stripped) > 5 and
                # Don't treat as bullet if it starts with uppercase letter followed by common sentence patterns
                not (
                    line_stripped[2:3].isupper() and
                    (':' in line_stripped[:50] or 'In ' in line_stripped[:10] or 'As ' in line_stripped[:10] or 'For ' in line_stripped[:10])
                )
            )

            if is_true_bullet:
                # Collect consecutive bullet items with indentation info
                bullet_block = []
                while i < len(lines) and lines[i].strip() and lines[i].lstrip().startswith('- '):
                    # Apply same logic to consecutive lines
                    bullet_line = lines[i]
                    bullet_stripped = bullet_line.strip()
                    is_consecutive_bullet = (
                        len(bullet_stripped) > 5 and
                        not (
                            bullet_stripped[2:3].isupper() and
                            (':' in bullet_stripped[:50] or 'In ' in bullet_stripped[:10] or 'As ' in bullet_stripped[:10] or 'For ' in bullet_stripped[:10])
                        )
                    )
                    if is_consecutive_bullet:
                        # Store both the bullet text and indentation info
                        leading_spaces = len(bullet_line) - len(bullet_line.lstrip())
                        bullet_text = bullet_line.lstrip()[2:]  # Remove "- " prefix
                        bullet_block.append((bullet_text, leading_spaces))
                        i += 1
                    else:
                        break

                # Add each bullet as a separate paragraph with proper indentation
                for bullet_text, leading_spaces in bullet_block:
                    p = self.document.add_paragraph(style='List Bullet')
                    # Explicitly set paragraph to LTR to prevent Word's bidi algorithm from reordering runs
                    self._set_paragraph_ltr(p)

                    # Apply indentation if present (convert spaces to inches)
                    if leading_spaces > 0:
                        from docx.shared import Inches
                        # Approximately 6 spaces = 0.25 inch, scale accordingly
                        indent_inches = leading_spaces * 0.04  # Rough conversion: 1 space ≈ 0.04 inches
                        p.paragraph_format.left_indent = Inches(indent_inches)

                    # Process markdown formatting in bullet text with explicit font
                    self._process_markdown_formatting(p, bullet_text, set_font=True)
            # Check if this is a markdown heading (###, ##, ####)
            elif line_stripped.startswith('#'):
                # Parse heading level and text
                heading_match = re.match(r'^(#{1,6})\s+(.+)$', line_stripped)
                if heading_match:
                    hashes = heading_match.group(1)
                    heading_text = heading_match.group(2)
                    # Map markdown heading levels to Word heading levels
                    # ## = Heading 2, ### = Heading 3, #### = Heading 4
                    level = len(hashes)
                    word_heading_level = min(level, 4)  # Cap at Heading 4

                    # Add as a Word heading
                    p = self.document.add_heading(heading_text, level=word_heading_level)
                    self._set_paragraph_ltr(p)
                else:
                    # Malformed heading, treat as normal text
                    p = self.document.add_paragraph(style=style)
                    self._set_paragraph_ltr(p)
                    self._process_markdown_formatting(p, line_stripped, set_font=False)
                i += 1
            # Check if this is a block quote
            elif line_stripped.startswith('>'):
                # Collect consecutive block quote lines
                quote_block, i = self._collect_quote_block(lines, i)
                quote_block = self._lift_following_translation(lines, i, quote_block)
                self._render_quote_block(quote_block, style=style)
            else:
                # Collect consecutive non-bullet, non-quote, non-empty lines until we hit an empty line or special formatting
                text_block = []
                is_first_block = (i == 0)
                while i < len(lines):
                    if not lines[i].strip():
                        # We hit an empty line. Let's look ahead to see if both the current collected 
                        # block AND the next block are primarily Hebrew. If they are, we can bridge 
                        # the gap to keep them in the same paragraph with a soft break.
                        if text_block and all(self._is_primarily_hebrew(l) for l in text_block):
                            # Look ahead for next non-empty line
                            next_i = i + 1
                            while next_i < len(lines) and not lines[next_i].strip():
                                next_i += 1
                                
                            if next_i < len(lines):
                                next_line_stripped = lines[next_i].strip()
                                if self._is_primarily_hebrew(next_line_stripped) and not next_line_stripped.startswith('>') and not next_line_stripped.startswith('#') and not next_line_stripped.startswith('- '):
                                    # Bridge the gap! Add a newline to the block and skip the empty lines
                                    # No need to actually add the newline string, as join handles it later. 
                                    # But we do need to advance `i` past the empty lines.
                                    i = next_i
                                    continue
                        # If we didn't bridge the gap, break the block
                        break
                        
                    original_line = lines[i]
                    line_stripped = original_line.strip()
                    # Apply same bullet detection logic
                    is_bullet = (
                        line_stripped.startswith('- ') and
                        len(line_stripped) > 5 and
                        not (
                            line_stripped[2:3].isupper() and
                            (':' in line_stripped[:50] or 'In ' in line_stripped[:10] or 'As ' in line_stripped[:10] or 'For ' in line_stripped[:10])
                        )
                    )

                    # Stop if we hit a bullet, quote, or markdown heading
                    if not is_bullet and not line_stripped.startswith('>') and not line_stripped.startswith('#'):
                        text_block.append(original_line)
                        i += 1
                    else:
                        break

                # Add as a paragraph with soft breaks
                if text_block:
                    self._add_paragraph_with_soft_breaks(
                        '\n'.join(text_block), 
                        style=style, 
                        is_verse_header=(is_verse_commentary and is_first_block)
                    )

    def _process_markdown_formatting(self, paragraph, text, set_font=False):
        """
        Process markdown formatting (bold, italic, etc.) and add runs to the given paragraph.
        This is a helper for adding formatted text to an existing paragraph.

        Args:
            paragraph: The paragraph to add runs to
            text: The text to process
            set_font: If True, explicitly set Aptos 12pt font on all runs (for bullet lists)
        """
        modified_text = self.modifier.modify_text(text)
        # The whole-line verdict is taken HERE, before the emphasis split, and handed down.
        # Taking it per fragment instead would fire on the Latin-free `(גּוֹרָל), ` that
        # falls out of splitting a line of ordinary English prose.
        hebrew_line = self._is_hebrew_only_line(modified_text)
        # Match bold (**...**) and italic (*...*) patterns
        # Order matters: match ** before * to avoid incorrect splits
        parts = re.split(r'(\*\*.*?\*\*|__.*?__|\*.*?\*|_.*?_|`.*?`)', modified_text)

        for part in parts:
            if not part:
                continue
            if part.startswith('**') and part.endswith('**'):
                # Bold text - recursively process inner content for nested formatting
                inner_content = part[2:-2]
                self._add_formatted_content(paragraph, inner_content, bold=True, italic=False,
                                            set_font=set_font, hebrew_line=hebrew_line)
            elif part.startswith('__') and part.endswith('__'):
                # Bold text - recursively process inner content for nested formatting
                inner_content = part[2:-2]
                self._add_formatted_content(paragraph, inner_content, bold=True, italic=False,
                                            set_font=set_font, hebrew_line=hebrew_line)
            elif (part.startswith('*') and part.endswith('*')) or \
                 (part.startswith('_') and part.endswith('_')):
                self._add_inline_runs(paragraph, part[1:-1], italic=True, set_font=set_font,
                                      hebrew_line=hebrew_line)
            elif part.startswith('`') and part.endswith('`'):
                inner_content = part[1:-1]
                self._add_nested_formatting(paragraph, inner_content, base_italic=True)
                # Note: nested formatting handles its own font settings
            else:
                # Mixed Hebrew/English prose: native RTL runs (logical order, no reversal).
                self._add_inline_runs(paragraph, part, set_font=set_font, hebrew_line=hebrew_line)

    def _add_formatted_content(self, paragraph, text, bold=False, italic=False, set_font=False,
                               hebrew_line=False):
        """
        Add text content with specified formatting, recursively processing any nested markdown.
        This handles cases like **bold (*italic inside bold*)**.

        Args:
            paragraph: The paragraph to add runs to
            text: The text content to add
            bold: Whether the text should be bold
            italic: Whether the text should be italic
            set_font: If True, explicitly set Aptos 12pt font
            hebrew_line: The caller's whole-line verdict — see _segment_by_script
        """
        # Check if there's nested formatting to process
        if '*' in text or '_' in text or '`' in text:
            # Split on italic markers to handle nested formatting
            parts = re.split(r'(\*.*?\*|_.*?_|`.*?`)', text)
            for part in parts:
                if not part:
                    continue
                if part.startswith('*') and part.endswith('*') and not part.startswith('**'):
                    # Nested italic
                    self._add_inline_runs(paragraph, part[1:-1], bold=bold, italic=True, set_font=set_font,
                                          hebrew_line=hebrew_line)
                elif part.startswith('_') and part.endswith('_') and not part.startswith('__'):
                    # Nested italic
                    self._add_inline_runs(paragraph, part[1:-1], bold=bold, italic=True, set_font=set_font,
                                          hebrew_line=hebrew_line)
                elif part.startswith('`') and part.endswith('`'):
                    # Nested backtick - process with _add_nested_formatting but apply bold too
                    inner_content = part[1:-1]
                    # For backticks, we need to handle bold + italic
                    nested_parts = re.split(r'(\*\*.*?\*\*)', inner_content)
                    for nested_part in nested_parts:
                        if nested_part.startswith('**') and nested_part.endswith('**'):
                            run = paragraph.add_run(nested_part[2:-2])
                            run.bold = True
                            run.italic = True
                        else:
                            run = paragraph.add_run(nested_part)
                            run.bold = bold
                            run.italic = True
                        if set_font:
                            run.font.name = 'Aptos'
                            run.font.size = Pt(12)
                else:
                    # Regular text with base formatting (native RTL runs, logical order).
                    self._add_inline_runs(paragraph, part, bold=bold, italic=italic, set_font=set_font,
                                          hebrew_line=hebrew_line)
        else:
            # No nested formatting - native RTL runs (logical order).
            self._add_inline_runs(paragraph, text, bold=bold, italic=italic, set_font=set_font,
                                  hebrew_line=hebrew_line)

    def _add_paragraph_with_soft_breaks(self, text: str, style: str = 'Normal', is_verse_header: bool = False):
        """Adds a single paragraph, treating newlines as soft breaks, with nested formatting support."""
        modified_text = self.modifier.modify_text(text)
        # One verdict for the whole paragraph — see the call site far below for why it
        # cannot be taken per fragment here.
        hebrew_line = self._is_hebrew_only_line(modified_text)

        # Check for long bare Hebrew segments — render as standalone RTL block
        split = self._split_long_hebrew_block(modified_text)
        if split:
            before, hebrew, after = split
            
            # If 'before' or 'after' are merely orphaned punctuation, whitespace, 
            # or verse references with no English words, merge them back into the Hebrew 
            # block to prevent empty vertical space and orphaned dots on their own lines.
            if before and not re.search(r'[a-zA-Z]', before):
                hebrew = before + hebrew
                before = ""
                
            if after and not re.search(r'[a-zA-Z]', after):
                hebrew = hebrew + after
                after = ""
                
            # Render every standalone Hebrew block in the same Times New Roman complex-script
            # font as the rest of the document's Hebrew (verse headers, inline quotes, the
            # verse table). A long verse-header colon — 6+ words with no sof-pasuq inside the
            # matched span — used to land here and force Aptos, making that one header render
            # in a different typeface than every other verse header.
            font_to_use = self.HEBREW_FONT
                
            if before:
                self._add_paragraph_with_soft_breaks(before, style=style, is_verse_header=is_verse_header)
            self._add_hebrew_block_paragraph(hebrew, style=style, font_name=font_to_use)
            if after:
                self._add_paragraph_with_soft_breaks(after, style=style, is_verse_header=False)
            return

        # Verse-header verse lines, and any standalone primarily-Hebrew line, render as a
        # single native RTL run (one per soft-break line) at 13pt. Keeping the whole line
        # in one RTL run gives correct native placement to cola separators (';'), ketiv/qere
        # [brackets], and the final sof-pasuq; rendered inline in an LTR paragraph, that edge
        # punctuation is pushed to the wrong side and the cola can be reordered.
        heb = len(re.findall(r'[א-ת]', modified_text))
        asc = len(re.findall(r'[a-zA-Z]', modified_text))
        heb_dominant = heb >= 2 and (asc == 0 or heb / (heb + asc) > 0.8)
        if self._is_primarily_hebrew(modified_text) or (is_verse_header and heb_dominant):
            self._add_primarily_hebrew_line(modified_text, style=style, font_size=13)
            return

        p = self.document.add_paragraph(style=style)

        # Explicitly set paragraph to LTR to prevent Word's bidi algorithm from reordering runs
        self._set_paragraph_ltr(p)

        # Split the entire text by markdown markers first
        # The bold alternative must come FIRST and must be the full `**...**` span.
        # This slot previously held a literal `\$\$`, which appears in no output, so
        # `**bold**` fell through to the single-asterisk italic alternative: that matched
        # the bare `**` as an empty italic, split the text at the right places, and set no
        # bold anywhere. Bold was therefore silently dead in all verse-commentary prose
        # (English as well as Hebrew), while _process_markdown_formatting — which has the
        # correct pattern — kept working in the introduction.
        parts = re.split(r'(\*\*.*?\*\*|__.*?__|\*.*?\*|_.*?_|`.*?`)', modified_text)

        for part in parts:
            is_bold = (part.startswith('**') and part.endswith('**')) or \
                      (part.startswith('__') and part.endswith('__'))
            is_backtick = part.startswith('`') and part.endswith('`')
            # `**bold**` also starts and ends with a single '*', so the italic test must
            # exclude anything already recognised as bold — otherwise bold spans come out
            # bold AND italic. Latent until the split pattern above began capturing bold.
            is_italic = (not is_bold) and (
                (part.startswith('*') and part.endswith('*')) or
                (part.startswith('_') and part.endswith('_')) or
                is_backtick
            )

            content = part[2:-2] if is_bold else (part[1:-1] if is_italic else part)

            # Handle backticks with nested bold (for stressed syllables)
            if is_backtick:
                self._add_nested_formatting_with_breaks(p, content, base_italic=True)
            else:
                # Handle soft breaks within the content
                lines = content.split('\n')
                for i, line in enumerate(lines):
                    if line:
                        # `line` here is a MARKDOWN FRAGMENT of a soft-break line, not a
                        # line, because this method splits on emphasis before it splits on
                        # newlines — so the verdict is taken once on the whole paragraph
                        # above. Asking it of the fragment would answer True for the
                        # Latin-free ` (בְּרִנָּה)` in `- B': with *rinah* (בְּרִנָּה)`.
                        self._add_inline_runs(p, line, bold=is_bold, italic=is_italic,
                                              hebrew_line=hebrew_line)
                    if i < len(lines) - 1:
                        p.add_run().add_break()

    def _add_nested_formatting(self, paragraph, text: str, base_italic: bool = False):
        """
        Add text with nested formatting (e.g., **BOLD** inside italic context).
        Used for phonetic transcriptions where stressed syllables are in **BOLD CAPS**.

        Args:
            paragraph: The docx paragraph object to add runs to
            text: The text content (e.g., "tə-**HIL**-lāh")
            base_italic: Whether the base text should be italic (True for backtick context)
        """
        # Capture the WHOLE `**...**` span. Splitting on a bare `**` delimiter instead
        # made every captured part the two asterisks themselves — and `'**'` satisfies
        # startswith('**') and endswith('**'), so the bold landed on part[2:-2] == ''
        # while the stressed syllable fell through to the plain branch. Stressed
        # syllables therefore rendered unbolded (e.g. Psalm 41 shipped with 12 empty
        # bold runs and no bolded stress marks).
        parts = re.split(r'(\*\*.*?\*\*)', text)
        for part in parts:
            if len(part) > 4 and part.startswith('**') and part.endswith('**'):
                # Bold text (stressed syllable)
                run = paragraph.add_run(part[2:-2])
                run.bold = True
                run.italic = base_italic  # Maintain italic if in backtick context
            elif part:
                # Regular text
                run = paragraph.add_run(part)
                run.italic = base_italic

    def _add_nested_formatting_with_breaks(self, paragraph, text: str, base_italic: bool = False):
        """
        Add text with nested formatting AND support for soft breaks.
        Used for phonetic transcriptions in verse commentary.

        Args:
            paragraph: The docx paragraph object to add runs to
            text: The text content with possible newlines
            base_italic: Whether the base text should be italic
        """
        # First split by newlines
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if line:
                # Then handle bold within each line — full-span capture, see
                # _add_nested_formatting for why a bare `**` delimiter loses the bold.
                parts = re.split(r'(\*\*.*?\*\*)', line)
                for part in parts:
                    if len(part) > 4 and part.startswith('**') and part.endswith('**'):
                        run = paragraph.add_run(part[2:-2])
                        run.bold = True
                        run.italic = base_italic
                    elif part:
                        run = paragraph.add_run(part)
                        run.italic = base_italic
            if i < len(lines) - 1:
                paragraph.add_run().add_break()

    def _add_bilingual_verse(self, hebrew: str, english: str):
        """Adds a formatted bilingual verse line with Hebrew (RTL) and English (LTR)."""
        p = self.document.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT

        # Apply divine name modification to the Hebrew text
        modified_hebrew = self.modifier.modify_text(hebrew)

        # Add Hebrew text with RTL properties
        hebrew_run = p.add_run(modified_hebrew)
        hebrew_run.font.name = 'SBL Hebrew'
        hebrew_run.font.size = Pt(14)
        hebrew_run.font.rtl = True

        # Add separator (tabs work well in Word)
        p.add_run('\t\t')

        # Add English text
        english_run = p.add_run(english)
        english_run.font.name = 'Times New Roman'
        english_run.font.size = Pt(12)
        english_run.italic = True

    def _parse_verse_commentary(self, content: str, psalm_text_data: Dict[int, Dict[str, str]]) -> List[Dict[str, str]]:
        """Parses the verse-by-verse commentary file.

        Handles both single verses (Verse 1) and verse ranges (Verses 21-25).
        For ranges, returns a single entry with 'number' as the range string (e.g., '21-25')
        and 'verse_range' as a tuple (start, end).
        """
        verses = []
        # Try multiple formats: "**Verse(s) X(-Y)**" (main format), "### Verse(s) X(-Y)" (college format), "Verse(s) X(-Y)" (fallback)
        # First try the expected bold format - matches both single and range verses
        verse_blocks = re.split(r'(?=^\*\*Verses? [\d\-–]+.*?\*\*\s*\n)', content, flags=re.MULTILINE)

        # If no verses found with bold format, try heading format (college uses this)
        if len(verse_blocks) <= 1:
            verse_blocks = re.split(r'(?=^#{2,} Verses? [\d\-–]+)', content, flags=re.MULTILINE)

        # If still no verses found, try plain format without any markdown
        if len(verse_blocks) <= 1:
            verse_blocks = re.split(r'(?=^Verses? [\d\-–]+)', content, flags=re.MULTILINE)

        for block in verse_blocks:
            block = block.strip()
            if not block.strip():
                continue

            lines = block.strip().split('\n', 1)  # Split only on the first newline

            # Try all formats for verse number matching (single or range)
            # Matches: **Verse 1**, **Verses 21-25**, **Verses 21–25 (description)**, etc.
            verse_num_match = re.match(r'^\*\*Verses? ([\d]+)(?:[\-–]([\d]+))?\s*.*?\*\*', lines[0])  # Bold format
            if not verse_num_match:
                # Heading format: ### Verse 1, ### Verses 21-25 (description), etc.
                verse_num_match = re.match(r'^#{2,} Verses? ([\d]+)(?:[\-–]([\d]+))?\s*', lines[0])
            if not verse_num_match:
                # Plain format: Verse 1, Verses 21-25, etc.
                verse_num_match = re.match(r'^Verses? ([\d]+)(?:[\-–]([\d]+))?\s*', lines[0])

            if not verse_num_match:
                continue

            start_verse = verse_num_match.group(1)
            end_verse = verse_num_match.group(2)  # None if single verse

            if end_verse:
                # It's a range
                verse_num = f"{start_verse}-{end_verse}"
                verse_range = (int(start_verse), int(end_verse))
            else:
                # Single verse
                verse_num = start_verse
                verse_range = None

            commentary_text = '\n'.join(lines[1:]).strip()

            # Get Hebrew/English text from the database data
            # For ranges, we'll get the first verse's text as representative
            verse_info = psalm_text_data.get(int(start_verse), {})
            hebrew_text = verse_info.get('hebrew', '[Hebrew text not found]')
            english_text = verse_info.get('english', '[English text not found]')

            verse_entry = {
                "number": verse_num,
                "hebrew": hebrew_text,
                "english": english_text,
                "commentary": commentary_text
            }

            if verse_range:
                verse_entry["verse_range"] = verse_range

            verses.append(verse_entry)

        return verses

    def _format_psalm_text(self, psalm_num: int, psalm_text_data: Dict[int, Dict[str, str]]):
        """Formats the full psalm text with Hebrew and English side-by-side."""
        self.document.add_heading(f"Psalm {psalm_num}", level=2)
        
        # Create a table with 2 columns
        table = self.document.add_table(rows=0, cols=2)
        table.autofit = True
        
        for verse_num in sorted(psalm_text_data.keys()):
            hebrew = psalm_text_data[verse_num].get('hebrew', '')
            english = psalm_text_data[verse_num].get('english', '')
            # Strip any footnote markers from the English text
            english = strip_sefaria_footnotes(english)
            modified_hebrew = self.modifier.modify_text(hebrew)

            row_cells = table.add_row().cells

            # Hebrew cell (left, but text is RTL)
            p_heb = row_cells[0].paragraphs[0]
            num_run = p_heb.add_run(f"{verse_num}. ")
            num_run.bold = True
            num_run.font.size = Pt(12)
            
            # Explicitly set Complex Script font size (24 half-points = 12pt)
            rPr_num = num_run._element.get_or_add_rPr()
            szCs_num = OxmlElement('w:szCs')
            szCs_num.set(ns.qn('w:val'), '24')
            rPr_num.append(szCs_num)

            heb_run = p_heb.add_run(modified_hebrew)
            heb_run.font.rtl = True
            heb_run.font.size = Pt(13)

            # Explicitly set Complex Script font size (26 half-points = 13pt)
            rPr_heb = heb_run._element.get_or_add_rPr()
            szCs_heb = OxmlElement('w:szCs')
            szCs_heb.set(ns.qn('w:val'), '26')
            rPr_heb.append(szCs_heb)

            # English cell (right)
            p_eng = row_cells[1].paragraphs[0]
            run_eng = p_eng.add_run(english)
            run_eng.font.name = 'Cambria'

    def _format_bibliographical_summary(self, stats: Dict[str, Any]) -> str:
        """Formats the stats dictionary into a readable string for the document."""
        # --- Analysis & Research Inputs ---
        analysis_data = stats.get('analysis', {}) or {}
        verse_count = analysis_data.get('verse_count', 0)
        
        # Fallback: if verse_count is 0 or missing (e.g. from a resumed run that 
        # skipped macro analysis), count verses from the database
        if not verse_count:
            try:
                db = TanakhDatabase()
                psalm_data = db.get_psalm(self.psalm_num)
                if psalm_data:
                    verse_count = len(psalm_data.verses)
            except Exception:
                verse_count = 'N/A'
        
        research_data = stats.get('research', {})
        lexicon_count = research_data.get('lexicon_entries_count', 'N/A')
        
        commentaries = research_data.get('commentary_counts', {})
        total_commentaries = sum(commentaries.values()) if commentaries else 'N/A'
        commentary_details = ""
        if commentaries:
            # display_name() so the bibliography names the AUTHOR where the work's title
            # is not his name — "Chomat Anakh (Chida)", not a bare "Chomat Anakh".
            commentary_lines = [f"{_commentator_label(c)} ({n})" for c, n in sorted(commentaries.items())]
            commentary_details = f" ({'; '.join(commentary_lines)})"

        # Session 384: one shared description (pipeline_summary.concordance_methods_summary)
        concordance_summary = concordance_methods_summary(research_data, self.modifier.modify_text)

        figurative_results = research_data.get('figurative_results', {}) or {}
        figurative_total = figurative_results.get('total_instances_used', 0) if isinstance(figurative_results, dict) else 0

        # Figurative parallels breakdown
        figurative_parallels = research_data.get('figurative_parallels_reviewed', {})
        figurative_breakdown_str = ""
        if figurative_parallels:
            items = [f"{v} ({c})" for v, c in sorted(figurative_parallels.items())]
            figurative_breakdown_str = f" ({'; '.join(items)})"

        sacks_count = research_data.get('sacks_references_count', 0)
        # Session 409: one shared implementation (pipeline_summary.intertext_methods_line)
        intertext_label, intertext_value = intertext_methods_line(research_data)

        master_editor_stats = stats.get('steps', {}).get('master_editor', {})
        prompt_chars = master_editor_stats.get('input_char_count', 'N/A')
        if isinstance(prompt_chars, int):
            prompt_chars_str = f"{prompt_chars:,} characters"
        else:
            prompt_chars_str = f"{prompt_chars} characters"

        # Deep Web Research status
        deep_research_str = deep_research_methods_value(research_data)

        # Literary Echoes Research status
        literary_echoes_included = research_data.get('literary_echoes_included', False)
        literary_echoes_available = research_data.get('literary_echoes_available', False)

        if literary_echoes_included:
            literary_echoes_str = "Yes"
        elif literary_echoes_available:
            literary_echoes_str = "No (available but not included)"
        else:
            literary_echoes_str = "No"

        # Sections trimmed for context length
        sections_trimmed = research_data.get('sections_trimmed', [])
        if sections_trimmed:
            sections_trimmed_str = ", ".join(sections_trimmed)
        else:
            sections_trimmed_str = "None"

        # --- Models Used --- (This section will be built from the markdown in the generate() method)
        models_used_str = "### Models Used"

        # Session 394: reception + Targum lines, shared with the other two renderers
        reception_block = "".join(f"**{label}**: {value}\n"
                                  for label, value in reception_methods_lines(research_data))

        summary = f"""
Methodological & Bibliographical Summary

### Research & Data Inputs
**Psalm Verses Analyzed**: {verse_count}
**LXX (Septuagint) Verses Reviewed**: {verse_count}
**Phonetic Transcriptions Generated**: {verse_count}
**Lexicon Entries (BDB/Klein) Reviewed**: {lexicon_count}
**Traditional Commentaries Reviewed**: {total_commentaries}{commentary_details}
**Concordance Searches**: {concordance_summary}
**Figurative Concordance Matches Reviewed**: {figurative_total if figurative_total > 0 else 'N/A'}{figurative_breakdown_str}
**Rabbi Jonathan Sacks References Reviewed**: {sacks_count if sacks_count > 0 else 'N/A'}
{reception_block}**{intertext_label}**: {intertext_value}
**Deep Web Research**: {deep_research_str}
**Literary Echoes Research**: {literary_echoes_str}
**Sections Trimmed for Context**: {sections_trimmed_str}
**Master Editor Prompt Size**: {prompt_chars_str}

{models_used_str}
        """.strip()
        return summary

    def _add_summary_paragraph(self, line: str):
        """Adds a paragraph to the summary, bolding the label.

        When the value contains Hebrew (e.g. the concordance root breakdown), the
        Hebrew list is rendered in a separate native-RTL paragraph so Word pairs each
        root with its count correctly. An LTR paragraph scrambles a long mixed
        Hebrew/number list, which is the source of the unreadable summary line.
        """
        if ':' in line:
            label, value = line.split(':', 1)
            label = label.strip().strip('**')
            m = re.search(r'[֐-׿]', value)
            if m:
                # Hebrew-containing value = the concordance root breakdown. Render it as a
                # native RTL paragraph of "root — count; ..." entries: an em-dash binds each
                # count to its own root (NBSP so an entry never splits across a line break),
                # and "; " separates entries. The parenthesized inline form is unreadable —
                # the count floats ambiguously between two roots and wraps mid-entry.
                pairs = re.findall(r'([א-ת][֐-׿  ־׳״\-]*?)\s*\((\d+)\)', value)
                # Session 390: the label line keeps the English description before the Hebrew
                # breakdown ("22 word searches finding 514 matching verses, …" since S384); taking
                # only the leading number printed a bare "22".
                mbrk = re.search(r'\s*\((?=\s*[֐-׿])', value)
                total = value[:mbrk.start()].strip() if mbrk else ''
                if not total:
                    mnum = re.match(r'\s*\(*\s*([\d,]+)', value)
                    total = mnum.group(1) if mnum else ''

                # Label line (LTR): "Label: total"
                p = self.document.add_paragraph(style='SummaryText')
                self._set_paragraph_ltr(p)
                p.add_run(label).bold = True
                p.add_run(f": {total}" if total else ":")
                for run in p.runs:
                    run.font.name = 'Aptos'
                p.paragraph_format.space_after = Pt(0)  # hug the breakdown line below

                # Breakdown line: native RTL paragraph.
                p2 = self.document.add_paragraph(style='SummaryText')
                pPr = p2._element.get_or_add_pPr()
                bidi = OxmlElement('w:bidi')
                bidi.set(ns.qn('w:val'), '1')
                pPr.append(bidi)
                p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                if pairs:
                    NBSP = ' '
                    for i, (root, count) in enumerate(pairs):
                        last = (i == len(pairs) - 1)
                        # The whole entry "root — count;" is ONE RTL run with only
                        # non-breaking spaces inside, so it can never split across a line
                        # (a root run + a separate LTR "— count" run breaks at that
                        # directional boundary even with an NBSP between them). The single
                        # breakable point is the plain space between entries.
                        entry = (root.strip().replace(' ', NBSP) + NBSP + '—' + NBSP
                                 + count + ('' if last else ';'))
                        run = p2.add_run(entry)
                        self._mark_run_hebrew(run)
                        if not last:
                            sep = p2.add_run(' ')  # breakable: wraps happen only between entries
                            sep.font.name = 'Aptos'
                else:
                    # Fallback: couldn't parse pairs — render the raw Hebrew value as-is.
                    self._add_inline_runs(p2, value.strip(),
                                          hebrew_line=self._is_hebrew_only_line(value))
                return

            p = self.document.add_paragraph(style='SummaryText')
            p.add_run(label).bold = True
            p.add_run(f":{value}")
        else:
            p = self.document.add_paragraph(style='SummaryText')
            p.add_run(line)

        for run in p.runs:
            run.font.name = 'Aptos'

    def _append_writer_reasoning(self):
        """The writer's thinking as a two-column appendix: 8pt justified with near-zero paragraph gaps
        and small-caps run-in labels in the compact layout (9pt, 3pt gaps otherwise)."""
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        doc = self.document
        styles = doc.styles
        size_pt = self.COMPACT_SMALL_PT if self.compact else 9
        if 'AppendixText' not in [s.name for s in styles]:
            st = styles.add_style('AppendixText', 1)
            st.base_style = styles['BodySans']
            st.font.size = Pt(size_pt)
            self._set_style_complex_size(st, size_pt + 1)
            st.paragraph_format.space_before = Pt(0)
            st.paragraph_format.space_after = Pt(1.5 if self.compact else 3)
            if self.compact:
                st.paragraph_format.line_spacing = 1.0
                st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if not self.compact:
            doc.add_page_break()
        h = doc.add_heading("Appendix: The Writer's Reasoning", level=2)
        for r in h.runs:
            r.font.name = 'Aptos'
        note = doc.add_paragraph(style='AppendixText')
        run = note.add_run(self.appendix_note())
        run.italic = True
        run.font.color.rgb = RGBColor(0x59, 0x59, 0x59)

        start = self._columns(2, 288 if self.compact else 360)
        for heading, text in self.appendix_parts:
            label = doc.add_paragraph(style='AppendixText')
            label.paragraph_format.space_before = Pt(4)
            label.paragraph_format.keep_with_next = True
            lr = label.add_run(heading)
            lr.bold = True
            lr.font.small_caps = True
            for para in [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]:
                self._add_paragraph_with_markdown(" ".join(para.split("\n")), style='AppendixText')
        # Runs carry explicit sizes from the markdown renderer; shrink them to the appendix size.
        self._set_sizes(start, size_pt)
        self._columns(1)

    def generate(self):
        """Main method to generate the .docx file, mirroring print_ready.md structure."""
        # Fetch psalm text data from the database first
        db = TanakhDatabase()
        psalm_data = db.get_psalm(self.psalm_num)
        if not psalm_data:
            raise FileNotFoundError(f"Psalm {self.psalm_num} not found in database.")
        psalm_text_data = {v.verse: {'hebrew': v.hebrew, 'english': v.english} for v in psalm_data.verses}

        # 1. Add Title
        self.document.add_heading(f'Commentary on Psalm {self.psalm_num}', level=1)
        # Adjust spacing after the main title for a "softer" break
        title_style = self.document.styles['Heading 1']
        title_style.paragraph_format.space_after = Pt(12)


        # 2. Add Full Psalm Text
        self._format_psalm_text(self.psalm_num, psalm_text_data)

        # Add a page break after the psalm text table (the compact layout runs straight on)
        if not self.compact:
            self.document.add_paragraph() # Add a paragraph to attach the break to
            self.document.add_page_break()

        # 3. Add Introduction
        self.document.add_heading('Introduction', level=2)
        # Session 405: biblical quotations get the commas and full stops their accents call for
        # (hebrew_punctuation), before the divine-name converter changes the words it matches on.
        intro_content = end_hebrew_quotations(punctuate_biblical_quotations(
            verse_diagrams.isolate(self.intro_path.read_text(encoding='utf-8'))))
        # Use _add_commentary_with_bullets to properly handle blockquotes while preserving headers
        self._process_introduction_content(intro_content.strip(), style='BodySans')

        # 4. Add Verse-by-Verse Commentary
        self.document.add_heading('Verse-by-Verse Commentary', level=2)
        verses_content = self.modifier.modify_text(end_hebrew_quotations(punctuate_biblical_quotations(
            verse_diagrams.isolate(self.verses_path.read_text(encoding='utf-8')))))
        parsed_verses = self._parse_verse_commentary(verses_content, psalm_text_data)

        for verse in parsed_verses:
            self.document.add_heading(f'Verse {verse["number"]}', level=3)

            # Commentary now includes the verse text with punctuation from the LLM
            self._add_commentary_with_bullets(verse["commentary"], style='BodySans', is_verse_commentary=True)

        if self.compact:
            self._compact_body()

        # 5. Add Methodological Summary
        summary_start = None
        if self.stats_path.exists():
            if not self.compact:
                self.document.add_page_break()
            p = self.document.add_heading('Methodological & Bibliographical Summary', level=2)
            for r in p.runs:
                r.font.name = 'Aptos'
            stats_data = json.loads(self.stats_path.read_text(encoding='utf-8'))
            summary_text = self._format_bibliographical_summary(stats_data)

            # Manually add the Models Used section text to the summary string
            model_usage = stats_data.get('model_usage', {})
            if model_usage:
                summary_text += f"\n**Structural Analysis (Macro)**: {model_usage.get('macro_analysis', 'N/A')}"
                summary_text += f"\n**Verse Discovery (Micro)**: {model_usage.get('micro_analysis', 'N/A')}"
                
                if 'liturgical_librarian' in model_usage:
                    summary_text += f"\n**Liturgical Librarian**: {model_usage.get('liturgical_librarian', 'N/A')}"
                
                if 'figurative_curator' in model_usage:
                    summary_text += f"\n**Figurative Curator**: {model_usage.get('figurative_curator', 'N/A')}"

                if 'insight_extractor' in model_usage:
                    summary_text += f"\n**Insights Extraction**: {model_usage.get('insight_extractor', 'N/A')}"

                if 'synthesis_discovery' in model_usage:
                    summary_text += f"\n**Cross-Verse Synthesis Discovery**: {model_usage.get('synthesis_discovery', 'N/A')}"

                if 'synthesis' in model_usage:
                    summary_text += f"\n**Commentary Synthesis**: {model_usage.get('synthesis', 'N/A')}"
                    summary_text += f"\n**Editorial Review**: {model_usage.get('master_editor', 'N/A')}"
                else:
                    writer_model = model_usage.get('master_writer') or model_usage.get('master_editor', 'N/A')
                    summary_text += f"\n**Commentary (Master Writer)**: {writer_model}"
                    if model_usage.get('writer_helper'):   # Session 421
                        summary_text += (f"\n**{WRITER_HELPER_METHODS_LABEL}**: "
                                         f"{model_usage['writer_helper']}")

                if 'citation_filter' in model_usage:
                    summary_text += f"\n**Citation Verifier Filter**: {model_usage.get('citation_filter', 'N/A')}"

                if 'fact_check' in model_usage:
                    summary_text += f"\n**Fact Check**: {model_usage.get('fact_check', 'N/A')}"

                if 'writer_revision' in model_usage:   # Session 401
                    summary_text += f"\n**Revision after the Fact Check (the writer)**: {model_usage.get('writer_revision', 'N/A')}"

                if 'copy_editor' in model_usage:
                    summary_text += f"\n**Copy Editor**: {model_usage.get('copy_editor', 'N/A')}"

                if self.diagrams and 'verse_diagrams' in model_usage:   # Session 424
                    summary_text += f"\n**Verse Diagrams (placed in the finished text)**: {model_usage['verse_diagrams']}"

                for echoes_line in echoes_methods_lines(model_usage):
                    summary_text += f"\n{echoes_line}"
            else:
                summary_text += "\nModel attribution data not available."

            # Now, add the Date Produced section heading and data
            summary_text += "\n\n### Date Produced"
            master_editor_stats = stats_data.get('steps', {}).get('master_editor', {})
            completion_date_str = master_editor_stats.get('completion_date')
            if completion_date_str:
                from datetime import datetime
                dt = datetime.fromisoformat(completion_date_str.replace('Z', '+00:00'))
                date_str = dt.strftime('%B %d, %Y')
                summary_text += f"\n{date_str}"
            else:
                summary_text += "\nDate not available."

            # Parse the summary text and add it with basic formatting
            for line in summary_text.split('\n'):
                stripped_line = line.strip()
                if not stripped_line:
                    continue
                if stripped_line.startswith('###'):
                    p = self.document.add_heading(line.replace('###', '').strip(), level=3)
                    for r in p.runs:
                        r.font.name = 'Aptos'
                elif stripped_line.startswith('##'):
                     p = self.document.add_heading(line.replace('##', '').strip(), level=2)
                     for r in p.runs:
                         r.font.name = 'Aptos'
                elif "Methodological & Bibliographical Summary" in stripped_line:
                    continue  # Skip the redundant title line
                else:
                    if self.compact and summary_start is None:
                        summary_start = self._columns(2)   # the heading stays full width
                    self._add_summary_paragraph(stripped_line.lstrip('- '))
            if summary_start is not None:
                self._set_sizes(summary_start, self.COMPACT_SMALL_PT)
                self._columns(1)

        # 5b. Appendix: the writer's reasoning (Session 387), in two columns at 9pt
        if self.appendix_parts:
            self._append_writer_reasoning()

        # 6. Add Page Numbers to Footer
        section = self.document.sections[0]
        footer = section.footer
        p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        add_page_number(p)

        # 6. Fix complex-script fonts (Arabic/Persian) and Save Document
        self._join_rtl_runs_across_whitespace()
        self._attach_hebrew_end_marks()
        self._mirror_bold_to_complex_script()
        self._fix_complex_script_fonts()
        self._draw_diagrams()   # Session 424: last, so nothing above rewrites the tables
        self.document.save(self.output_path)
        print(f"Successfully generated Word document: {self.output_path}")


def writer_model(psalm_number: int) -> Optional[str]:
    """The writer model recorded in the psalm's psalm_NNN_writer_calls.json, or None."""
    try:
        from src.utils.debug_paths import psalm_output_dir
    except ImportError:  # pragma: no cover
        from .debug_paths import psalm_output_dir
    f = psalm_output_dir(psalm_number) / f"psalm_{psalm_number:03d}_writer_calls.json"
    try:
        return json.loads(f.read_text(encoding="utf-8")).get("model")
    except (OSError, ValueError, AttributeError):
        return None


def writer_reasoning_parts(psalm_number: int) -> list:
    """[(heading, text)] for the DOCX appendix: the forest writer's two calls when their captures
    exist (Session 387), else the one-call writer's capture, else nothing."""
    try:
        from src.utils.debug_paths import thinking_file
    except ImportError:  # pragma: no cover
        from .debug_paths import thinking_file
    parts = []
    for key, heading in (("master_writer_v4_forest_essay", "The essay call"),
                         ("master_writer_v4_forest_verses", "The liturgy and verse-commentary call")):
        f = thinking_file(psalm_number, key, create_dir=False)
        if f.exists() and f.read_text(encoding="utf-8").strip():
            parts.append((heading, f.read_text(encoding="utf-8")))
    if not parts:
        f = thinking_file(psalm_number, "master_writer_v4", create_dir=False)
        if f.exists() and f.read_text(encoding="utf-8").strip():
            parts.append(("The writer", f.read_text(encoding="utf-8")))
    return parts


def export_pdf(docx_path: Path, pdf_path: Optional[Path] = None, timeout: int = 300) -> Optional[Path]:
    """Save a PDF of `docx_path` through Microsoft Word (Windows, via PowerShell COM). Returns the
    PDF path, or None where Word is unavailable; never raises. Word renders the Hebrew exactly as
    the DOCX does, which is why this uses Word rather than a converter."""
    import subprocess
    docx_path = Path(docx_path).resolve()
    pdf_path = Path(pdf_path).resolve() if pdf_path else docx_path.with_suffix('.pdf')
    if sys.platform != 'win32':
        return None
    ps = (f"$w = New-Object -ComObject Word.Application; $w.Visible = $false; "
          f"try {{ $d = $w.Documents.Open('{docx_path}', $false, $true); "
          f"$d.ExportAsFixedFormat('{pdf_path}', 17); $d.Close(0) }} finally {{ $w.Quit() }}")
    try:
        subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command', ps],
                       check=True, capture_output=True, timeout=timeout)
        return pdf_path if pdf_path.exists() else None
    except Exception as e:
        print(f"PDF export skipped ({str(e)[:160]})")
        return None


def main():
    """Command-line interface for the document generator."""
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')

    parser = argparse.ArgumentParser(description="Generate a .docx commentary from pipeline outputs.")
    parser.add_argument("--psalm", type=int, required=True, help="Psalm number.")
    parser.add_argument("--intro", type=Path, required=True, help="Path to the edited introduction markdown file.")
    parser.add_argument("--verses", type=Path, required=True, help="Path to the edited verses markdown file.")
    parser.add_argument("--stats", type=Path, required=True, help="Path to the pipeline_stats.json file.")
    parser.add_argument("--output", type=Path, required=True, help="Path to save the final .docx file.")
    args = parser.parse_args()

    if not args.intro.exists():
        print(f"Error: Introduction file not found at {args.intro}")
        sys.exit(1)
    if not args.verses.exists():
        print(f"Error: Verses file not found at {args.verses}")
        sys.exit(1)
    if not args.stats.exists():
        print(f"Warning: Stats file not found at {args.stats}. Bibliographical summary will be skipped.")

    generator = DocumentGenerator(
        psalm_num=args.psalm,
        intro_path=args.intro,
        verses_path=args.verses,
        stats_path=args.stats,
        output_path=args.output
    )
    generator.generate()


if __name__ == "__main__":
    main()
