"""Session 419: the forest writer's ESSAY call + its editing turn only, on Ps 81, for one model.

Why: Google retires Gemini 4 Argon on 2026-12-15 (requests redirect to Gemini 4 Carbon). The
author asked to see Ps 81 essays from GPT-6.2 Sol and Carbon; Argon runs too, on the SAME prompt,
as the control (the production Ps 81 essay was written before S405/S409/S412/S414 changed the
essay instructions).

The prompt is built by production code (MasterEditor.write_commentary up to the forest writer,
which is intercepted), from Ps 81's saved macro, micro, research bundle and synthesis discovery.
The essay call and the edit turn follow MasterEditor._call_forest_writer exactly: the edit runs
only when forest_writer.essay_edit_request asks for one (too long or too many long sentences).
Gemini arms run through MasterEditor._forest_gemini itself (thinking "high", 65,536 cap).
The Sol arm uses the Responses API at reasoning effort "high" (the writer's level), the edit turn
chained by previous_response_id so it keeps the essay call's reasoning, as the Gemini replay does.

Usage:  python archive/psalm_81_S419_essay_ab/run_essay_arm.py gemini-4-carbon
        python archive/psalm_81_S419_essay_ab/run_essay_arm.py gpt-6.2-sol long
        python archive/psalm_81_S419_essay_ab/run_essay_arm.py glm-5.4 long   (glm_client.py)
Writes: archive/psalm_81_S419_essay_ab/<model>[-long]/  (nothing under output/psalm_81 is touched)

"long" (the author's request after the first round: Sol wrote 1,446 words, obeying the
instructions' 1,200-2,000, while Argon overshoots to ~2,900 and the edit brings it to ~2,500):
the instructions ask for 2,200-2,600 words, and the edit turn fires above 2,800 words and asks for
2,300-2,600 (production: above 2,400, asks for 2,000-2,400). Nothing else changes.
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from dotenv import load_dotenv  # noqa: E402

load_dotenv(ROOT / ".env")

from src.agents import forest_writer as fw  # noqa: E402
from src.agents.master_editor import MasterEditor  # noqa: E402
from src.utils.cost_tracker import CostTracker, resolve_pricing  # noqa: E402
from src.utils.logger import get_logger  # noqa: E402

PSALM = 81
SRC = ROOT / "output" / f"psalm_{PSALM}"
HERE = Path(__file__).resolve().parent


class Captured(Exception):
    def __init__(self, prompt):
        self.prompt = prompt


def build_prompt(me: MasterEditor) -> str:
    def capture(model, prompt, psalm_number, debug_prefix):
        raise Captured(prompt)
    me._call_forest_writer = capture
    me._call_gpt_writer = capture  # a GPT model is routed here (and refused); same prompt either way
    stem = f"psalm_{PSALM:03d}"
    try:
        me.write_commentary(macro_file=SRC / f"{stem}_macro.json", micro_file=SRC / f"{stem}_micro_v2.json",
                            research_file=SRC / f"{stem}_research_v2.md", insights_file=None,
                            psalm_number=PSALM,
                            synthesis_discovery_file=SRC / f"{stem}_synthesis_discovery.md")
    except Captured as c:
        return c.prompt
    raise RuntimeError("the writer prompt was not captured")


# ---------------------------------------------------------------- GPT (Responses API)
def sol_call(client, model, tracker, calls, label, texts, previous_id=None):
    from src.utils.openai_usage import split_input_tokens, split_output_tokens
    t0 = time.time()
    kw = dict(model=model, reasoning={"effort": "high", "summary": "auto"}, max_output_tokens=128000,
              input=[{"role": "user", "content": [{"type": "input_text", "text": t} for t in texts]}],
              prompt_cache_key=f"ps{PSALM}-essay-ab-{model}")
    if previous_id:
        kw["previous_response_id"] = previous_id
    r = client.responses.create(**kw)
    fresh, cached, write = split_input_tokens(r.usage)
    non_think, reasoning = split_output_tokens(r.usage)
    tracker.add_usage(model=model, input_tokens=fresh, output_tokens=non_think, thinking_tokens=reasoning,
                      cache_read_tokens=cached, cache_write_tokens=write)
    p = resolve_pricing(model)
    cost = (fresh * p["input"] + cached * p["cache_read"] + write * p["cache_write"]
            + (non_think + reasoning) * p["output"]) / 1e6
    total_in = fresh + cached + write
    row = {"label": label, "model": model, "usage": {"input": fresh, "cache_read": cached, "cache_write": write,
                                                       "output": non_think + reasoning, "reasoning": reasoning},
           "cost_usd": round(cost, 4), "seconds": round(time.time() - t0), "stop_reason": r.status,
           "service_tier": getattr(r, "service_tier", None)}
    if total_in >= 272_000:
        row["warning"] = "input >= 272K tokens: OpenAI's long-context rates apply; this cost is UNDER-stated"
    calls.append(row)
    if r.status != "completed" or not (r.output_text or "").strip():
        raise RuntimeError(f"{label}: status={r.status}, details={getattr(r, 'incomplete_details', None)}")
    thinking = "\n\n".join(s.text for it in r.output if it.type == "reasoning" for s in (it.summary or []))
    print(f"[{label}] {row['seconds']}s ${row['cost_usd']:.4f} in {total_in:,} (cached {cached:,}) "
          f"out {non_think + reasoning:,} (reasoning {reasoning:,})", flush=True)
    return {"text": r.output_text, "thinking": thinking, "id": r.id}


LENGTH_PROD = "1,200–2,000 words of English."
LENGTH_LONG = "2,200–2,600 words of English."


def main(model: str, variant: str = ""):
    out = HERE / (f"{model}-{variant}" if variant else model)
    if variant == "long":
        fw.ESSAY_EDIT_WORDS = 2800
        fw.ESSAY_EDIT_TARGET = "2,300–2,600"
    elif variant:
        raise SystemExit(f"unknown variant {variant!r}")
    out.mkdir(parents=True, exist_ok=True)
    logger = get_logger(f"essay_ab_{model}")
    tracker = CostTracker()
    me = MasterEditor(main_model=model, cost_tracker=tracker, writer_mode="forest")
    me.include_targum = True  # production default since S394
    prompt = build_prompt(me)

    inputs = fw.extract_inputs_block(prompt)
    essay_instr = fw.essay_instructions(PSALM, inputs)
    if variant == "long":
        assert essay_instr.count(LENGTH_PROD) == 1, "the length line moved"
        essay_instr = essay_instr.replace(LENGTH_PROD, LENGTH_LONG)
    turn1 = fw.first_turn(inputs, essay_instr)
    (out / "sent_prompt_essay_call.txt").write_text(inputs + essay_instr, encoding="utf-8")
    print(f"inputs {len(inputs):,} chars, essay instructions {len(essay_instr):,}", flush=True)

    me._forest_calls = []
    if model.startswith("gemini-"):
        base = {"model": model, "max_tokens": 65536, "thinking_level": "high"}
        essay = me._forest_gemini(base, [{"role": "user", "content": turn1}], "essay")
        calls = me._forest_calls
    elif model.startswith("glm-"):
        sys.path.insert(0, str(HERE))
        import glm_client
        calls = []
        glm_history = [{"role": "user", "content": "".join(b["text"] for b in turn1)}]
        essay = glm_client.call(glm_history, tracker, calls, "essay")
    else:
        from openai import OpenAI
        client = OpenAI(timeout=1800, max_retries=2)
        calls = []
        essay = sol_call(client, model, tracker, calls, "essay", [b["text"] for b in turn1])

    draft = essay["text"]
    (out / "essay_draft.md").write_text(draft, encoding="utf-8")
    result = {"model": model, "draft": fw.essay_measures(draft), "draft_problems": fw.check_essay(draft),
              "draft_shape_warnings": fw.essay_shape_warnings(draft)}
    thinking = [("Essay call", essay["thinking"])]

    edit_request = fw.essay_edit_request(draft)
    final = draft
    if edit_request is None:
        result["edit"] = "not requested (within length and long-sentence limits, as production decides)"
    else:
        (out / "edit_request.txt").write_text(edit_request, encoding="utf-8")
        if model.startswith("gemini-"):
            history = [{"role": "user", "content": turn1}, {"role": "assistant", "content": essay["content"]},
                       {"role": "user", "content": [{"type": "text", "text": edit_request}]}]
            edited = me._forest_gemini(base, history, "essay_edit")
        elif model.startswith("glm-"):
            edited = glm_client.call(glm_history + [essay["message"], {"role": "user", "content": edit_request}],
                                     tracker, calls, "essay_edit")
        else:
            edited = sol_call(client, model, tracker, calls, "essay_edit", [edit_request], essay["id"])
        thinking.append(("Editing pass", edited["thinking"]))
        if fw.check_essay(edited["text"]):
            result["edit"] = f"edit broke the format ({fw.check_essay(edited['text'])}); draft kept"
        else:
            final = edited["text"]
            result["edit"] = "applied"
    result["final"] = fw.essay_measures(final)
    result["final_shape_warnings"] = fw.essay_shape_warnings(final)
    result["calls"] = calls
    result["total_cost_usd"] = round(sum(c["cost_usd"] for c in calls), 4)
    result["tracker_total_usd"] = round(tracker.get_total_cost(), 4)

    (out / "essay_final.md").write_text(fw.essay_subheadings_level3(final.strip()) + "\n", encoding="utf-8")
    (out / "thinking.md").write_text("\n\n".join(f"## {h}\n\n{t}" for h, t in thinking if t), encoding="utf-8")
    (out / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "calls"}, indent=2, ensure_ascii=False))
    print(f"TOTAL ${result['total_cost_usd']:.4f}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
