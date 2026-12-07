"""Session 421: can Gemini 4 Carbon (the GLM writer's cold-reading helper) think less?

The author: "can we get carbon to think less to reduce cost and time?" On Ps 87 each helper read at thinking
"high" spent 34-37K thinking tokens (~$0.80, 6-8 minutes). This re-sends the SAME two saved Ps 87 prompts
(the essay read and the liturgy + verse read, from the GLM run in output/_glm_ps87_S421/) at thinking "medium"
and "low", through the production call (MasterEditor._forest_gemini), and saves the notes beside the "high"
ones for comparison.

Usage:  python archive/psalm_87_S421_glm_run/helper_thinking_ab.py
Writes: archive/psalm_87_S421_glm_run/helper_ab/<label>_<level>.md + result.json
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RUN = ROOT / "output" / "_glm_ps87_S421" / "psalm_87"
sys.path.insert(0, str(ROOT))
from dotenv import load_dotenv  # noqa: E402

load_dotenv(ROOT / ".env")

from src.agents import writer_helper as wh  # noqa: E402
from src.agents.master_editor import MasterEditor  # noqa: E402
from src.utils.cost_tracker import CostTracker  # noqa: E402
from src.utils.logger import get_logger  # noqa: E402


def main():
    out = HERE / "helper_ab"
    out.mkdir(parents=True, exist_ok=True)
    get_logger("helper_thinking_ab")
    me = MasterEditor(main_model=wh.HELPER_MODEL, cost_tracker=CostTracker())
    me._forest_calls = []
    rows = []
    for label in ("essay_helper", "verses_helper"):
        prompt = (RUN / f"psalm_087_{label}_prompt.txt").read_text(encoding="utf-8")
        shutil.copyfile(RUN / f"psalm_087_{label}_notes.md", out / f"{label}_high.md")
        for level in ("medium", "low"):
            base = {"model": wh.HELPER_MODEL, "max_tokens": wh.HELPER_MAX_TOKENS, "thinking_level": level}
            res = me._forest_gemini(base, [{"role": "user", "content": [{"type": "text", "text": prompt}]}],
                                    f"{label}_{level}")
            (out / f"{label}_{level}.md").write_text(res["text"].strip() + "\n", encoding="utf-8")
            row = dict(me._forest_calls[-1], words=len(res["text"].split()))
            rows.append(row)
            print(f"{label} {level}: {row['words']:,} words, {row['usage']['output']:,} out, "
                  f"${row['cost_usd']:.4f}, {row['seconds']}s", flush=True)
    (out / "result.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
