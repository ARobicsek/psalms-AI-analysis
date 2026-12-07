"""Session 421: the S420 recipe (`helper3`) on Psalm 89: GLM-5.4 essay, Gemini 4 Carbon helper notes,
GLM edit turn in the same conversation, production fact check + GLM's own revision.

The S419 (run_essay_arm.py, finish_arm.py) and S420 (run_helper_arm.py) scripts set PSALM = 81 as module
globals, read at call time. This driver imports them, points those globals at Ps 89 and at this folder, and
reuses their code unchanged, so the S420 check still holds: the edit turn continues the essay conversation only
if the rebuilt essay prompt is byte-identical to the one the essay call sent.

Stages:
  essay   GLM-5.4 essay call (production essay prompt, length line 2,200-2,600; no production edit turn: the
          helper's edit is the only edit, as in S420) -> glm-essay/
  helper  S420 helper3: Carbon notes, GLM edit, fact check + GLM revision -> helper3/
Usage:  python archive/psalm_89_S421_glm_helper/run_glm_helper.py essay|helper|all
Nothing under output/psalm_89/ is written (checked: mtimes before and after).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
S419 = ROOT / "archive" / "psalm_81_S419_essay_ab"
S420 = ROOT / "archive" / "psalm_81_S420_cold_critic"
sys.path[:0] = [str(ROOT), str(S419), str(S420)]
from dotenv import load_dotenv  # noqa: E402

load_dotenv(ROOT / ".env")

import finish_arm as fa  # noqa: E402
import glm_client  # noqa: E402
import run_essay_arm as s419  # noqa: E402
import run_helper_arm as s420  # noqa: E402
from src.agents import forest_writer as fw  # noqa: E402
from src.agents.master_editor import MasterEditor  # noqa: E402
from src.utils.cost_tracker import CostTracker  # noqa: E402
from src.utils.logger import get_logger  # noqa: E402

PSALM = 89
ESSAY_DIR = HERE / "glm-essay"
SRC = ROOT / "output" / f"psalm_{PSALM}"

s419.PSALM, s419.SRC, s419.HERE = PSALM, SRC, HERE
fa.PSALM, fa.HERE = PSALM, S419          # fa.HERE stays S419: GLMRevision imports glm_client from there
s420.PSALM, s420.HERE, s420.GLM_ARM = PSALM, HERE, ESSAY_DIR


def mtimes():
    return {p.name: p.stat().st_mtime for p in SRC.rglob("*") if p.is_file()}


def run_essay():
    ESSAY_DIR.mkdir(parents=True, exist_ok=True)
    get_logger("s421_glm_essay")
    tracker = CostTracker()
    me = MasterEditor(main_model="glm-5.4", cost_tracker=tracker, writer_mode="forest")
    me.include_targum = True
    prompt = s419.build_prompt(me)
    inputs = fw.extract_inputs_block(prompt)
    instr = fw.essay_instructions(PSALM, inputs)
    assert instr.count(s419.LENGTH_PROD) == 1, "the length line moved"
    instr = instr.replace(s419.LENGTH_PROD, s419.LENGTH_LONG)
    turn1 = "".join(b["text"] for b in fw.first_turn(inputs, instr))
    (ESSAY_DIR / "sent_prompt_essay_call.txt").write_text(inputs + instr, encoding="utf-8")
    assert turn1 == inputs + instr, "first_turn is no longer inputs + instructions"
    print(f"inputs {len(inputs):,} chars, essay instructions {len(instr):,}", flush=True)
    calls = []
    essay = glm_client.call([{"role": "user", "content": turn1}], tracker, calls, "essay")
    draft = essay["text"]
    (ESSAY_DIR / "essay_draft.md").write_text(draft, encoding="utf-8")
    (ESSAY_DIR / "essay_final.md").write_text(fw.essay_subheadings_level3(draft.strip()) + "\n", encoding="utf-8")
    (ESSAY_DIR / "thinking.md").write_text(f"## Essay call\n\n{essay['thinking']}", encoding="utf-8")
    result = {"model": "glm-5.4", "draft": fw.essay_measures(draft), "draft_problems": fw.check_essay(draft),
              "draft_shape_warnings": fw.essay_shape_warnings(draft),
              "production_edit_would_fire": fw.essay_edit_request(draft) is not None,
              "calls": calls, "total_cost_usd": round(sum(c["cost_usd"] for c in calls), 4)}
    (ESSAY_DIR / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "calls"}, indent=2, ensure_ascii=False))
    if result["draft_problems"]:
        raise SystemExit(f"the draft breaks the essay format: {result['draft_problems']}")


def main(stage: str = "all"):
    before = mtimes()
    if stage in ("essay", "all"):
        run_essay()
    if stage in ("helper", "all"):
        s420.main("helper3", "all")
    changed = [n for n, t in mtimes().items() if before.get(n) != t]
    print("output/psalm_89 untouched" if not changed else f"WARNING: output/psalm_89 changed: {changed}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
