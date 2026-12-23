"""S423: Carbon's verse read + GLM's verse edit again, on the rerun's verse DRAFT (before the earlier Carbon edit),
with the S423 helper/edit texts that keep echoes (writer_helper.S423_VERSE_HELPER_EDITS / S423_VERSE_EDIT_EDITS).

The conversation is rebuilt from saved files exactly as MasterEditor._call_forest_writer built it, and checked
against the saved first-turn hash. Writes into archive/psalm_90_S423_run/echo_keep/ only; production untouched.
Run from the repo root: python archive/psalm_90_S423_run/echo_keep_rerun.py
"""
import hashlib
import json
import logging
import sys
from pathlib import Path

sys.path.insert(0, ".")
from dotenv import load_dotenv  # noqa: E402

load_dotenv()
from src.agents import forest_writer as fw  # noqa: E402
from src.agents import writer_helper as wh  # noqa: E402
from src.agents.master_editor import MasterEditor  # noqa: E402
from src.utils import glm_client  # noqa: E402
from src.utils.cost_tracker import CostTracker  # noqa: E402

PS, O = 90, Path("output/psalm_90")
OUT = Path("archive/psalm_90_S423_run/echo_keep")
OUT.mkdir(parents=True, exist_ok=True)
SEP = "\n\n=== CALL 2: NEXT USER TURN (after the essay) ===\n\n"

# --- the turns, as the rerun sent them
sent = Path(f"output/debug/master_writer_v4_forest_prompt_psalm_{PS}.txt").read_text(encoding="utf-8")
head, verse_instr = sent.split(SEP)
essay_instr = wh.glm_essay_instructions(fw.essay_instructions(PS, head))
assert head.endswith(essay_instr), "could not split the sent prompt"
inputs = head[: -len(essay_instr)]
assert wh.glm_essay_instructions(fw.essay_instructions(PS, inputs)) == essay_instr
assert verse_instr == wh.glm_verse_instructions(fw.verse_instructions(17)), "verse instructions changed"
turn1 = fw.first_turn(inputs, essay_instr)
call = json.loads((O / f"psalm_{PS:03d}_forest_essay_call.json").read_text(encoding="utf-8"))
assert hashlib.sha256(json.dumps(turn1, ensure_ascii=False).encode("utf-8")).hexdigest() == call["turn1_sha256"]

edited = call["result"]
draft_text = (O / f"psalm_{PS:03d}_essay_draft_before_edit.md").read_text(encoding="utf-8")
essay_notes = (O / f"psalm_{PS:03d}_essay_helper_notes.md").read_text(encoding="utf-8").strip()
essay_edit_req = wh.essay_edit_request(essay_notes, draft_text)
rest_draft = (O / f"psalm_{PS:03d}_verses_draft_before_edit.md").read_text(encoding="utf-8")
vthink = (O / f"psalm_{PS:03d}_master_writer_v4_forest_verses_thinking.txt").read_text(encoding="utf-8")
rest_reasoning = vthink.split("\n\nEditing pass:\n\n")[0]

history = [{"role": "user", "content": turn1},
           {"role": "assistant", "content": {"text": draft_text, "reasoning": edited["draft_thinking"]}},
           {"role": "user", "content": [{"type": "text", "text": essay_edit_req}]},
           {"role": "assistant", "content": edited["content"]},
           {"role": "user", "content": [{"type": "text", "text": verse_instr}]},
           {"role": "assistant", "content": {"text": rest_draft, "reasoning": rest_reasoning}}]

if "--check" in sys.argv:
    print("rebuilt and verified: turn1 hash matches;", len(history), "turns;",
          f"verse draft {len(rest_draft):,} chars, its reasoning {len(rest_reasoning):,}")
    sys.exit(0)

# --- an editor object just for its call methods (no pipeline state)
me = object.__new__(MasterEditor)
me.logger = logging.getLogger("echo_keep")
logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s", datefmt="%H:%M:%S")
me.cost_tracker = CostTracker()
me._forest_calls = []

verses = list(range(1, 18))
notes = me._helper_notes(
    "verses_helper", wh.verse_helper_prompt(PS, wh.psalm_text(PS), edited["text"], rest_draft,
                                            essay_instr + "\n\n" + verse_instr, len(verses)),
    OUT, f"psalm_{PS:03d}")
edit_turn = {"role": "user", "content": [{"type": "text", "text": wh.verse_edit_request(notes, rest_draft)}]}
res = me._forest_glm({"model": "glm-5.4", "max_tokens": glm_client.MAX_TOKENS}, history + [edit_turn], "verses_edit")

problems = [p for p in fw.check_structure(res["text"], verses) if p not in fw.check_structure(rest_draft, verses)]
(OUT / f"psalm_{PS:03d}_verses_edited.md").write_text(res["text"], encoding="utf-8")
(OUT / f"psalm_{PS:03d}_verses_edit_thinking.txt").write_text(res["thinking"] or "", encoding="utf-8")
(OUT / "calls.json").write_text(json.dumps({"calls": me._forest_calls, "new_structure_problems": problems,
                                            "total_cost_usd": round(sum(c["cost_usd"] for c in me._forest_calls), 4)},
                                           indent=2), encoding="utf-8")
print("new structure problems:", problems)
print("total $", round(sum(c["cost_usd"] for c in me._forest_calls), 4))
