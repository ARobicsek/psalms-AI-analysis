"""Session 420, round 2: Carbon as a cold-reading HELPER (not a critic), and section titles.

The author's read of round 1 (three cold CRITICS, GLM-5.4 / Opus 5.5 / Carbon, each with GLM editing from its
notes; that script was deleted at the author's request, its outputs stay in critic-*/): all three edited essays were worse. The Opus and GLM
critiques were "overly pedantic and detail oriented" without "great taste"; Carbon's read was good,
but the edit came out "too long, too careful (e.g. 'But two clarifications will keep the argument
honest.'), kind of losing the thread". They asked for:
  - the essay divided into sections with brief titles;
  - Carbon only, framed as a helper: call out LLM tics (superlatives above all) and attempted mic
    drops; help the essay read easily for an educated lay person (who DOES read Hebrew), not make it
    bulletproof for a journal editor; flow and the arc of the argument, no minutiae; reading cold
    as a thoughtful lay person asking: what is this psalm about? what makes it interesting? what
    have I never seen in it before?
Both edit turns hold the length near the draft's and forbid caveats / defensive framing, which
round 1's edits had added.

Arms:
  sections  GLM's edit turn asks only for section titles (+ length and tone); no helper notes.
  helper    Carbon's helper notes, then GLM's edit turn from them, with section titles.
  helper3   round 3: helper + the instruction-echo check + "missed chances" (at most three flat big sentences).
Each then goes through the production fact check + GLM's revision (run_finish).

Usage:  python archive/psalm_81_S420_cold_critic/run_helper_arm.py helper [notes|edit|finish|all]
Writes: archive/psalm_81_S420_cold_critic/<arm>/
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
S419 = ROOT / "archive" / "psalm_81_S419_essay_ab"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(S419))
from dotenv import load_dotenv  # noqa: E402

load_dotenv(ROOT / ".env")

from src.agents import forest_writer as fw  # noqa: E402
from src.agents.master_editor import MasterEditor  # noqa: E402
from src.data_sources.tanakh_database import TanakhDatabase  # noqa: E402
from src.utils.cost_tracker import CostTracker  # noqa: E402
from src.utils.logger import get_logger  # noqa: E402
from src.utils.superlatives import find_candidates, find_reception_claims  # noqa: E402

import glm_client  # noqa: E402  (S419)

PSALM = 81
GLM_ARM = S419 / "glm-5.4-long"   # S419's GLM essay: the draft every arm edits, and its conversation

HELPER_MODEL = "gemini-4-carbon"

HELPER_PROMPT = """You are helping a writer make a good essay better. The essay introduces Psalm {psalm} in a study guide. Its readers are educated lay people: thoughtful adults who read Hebrew, and who come to the psalm with simple, serious questions. What is this psalm about? What makes it interesting? What have I never seen in it before? They are not scholars and they are not reviewing the essay for a journal. They want to read it with pleasure and come away seeing the psalm freshly.

Read the essay cold, as such a reader, with nothing in front of you but the psalm and the essay. The writer has sources you do not see. Do not check facts, and do not ask for more evidence, more caveats or answers to objections: making the essay bulletproof is not the goal. Making it a pleasure to read, easy to follow and memorable is.

Read the whole essay through once. Then write short notes, no more than about 1,000 words in all, in four parts.

## 1. What I came away with

Answer the reader's three questions as the essay left you. What is the psalm about? What makes it interesting? What had you never seen in it before? Say which of the essay's ideas stuck and which slipped past. If an answer is muddy, say where the essay lost you.

## 2. The thread

Does the argument carry you from the start to the end? Name the places where the thread slackens or breaks: a paragraph whose point you cannot see, a step that needs one more sentence, a detour, a passage that would serve better in the verse notes (they follow the essay). Help with the flow and with the arc of the argument. Leave out small points of detail; a reader would pass over them anyway.

## 3. Tics

Mark the habits of machine-written prose, quoting each one:
- superlatives and ranking claims ("few psalms ...", "the strangest ...") and absolutes used for emphasis;
- attempted mic drops: the aphoristic one-liner that ends a paragraph, or the essay, with a flourish. Most of them do not land.

A code check flagged these phrases:

{hits}

Find the others. A superlative is often a place where the writer reached for a ranking instead of working out what is actually striking. For each one, suggest what a stronger writer would do: the specific thing the reader should see. Do not write the replacement sentence yourself.

## 4. Keep

The lines and passages that work best and should survive the edit.

Be candid, brief and specific. Write in plain English.

# Psalm {psalm}

{psalm_text}

# The essay

{essay}
"""

SECTIONS = ("**Sections.** Divide the essay into about three sections, each under a brief title of a few words, "
            "written as `#### Title`. The titles mark the steps of your argument, not runs of verses.")
LENGTH_TONE = ("**Length and tone.** Keep the essay at about its present length (roughly 2,000–2,400 words of "
               "English): pay for anything you add by cutting elsewhere. Do not add caveats, disclaimers, answers "
               "to imagined objections or remarks about your own argument (\"to keep the argument honest\", "
               "\"I will argue\"): the reader wants the psalm, not the essay's defence.")
KEEP = ("Keep your argument, your voice{keep_lines} and the Hebrew of every quotation you keep. Add no new topics.")
STYLE = "You are an engaging teacher with an elegant, clear style: a reader should take in each sentence at one reading."
RETURN = "Return the whole essay in the same format: `### INTRODUCTION ESSAY`, then the essay."

HELPER_BULLETS = [
    "**The thread.** Where the helper lost the thread, mend it: one more sentence where a step is missing; a cut "
    "or a move where a passage is a detour (the verse notes come next, and material that is good but not needed "
    "for the argument will find a place there).",
    "**Tics.** For every superlative, absolute or mic drop the helper marks, ask what a stronger writer would do: "
    "say the specific thing that makes the moment striking, or cut it. Never soften one into a hedge. End "
    "paragraphs on substance, not on a flourish.",
]


def edit_request(arm: str, notes: str = "") -> str:
    if arm == "sections":
        head = "Before the verse notes, one editing pass on your essay."
        bullets = [SECTIONS, LENGTH_TONE, KEEP.format(keep_lines=", your best lines,")]
        tail = ""
    else:
        head = ("Before the verse notes, one editing pass on your essay. A helper read it cold, as one of the "
                "guide's readers would: an educated lay person who reads Hebrew and comes asking what the psalm is "
                "about, what makes it interesting, and what they have never seen in it before. Their notes are "
                "below. Use them to make the essay a pleasure to read and easy to follow.")
        extra = [ECHO_BULLET, MISSED_BULLET] if arm == "helper3" else []
        bullets = [SECTIONS] + HELPER_BULLETS + extra + [LENGTH_TONE,
                                                         KEEP.format(keep_lines=", the lines the helper says to keep,")]
        tail = f"\n\n## The helper's notes\n\n{notes.strip()}\n"
    return (head + "\n\n" + "\n".join(f"- {b}" for b in bullets) + f"\n\n{STYLE}\n\n{RETURN}" + tail)


# ------------------------------------------------------------------ shared (from round 1's script)
def sentence_at(text: str, start: int) -> str:
    """The sentence of `text` around offset `start` (for the code check's hit list)."""
    a = max(text.rfind(". ", 0, start), text.rfind("\n", 0, start))
    b = min([i for i in (text.find(". ", start), text.find("\n", start)) if i != -1] or [len(text)])
    return text[a + 1:b + 1].strip()


def hit_list(essay: str) -> str:
    rows, seen = [], set()
    for h in find_reception_claims(essay) + find_candidates(essay):
        if h.matched.lower() in seen:
            continue
        seen.add(h.matched.lower())
        line = essay.splitlines()[h.line_no - 1]
        rows.append(f'- "{h.matched}", in: "{sentence_at(line, h.col)}"')
    return "\n".join(rows) or "- (none)"


def psalm_text() -> str:
    ps = TanakhDatabase().get_psalm(PSALM)
    return "\n\n".join(f"{v.verse}. {v.hebrew}\n{v.english}" for v in ps.verses)


def glm_history() -> list:
    """S419's GLM essay conversation, rebuilt: the first user turn by production code (checked
    against the prompt S419 saved), then GLM's essay with its reasoning, unmodified."""
    import run_essay_arm as s419
    me = MasterEditor(main_model="glm-5.4", cost_tracker=CostTracker(), writer_mode="forest")
    me.include_targum = True
    prompt = s419.build_prompt(me)
    inputs = fw.extract_inputs_block(prompt)
    instr = fw.essay_instructions(PSALM, inputs)
    assert instr.count(s419.LENGTH_PROD) == 1, "the length line moved"
    instr = instr.replace(s419.LENGTH_PROD, s419.LENGTH_LONG)
    saved = (GLM_ARM / "sent_prompt_essay_call.txt").read_text(encoding="utf-8")
    if inputs + instr != saved:
        raise SystemExit("the rebuilt essay prompt differs from the one S419 sent; not continuing that conversation")
    turn1 = "".join(b["text"] for b in fw.first_turn(inputs, instr))
    assert turn1 == saved
    draft = (GLM_ARM / "essay_draft.md").read_text(encoding="utf-8")
    thinking = (GLM_ARM / "thinking.md").read_text(encoding="utf-8")
    assert thinking.startswith("## Essay call\n\n") and "\n## " not in thinking[3:], "thinking.md shape changed"
    thinking = thinking[len("## Essay call\n\n"):]
    return [{"role": "user", "content": turn1},
            {"role": "assistant", "content": draft, "reasoning_content": thinking}]


def run_finish(name: str, d: Path) -> dict:
    """S419 finish_arm's steps, on this folder's essay: production fact check (defaults, flex) on
    the essay set as a guide's Introduction, then GLM-5.4's own revision (GLMRevision)."""
    import finish_arm as fa
    logger = get_logger(f"cold_critic_finish_{name}")
    tracker = CostTracker()
    guide = fa.as_guide((d / "essay_final.md").read_text(encoding="utf-8"))
    (d / "guide_for_check.md").write_text(guide, encoding="utf-8")
    bundle = (ROOT / "output" / f"psalm_{PSALM}" / f"psalm_{PSALM:03d}_research_trimmed.md").read_text(encoding="utf-8")
    fc = fa.FactChecker(db_path=ROOT / "database" / "tanakh.db", logger=logger, cost_tracker=tracker)
    res = fc.check(guide, PSALM, bundle, thinking_out=d / "fact_check_thinking.txt")
    fa.write_outputs(res, PSALM, d)
    fc_cost = tracker.get_total_cost()
    meta = res.meta(PSALM)
    print(f"[fact check {name}] {len(res.records)} claims {meta['verdicts']}; ${fc_cost:.4f}", flush=True)
    rev = fa.GLMRevision(cost_tracker=tracker, logger=logger, model="glm-5.4")
    rr = rev.revise(PSALM, guide, res.records)
    rev_cost = tracker.get_total_cost() - fc_cost
    (d / "essay_revised.md").write_text(rr.revised_text, encoding="utf-8")
    (d / "writer_revision.json").write_text(json.dumps(rr.to_json(), ensure_ascii=False, indent=2), encoding="utf-8")
    (d / "writer_revision.md").write_text(fa.report_markdown(PSALM, rr, res.records), encoding="utf-8")
    if rr.thinking:
        (d / "writer_revision_thinking.txt").write_text(rr.thinking, encoding="utf-8")
    print(f"[revision {name}] {len(rr.applied)} paragraphs rewritten, {len(rr.handled)}/{len(rr.sent)} "
          f"claims handled; ${rev_cost:.4f}", flush=True)
    return {"claims": len(res.records), "verdicts": meta["verdicts"], "fact_check_cost_usd": round(fc_cost, 4),
            "revision_cost_usd": round(rev_cost, 4),
            "revision": {"sent": len(rr.sent), "handled": len(rr.handled), "applied": len(rr.applied),
                         "rejected": len(rr.rejected), "unlocated": len(rr.unlocated)},
            "tracker_total_usd": round(tracker.get_total_cost(), 4)}


# ------------------------------------------------------------------ round 3 (the author, after round 2:
# "MUCH improved"; two misses left: "First, the shape, once." (the essay instructions' own words, turned
# into a sentence) and a flat statement of the argument ("rebuilds the listener from someone who makes
# noise into someone who hears words into someone who receives food"). The author: catch the big
# awkward misses, not redline every sentence.)
ECHO_PATTERNS = [r"\b(?:the|its|poem's|psalm's) shape\b", r"\bfirst, the\b", r"\bthis essay (?:argues|will)\b"]


def essay_instructions_text() -> str:
    """The essay instructions GLM was given in S419 (the "long" arm), rebuilt by production code."""
    import run_essay_arm as s419
    me = MasterEditor(main_model="glm-5.4", cost_tracker=CostTracker(), writer_mode="forest")
    me.include_targum = True
    inputs = fw.extract_inputs_block(s419.build_prompt(me))
    return fw.essay_instructions(PSALM, inputs).replace(s419.LENGTH_PROD, s419.LENGTH_LONG)


def echo_list(essay: str, instructions: str) -> str:
    """$0: wording the essay shares with the writer's instructions (4-word runs), plus a few known
    stage-direction phrases. Listed for the helper, who never sees the instructions."""
    def words(t):
        return [(m.group().lower(), m.start()) for m in re.finditer(r"[A-Za-z']+", t)]
    iw = [w for w, _ in words(instructions)]
    grams = {tuple(iw[i:i + 4]) for i in range(len(iw) - 3)}
    rows, seen = [], set()
    for line in essay.splitlines():
        ew = words(line)
        spans = [(ew[i][1], " ".join(w for w, _ in ew[i:i + 4])) for i in range(len(ew) - 3)
                 if tuple(w for w, _ in ew[i:i + 4]) in grams]
        spans += [(m.start(), m.group()) for pat in ECHO_PATTERNS for m in re.finditer(pat, line, re.I)]
        for col, phrase in spans:
            sent = sentence_at(line, col)
            if sent not in seen:
                seen.add(sent)
                rows.append(f'- "{phrase}", in: "{sent}"')
    return "\n".join(rows) or "- (none)"


HELPER3_TICS_OLD = "Find the others. A superlative"
HELPER3_TICS_NEW = """Another check compared the essay with the writer's brief (the instructions the writer was given, which you have not seen) and found this shared wording:

{echoes}

Some of it is ordinary English and fine. Flag the ones that read like a stage direction carried over from the brief, and any signpost that announces a step of the essay instead of an idea ("First, the shape", "This essay argues"). A signpost that points the reader at something worth seeing ("Now count the hearing") is fine.

Find the other tics. A superlative"""
HELPER3_MISSED = """## 4. Missed chances

Name at most three places where an important sentence falls flat: where the essay states one of its big ideas (its argument, a turning point, its conclusion) in abstract or clumsy words, when the poem, or the essay itself elsewhere, offers sharper language or a stronger image. Only the big misses a reader would feel; do not mark every sentence that could be polished. For each, quote it and say what it could draw on. Do not write the sentence yourself.

## 5. Keep"""


def helper3_prompt(base: str, echoes: str) -> str:
    out = base
    for old, new in [(HELPER3_TICS_OLD, HELPER3_TICS_NEW.format(echoes=echoes)), ("## 4. Keep", HELPER3_MISSED),
                     ("in four parts.", "in five parts.")]:
        assert out.count(old) == 1, old
        out = out.replace(old, new)
    return out


MISSED_BULLET = ("**Missed chances.** Where the helper marks an important sentence that falls flat, rewrite it so it "
                 "carries the weight it should: plainly, in the concrete terms of the poem and of your strongest "
                 "material. Leave your other sentences alone.")
ECHO_BULLET = ("**The brief's words.** Where the helper flags wording carried over from your instructions, or a "
               "signpost that announces a step of the essay, say the thing itself in your own words, or cut it.")


def run_notes(d: Path, tracker: CostTracker) -> dict:
    essay = (GLM_ARM / "essay_draft.md").read_text(encoding="utf-8").strip()
    essay = re.sub(r"\A###\s*INTRODUCTION ESSAY\s*\n", "", essay).strip()
    prompt = HELPER_PROMPT.format(psalm=PSALM, psalm_text=psalm_text(), essay=essay, hits=hit_list(essay))
    if d.name == "helper3":
        prompt = helper3_prompt(prompt, echo_list(essay, essay_instructions_text()))
    (d / "helper_prompt.txt").write_text(prompt, encoding="utf-8")
    me = MasterEditor(main_model=HELPER_MODEL, cost_tracker=tracker, writer_mode="forest")
    me._forest_calls = []
    res = me._forest_gemini({"model": HELPER_MODEL, "max_tokens": 65536, "thinking_level": "high"},
                            [{"role": "user", "content": [{"type": "text", "text": prompt}]}], "helper")
    (d / "helper_notes.md").write_text(res["text"].strip() + "\n", encoding="utf-8")
    (d / "helper_thinking.md").write_text(res["thinking"] or "", encoding="utf-8")
    row = me._forest_calls[-1]
    print(f"[helper] {len(res['text'].split()):,} words; ${row['cost_usd']:.4f}", flush=True)
    return row


def run_edit(arm: str, d: Path, tracker: CostTracker) -> dict:
    notes = (d / "helper_notes.md").read_text(encoding="utf-8") if arm != "sections" else ""
    req = edit_request(arm, notes)
    (d / "edit_request.txt").write_text(req, encoding="utf-8")
    calls = []
    res = glm_client.call(glm_history() + [{"role": "user", "content": req}], tracker, calls, "essay_edit")
    problems = fw.check_essay(res["text"])
    if problems:
        raise SystemExit(f"the edit broke the essay format: {problems}")
    (d / "essay_edited_raw.md").write_text(res["text"], encoding="utf-8")
    (d / "essay_final.md").write_text(fw.essay_subheadings_level3(res["text"].strip()) + "\n", encoding="utf-8")
    (d / "edit_thinking.md").write_text(res["thinking"], encoding="utf-8")
    draft = (GLM_ARM / "essay_draft.md").read_text(encoding="utf-8")
    before, after = fw.essay_measures(draft), fw.essay_measures(res["text"])
    print(f"[edit {arm}] words {before['words']:,} -> {after['words']:,}; warnings {fw.essay_shape_warnings(res['text'])}",
          flush=True)
    return {**calls[-1], "before": before, "after": after, "shape_warnings": fw.essay_shape_warnings(res["text"]),
            "hits_before": len(find_candidates(draft)), "hits_after": len(find_candidates(res["text"]))}


def main(arm: str, stage: str = "all"):
    if arm not in ("sections", "helper", "helper3"):
        raise SystemExit("arm must be 'sections', 'helper' or 'helper3'")
    d = HERE / arm
    d.mkdir(parents=True, exist_ok=True)
    get_logger(f"helper_{arm}")
    res_file = d / "result.json"
    res = json.loads(res_file.read_text(encoding="utf-8")) if res_file.exists() else {"arm": arm}
    tracker = CostTracker()
    if arm != "sections" and stage in ("notes", "all"):
        res["helper_call"] = run_notes(d, tracker)
    if stage in ("edit", "all"):
        res["edit_call"] = run_edit(arm, d, tracker)
    if stage in ("finish", "all"):
        res["finish"] = run_finish(arm, d)
    res["total_cost_usd"] = round(sum(res[k]["cost_usd"] for k in ("helper_call", "edit_call") if k in res)
                                  + (res["finish"]["tracker_total_usd"] if "finish" in res else 0), 4)
    res_file.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"TOTAL so far ${res['total_cost_usd']:.4f}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
