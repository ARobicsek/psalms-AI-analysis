"""What to do when Opus 5.5 declines a call (Session 417).

Ps 88's macro call stopped with `stop_reason == "refusal"` three times in three, after 1.3K-3.4K
tokens of thinking, with `stop_details` null: an output-side classifier, not an input block. The
psalm alone (Hebrew, English, or both) passed; the macro prompt with the psalm's LXX tripped it.
Ps 87's identical call passed. Opus 5, Sonnet 5.5 and Fable 5.2 all completed it; the author chose
Gemini 4 Neon at thinking "high" as the fallback ("can we try Neon high thinking as a fallback?").

The rule: a REFUSAL (and only a refusal) is re-asked ONCE, of FALLBACK_MODEL, with the same
prompt text, and the switch is logged at WARNING and in the cost tracker's event log. Never retry
the refused model: the same prompt is declined again, at full price. Callers: MacroAnalyst,
SynthesisDiscoveryAgent._stream_call, EchoesV3._call.
"""
import os
import time
from typing import Any, Dict, Tuple

FALLBACK_MODEL = "gemini-4-neon"
FALLBACK_THINKING = "high"
FALLBACK_MAX_TOKENS = 65536   # Neon's output cap, thinking included (models.list)


class ClaudeRefusal(RuntimeError):
    """A Claude call ended with stop_reason == "refusal"."""


def announce(logger, stage: str, model: str, cost_tracker=None) -> None:
    msg = (f"{stage}: {model} REFUSED (stop_reason=refusal); re-asking {FALLBACK_MODEL} "
           f"at thinking {FALLBACK_THINKING} (Session 417 refusal fallback)")
    if logger is not None:
        logger.warning(msg)
    if cost_tracker is not None and hasattr(cost_tracker, "log_event"):
        try:
            cost_tracker.log_event(stage, "Refusal fallback", f"{model} -> {FALLBACK_MODEL}")
        except Exception:
            pass


def generate_text(prompt: str, cost_tracker=None, logger=None, tag: str = "fallback",
                  max_tokens: int = FALLBACK_MAX_TOKENS, retries: int = 2) -> Tuple[str, str, Dict[str, int]]:
    """One streamed FALLBACK_MODEL call on a plain-text prompt. Returns (text, thinking, usage)
    with usage = {input, cache_read, cache_write, output, thinking}. Bills `cost_tracker` (if
    given). Raises on MAX_TOKENS (not retried: it would be cut off again) or after `retries`."""
    from google import genai
    from google.genai import types
    from src.utils.gemini_stream import stream_generate

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"],
                          http_options=types.HttpOptions(timeout=1_800_000))
    config = types.GenerateContentConfig(
        max_output_tokens=max_tokens,
        thinking_config=types.ThinkingConfig(thinking_level=FALLBACK_THINKING, include_thoughts=True))
    contents = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    last = None
    for attempt in range(1, retries + 1):
        t0 = time.time()
        try:
            r = stream_generate(client, FALLBACK_MODEL, contents, config)
            um = r.usage
            if um is None:
                raise RuntimeError(f"the stream reported no usage (finish_reason={r.finish})")
            cached = um.cached_content_token_count or 0
            usage = {"input": (um.prompt_token_count or 0) - cached, "cache_read": cached, "cache_write": 0,
                     "output": um.candidates_token_count or 0, "thinking": um.thoughts_token_count or 0}
            if cost_tracker is not None:
                cost_tracker.add_usage(model=FALLBACK_MODEL, input_tokens=usage["input"],
                                       output_tokens=usage["output"], thinking_tokens=usage["thinking"],
                                       cache_read_tokens=cached)
            if logger is not None:
                logger.info(f"[{tag}] {FALLBACK_MODEL}: {time.time() - t0:.0f}s, in {usage['input']:,} "
                            f"+ cache read {cached:,}; out {usage['output']:,} (thinking {usage['thinking']:,}); "
                            f"finish={r.finish}")
            if r.finish != "STOP" or not r.text.strip():
                raise RuntimeError(f"{FALLBACK_MODEL} finish_reason={r.finish}, text chars={len(r.text)}")
            return r.text, r.thinking, usage
        except Exception as e:
            if "MAX_TOKENS" in str(e):
                raise
            last = e
            if logger is not None:
                logger.warning(f"[{tag}] {FALLBACK_MODEL} attempt {attempt}/{retries} failed: {str(e)[:200]}")
            if attempt < retries:
                time.sleep(20 * attempt)
    raise RuntimeError(f"[{tag}] {FALLBACK_MODEL} fallback failed: {last}")


def prompt_text(content: Any) -> str:
    """A Messages-API `content` (a string or a list of text blocks) as one string."""
    if isinstance(content, str):
        return content
    return "".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
