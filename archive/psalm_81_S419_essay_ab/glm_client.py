"""Session 419: GLM-5.4 (Z.ai) through its OpenAI-compatible chat-completions endpoint, streamed.

From docs.z.ai (read 2026-12-04): model "glm-5.4"; base https://api.z.ai/api/paas/v4/; key
ZAI_API_KEY; thinking is forced on (thinking.type "enabled"); reasoning_effort low / high / max
(default max; the author asked for high); reasoning streams in delta.reasoning_content; max output
131,072 tokens; recommended temperature 1, top_p 0.95. From GLM-5.4 on, earlier reasoning is kept
in a multi-turn chat (clear_thinking defaults to false) and must be sent back unmodified as the
assistant message's reasoning_content. The page warns of "marathon thinking" loops, so every call
logs its reasoning size.
"""
import os
import time

from src.utils.cost_tracker import resolve_pricing

MODEL = "glm-5.4"
BASE_URL = "https://api.z.ai/api/paas/v4/"
EFFORT = "high"
MAX_TOKENS = 131072


def client():
    from openai import OpenAI
    return OpenAI(api_key=os.environ["ZAI_API_KEY"], base_url=BASE_URL, timeout=3600, max_retries=2)


def call(messages, tracker, calls, label, max_tokens=MAX_TOKENS):
    """One streamed call. Returns {"text", "thinking", "message"}; "message" is the assistant
    turn to send back in a follow-up (content + its reasoning_content, unmodified)."""
    t0 = time.time()
    stream = client().chat.completions.create(
        model=MODEL, messages=messages, stream=True, stream_options={"include_usage": True},
        max_tokens=max_tokens, temperature=1, top_p=0.95, reasoning_effort=EFFORT,
        extra_body={"thinking": {"type": "enabled"}})
    think, text, usage, finish = [], [], None, None
    for ch in stream:
        if getattr(ch, "usage", None):
            usage = ch.usage
        if ch.choices:
            c = ch.choices[0]
            d = c.delta
            r = getattr(d, "reasoning_content", None)
            if r:
                think.append(r)
            if d.content:
                text.append(d.content)
            if c.finish_reason:
                finish = c.finish_reason
    thinking, out = "".join(think), "".join(text)
    if usage is None:
        raise RuntimeError(f"{label}: no usage came back; cost unknown")
    prompt = usage.prompt_tokens or 0
    cached = getattr(getattr(usage, "prompt_tokens_details", None), "cached_tokens", 0) or 0
    completion = usage.completion_tokens or 0
    reasoning = getattr(getattr(usage, "completion_tokens_details", None), "reasoning_tokens", 0) or 0
    fresh = prompt - cached
    tracker.add_usage(model=MODEL, input_tokens=fresh, output_tokens=completion - reasoning,
                      thinking_tokens=reasoning, cache_read_tokens=cached, cache_write_tokens=0)
    p = resolve_pricing(MODEL)
    cost = (fresh * p["input"] + cached * p["cache_read"] + completion * p["output"]) / 1e6
    row = {"label": label, "model": MODEL, "usage": {"input": fresh, "cache_read": cached,
                                                     "output": completion, "reasoning": reasoning},
           "reasoning_chars": len(thinking), "cost_usd": round(cost, 4),
           "seconds": round(time.time() - t0), "stop_reason": finish}
    calls.append(row)
    print(f"[{label}] {row['seconds']}s ${cost:.4f} in {prompt:,} (cached {cached:,}) out {completion:,} "
          f"(reasoning {reasoning:,}; {len(thinking):,} chars) stop={finish}", flush=True)
    if finish != "stop" or not out.strip():
        raise RuntimeError(f"{label}: finish_reason={finish}, {len(out)} chars of text")
    return {"text": out, "thinking": thinking,
            "message": {"role": "assistant", "content": out, "reasoning_content": thinking}}
