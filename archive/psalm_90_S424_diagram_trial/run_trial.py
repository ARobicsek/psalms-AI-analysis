"""FROZEN RECORD: the writer no longer places diagrams (see src/agents/diagram_placer.py); to run this again, apply
archive/verse_diagrams_prototype/diagrams_inside_the_writer.patch in a scratch copy.

S424: does GLM-5.4 write usable diagrams? Ps 90's saved essay turns, then the verse draft, Carbon's read and the
verse edit under the S424 instructions, then the production extract + DOCX + PDF. Writes only into this folder.
python archive/psalm_90_S424_diagram_trial/run_trial.py [RUN_NAME] [--check]"""
import json
import logging
import sys
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path

sys.path.insert(0, ".")
from dotenv import load_dotenv  # noqa: E402

load_dotenv()
from src.agents import forest_writer as fw, writer_helper as wh  # noqa: E402
from src.agents.master_editor import MasterEditor  # noqa: E402
from src.utils import glm_client, verse_diagrams as vd  # noqa: E402
from src.utils.cost_tracker import CostTracker  # noqa: E402

PS, O, OUT = 90, Path("output/psalm_90"), Path(__file__).resolve().parent / (
    next((a for a in sys.argv[1:] if not a.startswith("-")), ""))    # a run name = its own subfolder
OUT.mkdir(exist_ok=True)
stem = f"psalm_{PS:03d}"
sent = Path(f"output/debug/master_writer_v4_forest_prompt_psalm_{PS}.txt").read_text(encoding="utf-8")
head = sent.split("\n\n=== CALL 2: NEXT USER TURN (after the essay) ===\n\n")[0]
opening = wh.glm_essay_instructions(fw.essay_instructions(PS, head))[:200]
assert head.count(opening) == 1
inputs = head[:head.index(opening)]
essay_instr = wh.glm_essay_instructions(fw.essay_instructions(PS, inputs))
verses = list(range(1, 18))
verse_instr = wh.glm_verse_instructions(fw.verse_instructions(len(verses)))
assert "```diagram" in essay_instr and "DIAGRAMS IN THE NOTES" in verse_instr
edited = json.loads((O / f"{stem}_forest_essay_call.json").read_text(encoding="utf-8"))["result"]
draft = (O / f"{stem}_essay_draft_before_edit.md").read_text(encoding="utf-8")
notes = (O / f"{stem}_essay_helper_notes.md").read_text(encoding="utf-8").strip()


def user(t):
    return {"role": "user", "content": [{"type": "text", "text": t}]}


history = [{"role": "user", "content": fw.first_turn(inputs, essay_instr)},
           {"role": "assistant", "content": {"text": draft, "reasoning": edited["draft_thinking"]}},
           user(wh.essay_edit_request(notes, draft)), {"role": "assistant", "content": edited["content"]},
           user(verse_instr)]
print("inputs", len(inputs), "chars; essay instructions", len(essay_instr), "; verse", len(verse_instr))
if "--check" in sys.argv:
    sys.exit(0)

me = object.__new__(MasterEditor)
me.logger = logging.getLogger("trial")
logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s", datefmt="%H:%M:%S")
me.cost_tracker, me._forest_calls = CostTracker(), []
glm = {"model": "glm-5.4", "max_tokens": glm_client.MAX_TOKENS}

if "--edit-only" in sys.argv:          # the saved draft and Carbon's notes; only GLM's editing turn is paid
    SRC, OUT = OUT, OUT.parent / (OUT.name + "_edit3")
    OUT.mkdir(exist_ok=True)
    text = (SRC / f"{stem}_verses_draft_before_edit.md").read_text(encoding="utf-8")
    rest = {"text": text, "content": {"text": text, "reasoning": (SRC / f"{stem}_verses_thinking.txt").read_text(encoding="utf-8")}}
    read = (SRC / f"{stem}_verses_helper_notes.md").read_text(encoding="utf-8").strip()
else:
    rest = me._forest_glm(glm, history, "verses")
    (OUT / f"{stem}_verses_draft_before_edit.md").write_text(rest["text"], encoding="utf-8")
    (OUT / f"{stem}_verses_thinking.txt").write_text(rest["thinking"] or "", encoding="utf-8")
    read = me._helper_notes("verses_helper", wh.verse_helper_prompt(
        PS, wh.psalm_text(PS), edited["text"], rest["text"], essay_instr + "\n\n" + verse_instr, len(verses)), OUT, stem)
history += [{"role": "assistant", "content": rest["content"]}, user(wh.verse_edit_request(read, rest["text"]) + vd.fix_note(rest["text"], PS)
                                                                            + vd.offer_note(rest["text"], PS))]
res = me._forest_glm(glm, history, "verses_edit")
(OUT / f"{stem}_verses_edited_raw.md").write_text(res["text"], encoding="utf-8")
(OUT / f"{stem}_verses_edit_thinking.txt").write_text(res["thinking"] or "", encoding="utf-8")
me._diagrams_kept("verse edit", rest["text"], res["text"])
full, figs, log = vd.extract(fw.assemble(edited["text"], res["text"]), PS)
(OUT / f"{stem}_full.md").write_text(full, encoding="utf-8")
vd.save(figs, OUT, PS)
print("structure:", fw.check_structure(res["text"], verses))
print("diagrams: draft", vd.count_blocks(rest["text"]), "| edited", vd.count_blocks(res["text"]), "| used", len(figs))
print("\n".join(log))
cost = round(sum(c["cost_usd"] for c in me._forest_calls), 4)
(OUT / "calls.json").write_text(json.dumps({"calls": me._forest_calls, "total_cost_usd": cost}, indent=2), encoding="utf-8")
print("total $", cost)
