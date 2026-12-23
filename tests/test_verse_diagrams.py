# -*- coding: utf-8 -*-
"""Session 424: the diagrams of connections between verses (src/utils/verse_diagrams.py) and the last step
that places them (src/agents/diagram_placer.py). $0: GLM is a stand-in."""
import json
import re
import sys
import unicodedata
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.agents import diagram_placer as dp  # noqa: E402
from src.utils import verse_diagrams as vd  # noqa: E402

EXAMPLE = vd.FENCE.search(dp.PROMPT)[1].replace("after: P12\n", "")


def row(fig, i):
    return nfd(" ".join(c["he"] for c in fig["rows"][i]["cells"]))


def nfd(s):                                        # the order of the vowel marks on a letter varies
    return unicodedata.normalize("NFD", s)


def swap(old, new, body=EXAMPLE):
    assert body.count(old) >= 1, old
    return body.replace(old, new, 1)


# ------------------------------------------------------------------------------------ building one
def test_the_example_in_the_instructions_builds_without_repairs():
    fig, notes = vd.build(EXAMPLE, 76)
    assert notes == [] and [r["ref"] for r in fig["rows"]] == ["Ps 132:18", "Ps 89:40", "Ps 89:46"]
    assert row(fig, 0) == nfd("{אוֹיְבָיו} אַלְבִּישׁ [1:בֹּשֶׁת] וְ[2:עָלָיו] יָצִיץ [3:נִזְרוֹ]")
    assert not any(r["cut_start"] or r["cut_end"] for r in fig["rows"])


def test_the_vowels_come_from_the_database_not_the_writer():
    unpointed = re.sub(r"[\u05B0-\u05C7]", "", EXAMPLE)
    wrong = EXAMPLE.replace("בֹּשֶׁת", "בָּשַׁת")
    assert row(vd.build(unpointed, 76)[0], 0) == row(vd.build(wrong, 76)[0], 0) == row(vd.build(EXAMPLE, 76)[0], 0)


def test_a_spelling_slip_is_repaired_but_missing_words_are_not():
    fig, _ = vd.build(swap("עֲלוּמָיו", "עלומו"), 76)
    assert "יְמֵי עֲלוּמָיו" in row(fig, 2)
    with pytest.raises(vd.DiagramError, match="Ps 132:18"):
        vd.build(swap("אַלְבִּישׁ ", ""), 76)
    fig, _ = vd.build(swap("הִקְצַרְתָּ ", ""), 76)            # cut inside a clause: carried to its end
    assert row(fig, 2) == row(vd.build(EXAMPLE, 76)[0], 2) and not fig["rows"][2]["cut_start"]


def test_one_missing_or_invented_word_in_a_long_verse_is_refused():
    v = vd.load_verse(("Lamentations", 2, 17, 17))
    words = "".join(a + b for a, b in zip(v.cl, v.sep)).split()
    cells = list(words)
    assert len(vd._take_from_database(cells, v, "L")[0]) == len(words)
    with pytest.raises(vd.DiagramError, match="a word is missing"):
        vd._take_from_database(cells[:3] + cells[4:], v, "L")
    with pytest.raises(vd.DiagramError, match="cannot line up"):
        vd._take_from_database(cells[:3] + ["גם"] + cells[3:], v, "L")
    split = cells[:-1] + [words[-1][:3], words[-1][3:]]
    assert vd._take_from_database(split, v, "L")[0] == vd._take_from_database(cells, v, "L")[0]


def test_a_half_verse_is_accepted_and_marked_as_cut():
    body = ("title: t\nverse: Lam 2:7a | the Temple\n[1:זנח] = [1:cast off]\nאדני = the Lord\n[x:מזבחו] = [x:His altar]\n"
            "[2:נאר] = He [2:repudiated]\n[x:מקדשו] = [x:His sanctuary]\nהסגיר ביד אויב = He handed over to the enemy\n"
            "חומת ארמנותיה = the walls of her palaces\n"
            "verse: v. 39\nואתה = Yet You\n[1:זנח]ת = You [1:cast off]\nותמאס = and spurned\nהתעברת = You raged\n"
            "עם־[x:משיחך] = at [x:Your anointed]\n"
            "verse: 89:40\n[2:נאר]תה = You [2:repudiated]\n[x:ברית עבדך] = [x:the covenant of Your servant]\n"
            "חללת לארץ נזרו = You profaned his crown to the ground")
    fig, notes = vd.build(body, 89)
    assert notes == [] and [r["ref"] for r in fig["rows"]] == ["Lam 2:7", "Ps 89:39", "Ps 89:40"]
    assert (fig["rows"][0]["cut_start"], fig["rows"][0]["cut_end"]) == (False, True)
    assert nfd("אֲדֹנָי") in row(fig, 0) and nfd("[1:זָנַחְ]תָּ") in row(fig, 1) and nfd("עִם־{מְשִׁיחֶךָ}") in row(fig, 1)


GLM_EXODUS = ("title: What is visited upon the children\nverse: Exod 34:7 | the warning\nוְ[x:פֹּקֵד] = and [x:He visits]\n"
              "עֲוֺן אָבוֹת = the iniquity of the fathers\n[2:עַל]־[1:בָּנִים] = [2:upon] [1:the children]\n"
              "וְ[2:עַל]־[1:בְּנֵי] [1:בָנִים] = and [2:upon] [1:the children's] [1:children]\nverse: Ps 90:16 | the request\n"
              "יֵרָאֶה אֶל־עֲבָדֶיךָ פָּעֳלֶךָ = Let Your work be seen by Your servants\nוַהֲדָרְךָ = and Your splendor\n"
              "[2:עַל]־[1:בְּנֵיהֶם] = [2:upon] [1:their children]")


def test_the_section_is_found_in_a_long_verse_despite_a_stray_and():
    """GLM's own block from the S424 trial: 'and' added to the first word, the verse cut before its last clause."""
    fig, _ = vd.build(GLM_EXODUS, 90)
    first = fig["rows"][0]
    assert vd.letters(first["cells"][0]["he"]) == "פקד" and (first["cut_start"], first["cut_end"]) == (True, True)
    assert nfd("וְ[1:עַל]־[2:בְּנֵי]") in row(fig, 0)      # this "and" the verse has


def test_a_quotation_cut_inside_a_clause_is_carried_to_its_end():
    """GLM's third block, dropped at first: Exod 34:7 stopped at 'upon the children'."""
    fig, _ = vd.build("title: t\nverse: Exod 34:7\nפקד [x:עון אבות] [1:על][2:בנים]\nverse: Ps 90:16\n"
                      "יראה אל עבדיך פעלך ו[x:הדרך] [1:על][2:בניהם]", 90)
    assert vd.letters(row(fig, 0)) == "פקדעונאבותעלבנימועלבניבנימ" and fig["rows"][0]["cut_end"]
    assert row(fig, 0).endswith(nfd("[2:בָּנִים] וְעַל־ בְּנֵי בָנִים"))


def test_the_mark_of_a_cut_verse_stays_with_its_word():
    cells = [{"he": "מִלָּה", "brk": 0} for _ in range(14)]
    row_ = {"ref": "Ps 1:1", "who": "", "cells": cells, "cut_start": True, "cut_end": True}
    xml = [t.text for t in vd.render({"title": "t", "rows": [row_]})[1].iter() if t.tag.endswith("}t")]
    assert xml[1].startswith("… מִלָּה ") and xml[-1].endswith(" מִלָּה …") and cells[0]["he"] == "מִלָּה"


def test_a_printed_divine_name_still_matches():
    v = vd.load_verse(("Psalms", 118, 1, 1))
    assert v.letters.startswith("הודוליהוה")
    body = ("title: t\nverse: Ps 118:1\n[1:הודו] = [1:Give thanks]\nלה׳ = to the LORD\nכי טוב = for He is good\n"
            "[2:כי לעולם חסדו] = [2:His love is forever]\n"
            "verse: Ps 136:2\n[1:הודו] = [1:Give thanks]\nלא‑להי הא‑להים = to the God of gods\n"
            "[2:כי לעולם חסדו] = [2:His love is forever]")
    fig, _ = vd.build(body, 118)
    assert "לַיהֹוָה" in row(fig, 0) and "לֵאלֹהֵי הָאֱלֹהִים" in row(fig, 1)


# ------------------------------------------------------------------------------- the author's rules
def test_a_color_without_a_partner_becomes_plain_text():
    fig, notes = vd.build(swap("יָצִיץ", "[4:יָצִיץ]"), 76)
    assert "[4:" not in json.dumps(fig, ensure_ascii=False) and "יָצִיץ" in row(fig, 0) and len(notes) == 1


def test_red_is_taken_off_a_word_the_verses_share():
    body = EXAMPLE.replace("[2:", "[x:")           # upon him, red in both verses: the author's complaint
    fig, notes = vd.build(body, 76)
    assert "{עָלָיו}" not in row(fig, 0) + row(fig, 2) and sum("red taken off" in n for n in notes) == 2
    assert "{אוֹיְבָיו}" in row(fig, 0)              # a real difference keeps it


def test_an_english_gloss_is_accepted_and_not_printed():
    """The author: no English in the diagram. A gloss written from habit is dropped, not the diagram."""
    glossed = EXAMPLE.replace("[3:נִזְרוֹ]\nverse: Ps 89:40", "[3:נִזְרוֹ] = but on him [3:his crown] shall gleam\nverse: Ps 89:40")
    assert glossed != EXAMPLE and vd.build(glossed, 76) == vd.build(EXAMPLE, 76)


def test_a_colored_phrase_keeps_its_color_across_the_space():
    fig, _ = vd.build("title: t\nverse: Ps 80:13\nלמה פרצת גדריה וארוה [1:כל עברי דרך]\n"
                      "verse: v. 42\n[x:שסהו] [1:כל־עברי דרך] היה חרפה לשכניו", 89)
    assert vd.letters("".join(t for k, t in vd.parts(vd.join_words(fig["rows"][0]["cells"])) if k == "1")) == "כלעברידרכ"
    assert [k for k, _ in vd.parts(vd.join_words(fig["rows"][1]["cells"]))] == ["red", "", "1", ""]


def test_colors_are_numbered_in_reading_order():
    fig, _ = vd.build(EXAMPLE.replace("[1:", "[9:").replace("[3:", "[1:").replace("[9:", "[3:"), 76)
    assert row(fig, 0) == row(vd.build(EXAMPLE, 76)[0], 0)


@pytest.mark.parametrize("body, why", [
    (re.sub(r"\[\d:([^\]]*)\]", r"\1", EXAMPLE), "no word is shared"),
    (swap("Ps 89:40", "Berakhot 4b"), "not a Bible reference"),
    (swap("Ps 89:40", "Ps 89:99"), "no such verse"),
    (swap("Ps 89:46", "Ps 89:40"), "same verse twice"),
    (swap("title: Who", "Who"), "cannot read"),
    (swap("[1:בֹּשֶׁת]", "[1:בֹּשֶׁת"), "marks it cannot read"),
    ("title: t\nverse: v. 1\nא = a", "at least two verses"),
])
def test_unusable_blocks_are_refused(body, why):
    with pytest.raises(vd.DiagramError, match=why):
        vd.build(body, 89)


def test_every_verse_in_the_bible_reads_back_whole():
    """The database text (ketiv/qere, paseq, notes) survives the round trip for a sample of all books."""
    import sqlite3
    con = sqlite3.connect(vd.DB_PATH)
    refs = con.execute("select book_name, chapter, verse from verses where verse_id % 40 = 0 or hebrew like '%[%' "
                       "limit 1500").fetchall()
    for b, c, n in refs:
        v = vd.load_verse((b, c, n, n))
        text = "".join(x + s for x, s in zip(v.cl, v.sep)).strip()
        cells, a, z = vd._take_from_database([text], v, f"{b} {c}:{n}")
        assert cells[0]["he"] == text and not a and not z
        assert not re.search(r"[()\[\]{}*\u0591-\u05AF]", text), (b, c, n)


def test_a_title_loses_quotes_around_it_and_a_stray_label():
    def title(t):
        return vd.build(swap("Who wears the crown, and who wears the shame", t), 76)[0]["title"]
    assert title("The crown | the enemies") == title('"The crown"') == title("“The crown”") == "The crown"
    assert title('"Not in anger" hardened into "in anger"') == '"Not in anger" hardened into "in anger"'


# ------------------------------------------------------------------------------- placing them (last step)
ESSAY = ("#### The crown\n\nPsalm 132:18 promised the crown; Psalm 89:40 and 89:46 take it away.\n\nAnother point.\n\n"
         "---LITURGICAL-SECTION-START---\n\n#### Full psalm\n\nIt is said on Wednesday (132:18).\n")
NOTES = ("**Verse 40**\n\nאבג\n\n> T.\n\nThe promise was this (Ps. 132:18), and v. 46 undoes it:\n\n> אבג\n\n>\n\n> Quoted.\n\n"
         "Next.\n\n- a list line\n\n**Verse 41–42**\n\nאבג\n\n> T.\n\nPsalm 132 again.\n\n**Verse 50**\n\nאבג\n\n> T.\n\nNo comparison.\n")


def block(after, body=EXAMPLE):
    return f"```diagram\nafter: P{after}\n{body}```\n"


def test_only_prose_of_the_essay_and_the_notes_is_numbered():
    shown, paras, units = dp.number(ESSAY, NOTES)
    assert [ln[:12] for ln in shown.splitlines() if ln.startswith("[P")] == [
        "[P1] Psalm 1", "[P2] Another", "[P3] The pro", "[P4] Next.", "[P5] Psalm 1", "[P6] No comp"]
    assert "Wednesday" not in shown and [p.unit for p in paras] == [0, 0, 1, 1, 2, 3]
    assert NOTES.split("\n")[paras[2].line] == "> Quoted."           # the quotation stays with its paragraph
    assert [list(u[0]) for u in units] == [[], [40], [41, 42], [50]]


def test_the_text_can_only_gain_lines_and_gives_them_back():
    _, paras, units = dp.number(ESSAY, NOTES)
    figs, bad, _ = dp.read_reply(block(3) + block(1) + block(3, EXAMPLE.replace("title: Who", "title: So who"))
                                 + block(3, "\n".join(EXAMPLE.splitlines()[:5]) + "\n"), paras, units, 89)
    figs = dp.merge(figs)
    assert bad == [] and [f["after"] for f in figs] == [1, 3, 3]           # the second copy of P3's is dropped
    essay, notes = dp.place(ESSAY, NOTES, figs)
    assert "take it away.\n\n[[Diagram 1 · Who" in essay and "> Quoted.\n\n[[Diagram 2 ·" in notes
    assert notes.index("[[Diagram 2") < notes.index("[[Diagram 3") < notes.index("Next.")
    assert (vd.strip(essay), vd.strip(notes)) == (ESSAY, NOTES)
    assert dp.place(ESSAY, NOTES, []) == (ESSAY, NOTES)


@pytest.mark.parametrize("text", ["a\n\nb", "a\nb\n", "a", "a\n\n\n\nb\n\n", "a\n\n> q\n"])
def test_strip_is_the_exact_reverse_of_insert(text):
    for i in range(len(text.split("\n"))):
        out = vd.insert(text, [(i, "[[Diagram 1 · t · x]]"), (i, "[[Diagram 2 · t · x]]")])
        assert out.index("Diagram 1") < out.index("Diagram 2") and vd.strip(out) == text


def test_a_diagram_may_only_illustrate_a_comparison_made_where_it_stands():
    _, paras, units = dp.number(ESSAY, NOTES)
    figs, bad, _ = dp.read_reply(block(6) + block(99) + EXAMPLE.join(["```diagram\n", "```\n"]), paras, units, 89)
    assert figs == [] and "Ps 132:18 is not cited in the note it follows" in bad[0]
    assert all("does not name a numbered paragraph" in b for b in bad[1:]) and len(bad) == 3
    chapter = "title: t\nverse: Ps 132:18\n" + EXAMPLE.splitlines()[2] + "\nverse: v. 42\nשסהו כל עברי דרך היה חרפה לשכניו\n"
    _, bad, _ = dp.read_reply(block(5, chapter), paras, units, 89)       # "Psalm 132" is citation enough
    assert "not cited" not in bad[0] and "no word is shared" in bad[0]


def test_what_a_note_cites():
    got = dp.cited("See Exod. 34:6–7, 9 and vv. 13, 14, and 26; verse 3b; vv. 41–43. Isa 1:2, 3:4.", 89)
    assert got == {(34, 6), (34, 7), (34, 9), (1, 2), (3, 4), (89, 3)} | {(89, v) for v in (13, 14, 26, 41, 42, 43)}
    assert dp._chapters("Psalm 6 opens; Deut. 3:24; in Deuteronomy 32, too.") == {("Psalms", 6), ("Deuteronomy", 32)}


def test_the_model_gets_the_places_where_verses_share_words():
    notes = ("**Verse 41–42**\n\nPsalm 80:13 asks the same (Ps. 80:13), and see Ps. 1:1.\n\n**Verse 43**\n\nIts twin is Lam. 2:17. "
             "The right hand of vv. 13, 14, and 26 is now the enemy's.\n")
    found = vd.offers(notes, 89, "The essay has Lam. 2:17 too.")
    assert found[0].startswith("Essay: Lam 2:17 and v. 43 share")
    assert any(f.startswith("Verse 41–42: Ps 80:13 and v. 42 share") for f in found)
    assert "Verse 43: ימין is in vv. 13, 14, 26, 43" in found and not any("1:1 " in f for f in found)
    assert vd.letters(found[1]).endswith(vd.letters("כל עברי דרך"))
    prompt = dp.build_prompt("The essay has Lam. 2:17 too.", notes, 89)
    assert found[0] in prompt and "[P2] Psalm 80:13" in prompt and "{" not in prompt
    assert "found none" in dp.build_prompt("x", "**Verse 1**\n\nNothing is compared.\n", 89)


# ---------------------------------------------------------------------------------- the step as a whole
@pytest.fixture
def guide(tmp_path, monkeypatch):
    monkeypatch.setenv("ZAI_API_KEY", "test")
    (tmp_path / "psalm_089_edited_intro.md").write_text(ESSAY, encoding="utf-8")
    (tmp_path / "psalm_089_edited_verses.md").write_text(NOTES, encoding="utf-8")
    sent = []

    def reply_with(*texts):
        left = list(texts)

        def stream(messages, **kw):
            sent.append([dict(m) for m in messages])
            return {"text": left.pop(0), "thinking": "th", "finish": "stop", "seconds": 1.0,
                    "usage": {"input": 1000, "cache_read": 0, "output": 100, "reasoning": 50}}
        monkeypatch.setattr(dp.glm_client, "stream", stream)
        monkeypatch.setattr(dp.time, "sleep", lambda s: None)
        return sent
    return tmp_path, reply_with


def _texts(folder):
    return tuple((folder / f"psalm_089_edited_{n}.md").read_text(encoding="utf-8") for n in ("intro", "verses"))


def test_a_faulty_diagram_goes_back_once_and_the_good_one_is_kept(guide):
    from src.utils.cost_tracker import CostTracker
    folder, reply_with = guide
    broken = block(3, EXAMPLE.replace("אַלְבִּישׁ ", ""))
    sent = reply_with(block(1) + broken, block(3))
    tracker = CostTracker()
    figs = dp.DiagramPlacer(tracker).run(89, folder)
    assert [f["after"] for f in figs] == [1, 3] and vd.load(folder, 89) == figs
    assert sent[1][1] == {"role": "assistant", "content": block(1) + broken, "reasoning_content": "th"}
    assert "words are missing" in sent[1][2]["content"] and "The verse reads" in sent[1][2]["content"]
    assert tuple(map(vd.strip, _texts(folder))) == (ESSAY, NOTES)
    assert tracker.get_total_cost() == pytest.approx(2 * (1000 * 1.40 + 100 * 4.40) / 1e6)
    dp.DiagramPlacer(tracker).run(89, folder)                             # unchanged: no third call
    assert len(sent) == 2
    (folder / "psalm_089_edited_intro.md").write_text(ESSAY, encoding="utf-8")   # STEP 5c on a resumed run
    dp.DiagramPlacer(tracker).run(89, folder)
    assert len(sent) == 2 and "[[Diagram 1" in _texts(folder)[0]


def test_a_second_faulty_answer_is_left_out_and_none_means_none(guide):
    folder, reply_with = guide
    broken = block(3, EXAMPLE.replace("אַלְבִּישׁ ", ""))
    reply_with(block(1) + broken, broken)
    assert [f["after"] for f in dp.DiagramPlacer().run(89, folder)] == [1]
    assert "words are missing" in json.loads((folder / "psalm_089_diagrams_call.json").read_text(encoding="utf-8"))["left_out"][0]
    reply_with("NONE")
    assert dp.DiagramPlacer().run(89, folder, reuse=False) == [] and _texts(folder) == (ESSAY, NOTES)


def test_a_failure_leaves_the_guide_alone(guide, monkeypatch):
    folder, reply_with = guide
    reply_with("", "")
    with pytest.raises(RuntimeError, match="both attempts failed"):
        dp.DiagramPlacer().run(89, folder)
    monkeypatch.delenv("ZAI_API_KEY")
    with pytest.raises(RuntimeError, match="ZAI_API_KEY"):
        dp.DiagramPlacer().run(89, folder)
    assert _texts(folder) == (ESSAY, NOTES) and vd.load(folder, 89) == []


def test_no_writing_stage_hears_of_diagrams():
    """The author: diagram instructions must not change how the essay and the notes are written."""
    for name in ("forest_writer", "writer_helper", "master_editor", "writer_revision", "copy_editor"):
        text = (ROOT / "src" / "agents" / f"{name}.py").read_text(encoding="utf-8")
        assert "verse_diagrams" not in text and "```diagram" not in text, name


# --------------------------------------------------------------------------------------- the page
def _generate(tmp_path, compact=True):
    from src.utils.document_generator import DocumentGenerator
    _, paras, units = dp.number(ESSAY, NOTES)
    figs = dp.read_reply(block(1) + block(3) + block(4), paras, units, 89)[0]
    a, b = dp.place(ESSAY, NOTES, figs)
    (tmp_path / "psalm_089_edited_intro.md").write_text(a, encoding="utf-8")
    (tmp_path / "psalm_089_edited_verses.md").write_text(b, encoding="utf-8")
    vd.save(figs, tmp_path, 89)
    out = tmp_path / "g.docx"
    DocumentGenerator(89, tmp_path / "psalm_089_edited_intro.md", tmp_path / "psalm_089_edited_verses.md",
                      tmp_path / "none.json", out, compact=compact).generate()
    import docx
    return docx.Document(out)


@pytest.mark.parametrize("compact", [True, False])
def test_the_docx_draws_the_tables_where_the_lines_were(tmp_path, compact):
    d = _generate(tmp_path, compact)
    from docx.oxml.ns import qn
    tables = [t for t in d.element.body.iter(qn("w:tbl")) if t.find(qn("w:tblPr")).find(qn("w:bidiVisual")) is not None]
    text = "\n".join(p.text for p in d.paragraphs)
    assert len(tables) == 3 and "[[Diagram" not in text and "tl2br" not in d.element.xml
    assert text.count("Who wears the crown, and who wears the shame") == 3
    before = tables[0].getprevious().getprevious()
    assert "".join(t.text for t in before.iter(qn("w:t"))) == "Psalm 132:18 promised the crown; Psalm 89:40 and 89:46 take it away."
    fills = {s.get(qn("w:fill")) for s in tables[0].iter(qn("w:shd"))}
    assert fills == {vd.FILL["1"], vd.FILL["2"], vd.FILL["3"]}
    for r in tables[0].iter(qn("w:r")):                      # never red inside a shared color
        pr = r.find(qn("w:rPr"))
        c = pr.find(qn("w:color"))
        assert not (pr.find(qn("w:shd")) is not None and c is not None and c.get(qn("w:val")) == vd.RED)


def test_a_long_verse_breaks_where_the_verse_breaks_and_fits_the_page():
    con_text = vd.load_verse(("Lamentations", 2, 17, 17))
    words = "".join(a + b for a, b in zip(con_text.cl, con_text.sep)).split()
    cells, _, _ = vd._take_from_database(words, con_text, "Lam 2:17")
    lines = vd.wrap_cells(cells, 5000)
    assert len(lines) > 1 and all(sum(map(vd.cell_width, ln)) <= 5000 for ln in lines)
    assert sum(lines, []) == cells


def test_the_divine_name_is_printed_as_everywhere_else():
    body = ("title: t\nverse: Ps 118:1\n[1:הודו] = [1:Give thanks]\nליהוה כי טוב = to the LORD, for He is good\n"
            "כי לעולם חסדו = His love is forever\nverse: Ps 136:2\n[1:הודו] = [1:Give thanks]\n"
            "לאלהי האלהים = to the God of gods\nכי לעולם חסדו = His love is forever")
    xml = "".join(t.text or "" for e in vd.render(vd.build(body, 118)[0]) for t in e.iter()
                  if t.tag.endswith("}t"))
    assert "יהוה" not in re.sub(r"[\u05B0-\u05C7]", "", xml) and "אלהי" not in re.sub(r"[\u05B0-\u05C7]", "", xml)
