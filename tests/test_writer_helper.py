"""Session 421: the GLM-5.4 writer with Gemini 4 Carbon as a cold-reading helper ($0, fake clients).

The essay texts are pinned to what the author approved (S420 arm `helper3`, run on Ps 89 in S421): the saved
Ps 89 helper prompt and edit request are rebuilt byte for byte from the saved draft and notes. Session 422
changed all four texts by exactly the (old, new) pairs in writer_helper.S422_*_EDITS; the live texts are
pinned to the S421 texts plus those pairs.
"""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.agents import forest_writer as fw  # noqa: E402
from src.agents import writer_helper as wh  # noqa: E402
from src.utils.cost_tracker import CostTracker  # noqa: E402

PS89 = ROOT / "archive" / "psalm_89_S421_glm_helper"


# ---------------------------------------------------------------------------------------- approved texts
@pytest.mark.skipif(not (PS89 / "helper3" / "helper_prompt.txt").exists(), reason="the S421 archive is absent")
def test_the_essay_helper_prompt_is_the_approved_ps89_prompt_byte_for_byte():
    saved = (PS89 / "helper3" / "helper_prompt.txt").read_text(encoding="utf-8")
    draft = (PS89 / "glm-essay" / "essay_draft.md").read_text(encoding="utf-8")
    # The brief-echo list needs the full Ps 89 essay instructions (a MasterEditor build); take it from the
    # saved prompt, and rebuild everything else.
    a = saved.index("found this shared wording:\n\n") + len("found this shared wording:\n\n")
    echoes = saved[a:saved.index("\n\nSome of it is ordinary English")]
    body = wh.essay_body(draft)
    rebuilt = wh.ESSAY_HELPER_PROMPT_S421.format(psalm=89, psalm_text=wh.psalm_text(89), essay=body,
                                            hits=wh.hit_list(body), echoes=echoes)
    assert rebuilt == saved


@pytest.mark.skipif(not (PS89 / "helper3" / "edit_request.txt").exists(), reason="the S421 archive is absent")
def test_the_essay_edit_request_is_the_approved_ps89_request_byte_for_byte():
    notes = (PS89 / "helper3" / "helper_notes.md").read_text(encoding="utf-8")
    saved = (PS89 / "helper3" / "edit_request.txt").read_text(encoding="utf-8")
    assert wh.ESSAY_EDIT_REQUEST_S421 + notes.strip() + "\n" == saved


def test_the_glm_essay_asks_for_2200_to_2600_words():
    instr = fw.essay_instructions(76, "### 76:2 — Rashi\nx\n")
    out = wh.glm_essay_instructions(instr)
    assert wh.ESSAY_LENGTH_GLM in out and wh.ESSAY_LENGTH_PROD not in out
    # the length line, and (S422) the draft's headings and the sound rule, are the only differences
    back = (out.replace(wh.ESSAY_LENGTH_GLM, wh.ESSAY_LENGTH_PROD).replace(wh._HEADINGS_GLM, wh._HEADINGS_PROD)
            .replace(wh.SOUND_RULE, "").replace(wh.HEBREW_POEM_NO_ORIGINAL, ""))
    assert back == instr
    with pytest.raises(ValueError, match="length line moved"):
        wh.glm_essay_instructions(out)


def test_the_echo_list_finds_the_briefs_words_and_the_known_signposts():
    brief = "Open with the shape of the poem and say what the psalm is about."
    text = "First, the shape, once. Then the psalm is about a festival.\nNothing shared here."
    out = wh.echo_list(text, brief)
    assert "the psalm is about" in out and '"the shape", in: "First, the shape, once."' in out and "Nothing shared" not in out
    assert wh.echo_list("Nothing.", brief) == "- (none)"


def test_fixed_lines_are_each_verses_hebrew_and_translation_only():
    rest = (f"{fw.LIT_MARKER}\n\n#### Full psalm\nאַשְׁרֵי quoted here.\n\n> a liturgy quote\n\n"
            "### VERSE COMMENTARY\n\n**Verse 1**\n\nלַמְנַצֵּחַ.\n\n> For the leader.\n\nThe note, with > in it.\n\n"
            "**Verses 2–3**\n\nא.\n\n> One.\n\nב.\n\n> Two.\n\nNote.\n\n> a quoted poem in the note\n")
    assert wh.fixed_lines(rest) == ["לַמְנַצֵּחַ.", "> For the leader.", "א.", "> One.", "ב.", "> Two."]


# ---------------------------------------------------------------------------------------- the writer
REST = (f"{fw.LIT_MARKER}\n\n#### Full psalm\nRecited on Sukkot (v. 3).\n\n### VERSE COMMENTARY\n\n"
        "**Verse 1**\n\nלַמְנַצֵּחַ.\n\n> For the leader.\n\nNote.\n\n"
        "**Verses 2–3**\n\nא.\n\n> One.\n\nב.\n\n> Two.\n\nNote, the most astonishing.\n")


def _run_glm_writer(tmp_path, monkeypatch, glm_texts):
    import src.utils.debug_paths as dp
    from src.agents.master_editor import MASTER_WRITER_PROMPT_V4, MasterEditor
    from src.utils import glm_client

    monkeypatch.chdir(tmp_path)
    (tmp_path / "output" / "debug").mkdir(parents=True)
    monkeypatch.setattr(dp, "OUTPUT_ROOT", tmp_path / "output")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    monkeypatch.setattr(wh, "psalm_text", lambda n, db=None: "1. א\nOne")
    glm_calls, helper_calls = [], []
    texts = list(glm_texts)

    def fake_stream(messages, max_tokens=0, model=""):
        glm_calls.append(messages)
        t = texts.pop(0)
        return {"text": t, "thinking": f"thought {len(glm_calls)}", "finish": "stop", "seconds": 1.0,
                "usage": {"input": 1000, "cache_read": 9000 if len(glm_calls) > 1 else 0, "output": 500,
                          "reasoning": 200}}
    monkeypatch.setattr(glm_client, "stream", fake_stream)
    ed = MasterEditor(main_model="glm-5.4", cost_tracker=CostTracker())

    def fake_helper(base, messages, label, keepalive_turn=None):
        helper_calls.append((base, messages[0]["content"][0]["text"], label))
        ed._forest_record(base["model"], label, {"input": 100, "cache_write": 0, "cache_write_1h": 0,
                                                 "cache_read": 0, "output": 50}, 1.0, "STOP")
        return {"text": f"NOTES for {label}", "thinking": "helper thoughts", "content": {}}
    monkeypatch.setattr(ed, "_forest_gemini", fake_helper)
    psalm_text = "".join(f"### Verse {n}\n**Hebrew:** א\n**English:** e\n\n" for n in (1, 2, 3))
    prompt = MASTER_WRITER_PROMPT_V4.format(
        psalm_number=77, psalm_text=psalm_text, macro_analysis="M", micro_analysis="m",
        research_bundle="### 77:2 — Rashi\nx\n", phonetic_section="P", curated_insights="I",
        cross_verse_observations="OBS")
    return ed, glm_calls, helper_calls, ed._call_forest_writer("glm-5.4", prompt, 77, "master_writer_v4")


def test_the_glm_writer_drafts_reads_cold_and_edits_both_parts_in_one_conversation(tmp_path, monkeypatch):
    draft = "### INTRODUCTION ESSAY\n\nFirst, the shape. The draft essay."
    edited = "### INTRODUCTION ESSAY\n\n#### The turn\n\nThe edited essay."
    rest_edited = REST.replace("Note, the most astonishing.", "Note, plainly.")
    ed, glm, helper, res = _run_glm_writer(tmp_path, monkeypatch, [draft, edited, REST, rest_edited])

    # the essay instructions carry GLM's length line
    assert wh.ESSAY_LENGTH_GLM in glm[0][0]["content"] and wh.ESSAY_LENGTH_PROD not in glm[0][0]["content"]
    # the helper is Gemini 4 Carbon, reading the draft (not the instructions), then the verse draft
    assert [h[2] for h in helper] == ["essay_helper", "verses_helper"]
    assert all(h[0]["model"] == "gemini-4-carbon" and h[0]["thinking_level"] == "medium" for h in helper)
    assert "The draft essay." in helper[0][1] and "YOUR INPUTS" not in helper[0][1]
    assert "The edited essay." in helper[1][1] and "Note, the most astonishing." in helper[1][1]
    assert '"the shape"' in helper[0][1], "the brief-echo list reaches the helper"
    # one conversation: every GLM turn replays the earlier ones, reasoning included
    edit_turn, verse_turn, verse_edit_turn = glm[1], glm[2], glm[3]
    assert edit_turn[1] == {"role": "assistant", "content": draft, "reasoning_content": "thought 1"}
    assert "NOTES for essay_helper" in edit_turn[2]["content"] and "one editing pass on your essay" in edit_turn[2]["content"]
    assert [m["role"] for m in verse_turn] == ["user", "assistant", "user", "assistant", "user"]
    assert verse_turn[3]["content"] == edited and "LITURGY AND VERSE COMMENTARY" in verse_turn[4]["content"]
    assert verse_edit_turn[5] == {"role": "assistant", "content": REST, "reasoning_content": "thought 3"}
    assert "NOTES for verses_helper" in verse_edit_turn[6]["content"]
    assert verse_edit_turn[0] == glm[0][0], "every call opens with the same first turn (Z.ai's cache)"

    assert res["introduction"].startswith("#### The turn") or "The edited essay." in res["introduction"]
    assert "Note, plainly." in res["verse_commentary"]
    tel = res["writer_telemetry"]
    assert [c["label"] for c in tel["calls"]] == ["essay", "essay_helper", "essay_edit", "verses",
                                                   "verses_helper", "verses_edit"]
    assert tel["helper"] == "gemini-4-carbon" and tel["verses_edit"]["fixed_lines_changed"] == 0
    assert tel["structure_problems"] == []
    out = tmp_path / "output" / "psalm_77"
    assert (out / "psalm_077_essay_helper_notes.md").read_text(encoding="utf-8") == "NOTES for essay_helper\n"
    assert (out / "psalm_077_verses_helper_notes.md").exists()
    assert (out / "psalm_077_verses_draft_before_edit.md").read_text(encoding="utf-8") == REST
    assert (out / "psalm_077_essay_draft_before_edit.md").read_text(encoding="utf-8") == draft
    verses_thinking = (out / "psalm_077_master_writer_v4_forest_verses_thinking.txt").read_text(encoding="utf-8")
    assert verses_thinking == "thought 3\n\nEditing pass:\n\nthought 4"
    assert json.loads((out / "psalm_077_forest_essay_call.json").read_text(encoding="utf-8"))["verse_call_done"]
    # billed once per call: GLM's four calls and Carbon's two
    glm_u = ed.cost_tracker.usage_by_model["glm-5.4"]
    assert (glm_u.input_tokens, glm_u.cache_read_tokens, glm_u.output_tokens) == (4000, 27000, 2000)
    assert ed.cost_tracker.usage_by_model["gemini-4-carbon"].output_tokens == 100


def test_a_verse_edit_that_breaks_the_structure_is_not_used(tmp_path, monkeypatch):
    draft = "### INTRODUCTION ESSAY\n\nThe essay."
    broken = REST.replace("**Verses 2–3**", "**Verse 2**")   # verse 3 loses its header... and gains a line
    ed, glm, helper, res = _run_glm_writer(tmp_path, monkeypatch, [draft, draft, REST, broken.split("**Verse 2**")[0]])
    assert "the most astonishing" in res["verse_commentary"], "the draft is kept"
    assert res["writer_telemetry"]["verses_edit"] is None
    assert not (tmp_path / "output" / "psalm_77" / "psalm_077_verses_draft_before_edit.md").exists()


def test_the_glm_revision_bills_once(monkeypatch):
    from src.agents import writer_revision as wr
    from src.utils import glm_client
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    sent = []

    def fake_stream(messages, max_tokens=0, model=""):
        sent.append((messages, max_tokens, model))
        return {"text": "REVISED", "thinking": "why", "finish": "stop", "seconds": 2.0,
                "usage": {"input": 3000, "cache_read": 1000, "output": 800, "reasoning": 300}}
    monkeypatch.setattr(glm_client, "stream", fake_stream)
    rev = wr.WriterRevision(cost_tracker=CostTracker(), model="glm-5.4")
    text, thinking, u, secs = rev._call("the user turn")
    assert (text, thinking, secs) == ("REVISED", "why", 2.0)
    assert sent[0][0] == [{"role": "system", "content": wr.SYSTEM}, {"role": "user", "content": "the user turn"}]
    assert sent[0][1:] == (wr.REVISION_MAX_TOKENS, "glm-5.4")
    usage = rev.cost_tracker.usage_by_model["glm-5.4"]
    assert (usage.input_tokens, usage.cache_read_tokens, usage.output_tokens) == (3000, 1000, 800)


def test_glm_chat_messages_replays_reasoning_and_joins_blocks():
    from src.utils.glm_client import chat_messages
    msgs = [{"role": "user", "content": [{"type": "text", "text": "a", "cache_control": {"type": "ephemeral"}},
                                         {"type": "text", "text": "b"}]},
            {"role": "assistant", "content": {"text": "essay", "reasoning": "r"}},
            {"role": "user", "content": "plain"}]
    assert chat_messages(msgs) == [{"role": "user", "content": "ab"},
                                   {"role": "assistant", "content": "essay", "reasoning_content": "r"},
                                   {"role": "user", "content": "plain"}]


# ---------------------------------------------------------------------------------------- the methods page
def test_the_methods_page_names_the_helper_after_the_writer(tmp_path):
    from src.utils.pipeline_summary import WRITER_HELPER_METHODS_LABEL
    for f in ("src/utils/document_generator.py", "src/utils/commentary_formatter.py"):
        src = (ROOT / f).read_text(encoding="utf-8")
        w = src.index("**Commentary (Master Writer)**")
        h = src.index("WRITER_HELPER_METHODS_LABEL}**")
        assert w < h < src.index("Citation Verifier Filter" if "document" in f else "echoes_methods_lines(agent")
    assert "Cold Reader" in WRITER_HELPER_METHODS_LABEL and "edits each from its notes" in WRITER_HELPER_METHODS_LABEL
    pipe = (ROOT / "scripts" / "run_enhanced_pipeline.py").read_text(encoding="utf-8")
    assert 'tracker.track_model_for_step("writer_helper"' in pipe and '"glm-5.4"],' in pipe


def test_a_glm_guides_appendix_note_says_how_it_was_written(tmp_path, monkeypatch):
    import src.utils.debug_paths as dp
    from src.utils.document_generator import DocumentGenerator
    monkeypatch.setattr(dp, "OUTPUT_ROOT", tmp_path)
    (tmp_path / "psalm_87").mkdir()
    (tmp_path / "psalm_87" / "psalm_087_writer_calls.json").write_text(json.dumps({"model": "glm-5.4"}),
                                                                       encoding="utf-8")
    gen = DocumentGenerator.__new__(DocumentGenerator)
    gen.psalm_num = 87
    note = gen.appendix_note()
    assert "GLM-5.4" in note and "Gemini 4 Carbon" in note and "Claude" not in note


def test_the_verse_helper_looks_for_flat_sentences_in_the_liturgy_and_notes_scaled_to_the_psalm():
    """S421, the author: the verse helper should look for flat sentences in the liturgy and the verse
    notes too. At least three; one per four verses on a long psalm."""
    assert [wh.missed_chances_cap(n) for n in (7, 12, 16, 53)] == [3, 3, 4, 13]
    p87 = wh.verse_helper_prompt(87, "1. א", "### INTRODUCTION ESSAY\n\nE.", REST, "brief", 7)
    p89 = wh.verse_helper_prompt(89, "1. א", "### INTRODUCTION ESSAY\n\nE.", REST, "brief", 53)
    assert "In the liturgical section and in the verse notes, name at most three places" in p87
    assert "name at most 13 places where a sentence falls flat" in p89
    assert "{" not in p87.split("# Psalm 87")[0]
    assert "in the liturgical section or a verse note" in wh.verse_edit_request("n")


# ---------------------------------------------------------------------------------- Session 422
def test_the_live_texts_are_the_s421_texts_plus_exactly_the_s422_edits():
    for live, base, edits in ((wh.ESSAY_HELPER_PROMPT, wh.ESSAY_HELPER_PROMPT_S421, wh.S422_ESSAY_HELPER_EDITS),
                              (wh.ESSAY_EDIT_REQUEST, wh.ESSAY_EDIT_REQUEST_S421, wh.S422_ESSAY_EDIT_EDITS),
                              (wh.VERSE_HELPER_PROMPT, wh.VERSE_HELPER_PROMPT_S421,
                               wh.S422_VERSE_HELPER_EDITS + wh.S423_VERSE_HELPER_EDITS),
                              (wh.VERSE_EDIT_REQUEST, wh.VERSE_EDIT_REQUEST_S421,
                               wh.S422_VERSE_EDIT_EDITS + wh.S423_VERSE_EDIT_EDITS)):
        rebuilt = base
        for old, new in edits:
            assert rebuilt.count(old) == 1
            rebuilt = rebuilt.replace(old, new)
        assert live == rebuilt
    # the author's points, in the texts
    for t in (wh.ESSAY_HELPER_PROMPT, wh.VERSE_HELPER_PROMPT):
        assert '"quietly"' in t and "{sounds}" in t and "Say each one's Hebrew aloud" in t
    assert "## 5. Where it turns" in wh.ESSAY_HELPER_PROMPT and "in six parts" in wh.ESSAY_HELPER_PROMPT
    assert "about three sections" not in wh.ESSAY_EDIT_REQUEST and "The number does not matter" in wh.ESSAY_EDIT_REQUEST
    for t in (wh.ESSAY_EDIT_REQUEST, wh.VERSE_EDIT_REQUEST):
        assert "Cut every claim about sound the helper did not hear." in t


def test_the_glm_draft_has_no_headings_and_gets_the_sound_rule():
    instr = fw.essay_instructions(76, "### 76:2 — Rashi\nx\n")
    out = wh.glm_essay_instructions(instr)
    assert "At most three section headings" not in out and "No section headings in this draft" in out
    assert wh.SOUND_RULE in out and "tsiy-YŌN and ʿel-YŌN" in out
    v = wh.glm_verse_instructions(fw.verse_instructions(7))
    assert "a listener would hear unprompted" in v


def test_the_glm_verse_echo_targets_count_the_notes_alone():
    prod = fw.verse_instructions(17)
    v = wh.glm_verse_instructions(prod)
    assert "counting what the essay already used" in prod and "ACROSS THE WHOLE GUIDE" in prod  # production unchanged
    assert "counting what the essay already used" not in v and "ACROSS THE WHOLE GUIDE" not in v
    assert "In the verse notes alone" in v and "is the notes' other material, not an echo" in v
    assert "for this psalm's 17 verses, at least 3" in v and "about 9 to 26 in all" in v  # the numbers themselves stay


def test_the_verse_helper_and_edit_keep_the_echoes():
    assert "Never suggest cutting one." in wh.VERSE_HELPER_PROMPT and "The echoes." in wh.VERSE_HELPER_PROMPT
    assert "The echoes." not in wh.ESSAY_HELPER_PROMPT  # the essay helper is unchanged
    assert "- **Echoes.** Keep every echo" in wh.VERSE_EDIT_REQUEST and "Never cut one." in wh.VERSE_EDIT_REQUEST
    assert wh.VERSE_EDIT_REQUEST.index("**Echoes.**") < wh.VERSE_EDIT_REQUEST.index("**Length and tone.**")


def test_the_quiet_and_sound_checks_catch_the_ps87_cases():
    text = ("Psalm 87 borrows the scene and quietly brings the labor to term. A quiet interpretation follows.\n"
            "The heading's name nearly rhymes with the line's last word. אֹהֵב and יַעֲקֹב share their final letter. "
            "The line is built as a sound mirror. The gates are where elders sat.")
    quiet = wh.tic_rows(text)
    assert len(quiet) == 2 and '"quietly"' in quiet[0]
    sounds = wh.sound_list(text)
    assert "nearly rhymes" in sounds and "share their final letter" in sounds and "sound mirror" in sounds
    assert "elders" not in sounds
    assert wh.sound_list("Nothing here.") == "- (none)"
    p = wh.essay_helper_prompt(87, "1. x", "### INTRODUCTION ESSAY\n\n" + text, "brief")
    assert '"quietly", in:' in p and '"rhymes", in:' in p and "{sounds}" not in p and "{hits}" not in p


def test_greek_without_its_roman_letters_goes_to_the_edit_turn():
    ok = 'reading verse 7 as ἀρχόντων (*archontōn*), "of princes."'
    bad = 'reading verse 5 as Μήτηρ Σιὼν ἐρεῖ ἄνθρωπος — "a person shall say, Zion is my mother."'
    assert wh.greek_without_roman(ok) == []
    assert wh.greek_without_roman(bad) == ["Μήτηρ Σιὼν ἐρεῖ ἄνθρωπος"]
    assert wh.essay_edit_request("notes", ok) == wh.ESSAY_EDIT_REQUEST + "notes\n"
    req = wh.verse_edit_request("notes", ok + " " + bad)
    assert req.endswith("- Μήτηρ Σιὼν ἐρεῖ ἄνθρωπος\n") and "σάρξ (*sarx*)" in req
