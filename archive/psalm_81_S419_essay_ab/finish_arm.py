"""Session 419: fact check + the writer's own revision on one arm's edited Ps 81 essay.

Production stages, production settings: FactChecker() with its defaults (gpt-6-sol local stage,
gpt-6-luna web gather, gpt-6-sol judge, OpenAI flex), on the essay set as a guide's Introduction,
with Ps 81's research_trimmed.md as the bundle (the pipeline's choice). Then WriterRevision with
the ARM'S OWN model, as production gives a Gemini writer its own revision. WriterRevision has no
GPT path, so the Sol arm gets one here: the same SYSTEM + user turn through the Responses API at
reasoning effort "high" (= REVISION_EFFORT).

Caveat for the Sol arm: the fact checker runs on GPT-6 Sol, so it shares a model family with
that writer (the checker was put on another vendor so it would not share the writer's memory).

Usage:  python archive/psalm_81_S419_essay_ab/finish_arm.py gemini-4-carbon
"""
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from dotenv import load_dotenv  # noqa: E402

load_dotenv(ROOT / ".env")

from src.agents.fact_checker import FactChecker, write_outputs  # noqa: E402
from src.agents.writer_revision import (SYSTEM, REVISION_EFFORT, REVISION_MAX_TOKENS,  # noqa: E402
                                        WriterRevision, report_markdown)
from src.utils.cost_tracker import CostTracker  # noqa: E402
from src.utils.logger import get_logger  # noqa: E402

PSALM = 81
HERE = Path(__file__).resolve().parent


class ResponsesRevision(WriterRevision):
    """WriterRevision._call for an OpenAI model (Responses API)."""

    def _call(self, user):
        from openai import OpenAI

        from src.utils.openai_usage import split_input_tokens, split_output_tokens
        client = OpenAI(timeout=1800, max_retries=2)
        t0 = time.time()
        r = client.responses.create(model=self.model, instructions=SYSTEM, input=user,
                                    reasoning={"effort": REVISION_EFFORT, "summary": "auto"},
                                    max_output_tokens=REVISION_MAX_TOKENS)
        fresh, cached, write = split_input_tokens(r.usage)
        non_think, reasoning = split_output_tokens(r.usage)
        self.cost_tracker.add_usage(model=self.model, input_tokens=fresh, output_tokens=non_think,
                                    thinking_tokens=reasoning, cache_read_tokens=cached,
                                    cache_write_tokens=write)
        if r.status != "completed" or not (r.output_text or "").strip():
            raise RuntimeError(f"status={r.status}, details={getattr(r, 'incomplete_details', None)}")
        thinking = "\n\n".join(s.text for it in r.output if it.type == "reasoning" for s in (it.summary or []))
        u = {"input": fresh, "output": non_think + reasoning, "cache_read": cached, "cache_write": write}
        return r.output_text, thinking, u, time.time() - t0


class GLMRevision(WriterRevision):
    """WriterRevision._call for GLM-5.4 (Z.ai chat completions; glm_client.py)."""

    def _call(self, user):
        sys.path.insert(0, str(HERE))
        import glm_client
        calls = []
        r = glm_client.call([{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}],
                            self.cost_tracker, calls, "revision", max_tokens=REVISION_MAX_TOKENS)
        u = calls[-1]["usage"]
        return r["text"], r["thinking"], {"input": u["input"], "output": u["output"],
                                          "cache_read": u["cache_read"], "cache_write": 0}, calls[-1]["seconds"]


def as_guide(essay: str) -> str:
    body = re.sub(r"(?m)\A\s*#{1,4}\s*INTRODUCTION ESSAY\s*\n", "", essay.strip())
    return f"# Commentary on Psalm {PSALM}\n\n## Introduction\n\n{body}\n"


def main(arm: str):
    d = HERE / arm
    model = arm.removesuffix("-long")
    logger = get_logger(f"essay_ab_finish_{model}")
    tracker = CostTracker()
    guide = as_guide((d / "essay_final.md").read_text(encoding="utf-8"))
    (d / "guide_for_check.md").write_text(guide, encoding="utf-8")
    bundle = (ROOT / "output" / f"psalm_{PSALM}" / f"psalm_{PSALM:03d}_research_trimmed.md").read_text(encoding="utf-8")

    snap0 = tracker.get_total_cost()
    fc = FactChecker(db_path=ROOT / "database" / "tanakh.db", logger=logger, cost_tracker=tracker)
    res = fc.check(guide, PSALM, bundle, thinking_out=d / "fact_check_thinking.txt")
    write_outputs(res, PSALM, d)
    fc_cost = tracker.get_total_cost() - snap0
    meta = res.meta(PSALM)
    print(f"[fact check] {len(res.records)} claims {meta['verdicts']}; ${fc_cost:.4f}", flush=True)

    snap1 = tracker.get_total_cost()
    cls = (WriterRevision if model.startswith(("gemini-", "claude-"))
           else GLMRevision if model.startswith("glm-") else ResponsesRevision)
    rev = cls(cost_tracker=tracker, logger=logger, model=model)
    rr = rev.revise(PSALM, guide, res.records)
    rev_cost = tracker.get_total_cost() - snap1
    (d / "essay_revised.md").write_text(rr.revised_text, encoding="utf-8")
    (d / "writer_revision.json").write_text(json.dumps(rr.to_json(), ensure_ascii=False, indent=2), encoding="utf-8")
    (d / "writer_revision.md").write_text(report_markdown(PSALM, rr, res.records), encoding="utf-8")
    if rr.thinking:
        (d / "writer_revision_thinking.txt").write_text(rr.thinking, encoding="utf-8")
    print(f"[revision] {len(rr.applied)} paragraphs rewritten, {len(rr.rejected)} rejected, "
          f"{len(rr.handled)}/{len(rr.sent)} claims handled; ${rev_cost:.4f}", flush=True)

    out = {"model": model, "claims": len(res.records), "verdicts": meta["verdicts"],
           "fact_check_cost_usd": round(fc_cost, 4), "revision_cost_usd": round(rev_cost, 4),
           "revision": {"sent": len(rr.sent), "handled": len(rr.handled), "applied": len(rr.applied),
                        "rejected": len(rr.rejected), "unlocated": len(rr.unlocated)},
           "tracker_total_usd": round(tracker.get_total_cost(), 4)}
    (d / "finish_result.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"FINISH TOTAL ${out['tracker_total_usd']:.4f}")


if __name__ == "__main__":
    main(sys.argv[1])
