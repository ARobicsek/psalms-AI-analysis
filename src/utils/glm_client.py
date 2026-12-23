"""GLM-5.4 (Z.ai) through its OpenAI-compatible chat-completions endpoint, streamed.

Session 419 built this in `archive/psalm_81_S419_essay_ab/glm_client.py`; Session 421 moved it here when the
author chose GLM-5.4 as the writer (with Gemini 4 Carbon as a cold-reading helper; see
`src/agents/writer_helper.py`).

From docs.z.ai (read 2026-12-04): model "glm-5.4"; base https://api.z.ai/api/paas/v4/; key ZAI_API_KEY;
thinking is forced on (thinking.type "enabled"); reasoning_effort low / high / max (default max; the author
asked for high); reasoning streams in delta.reasoning_content; max output 131,072 tokens; recommended
temperature 1, top_p 0.95. From GLM-5.4 on, earlier reasoning is kept in a multi-turn chat (clear_thinking
defaults to false) and must be sent back unmodified as the assistant message's reasoning_content. Z.ai caches
a repeated prefix by itself (cached_tokens; billed at the cache-read rate).

This module only talks to the API: `stream()` returns the text, the reasoning and the usage, and the CALLER
bills it (MasterEditor._forest_record, WriterRevision), so a call is never billed twice.
"""
import os
import time
from typing import Dict, List

MODEL = "glm-5.4"
BASE_URL = "https://api.z.ai/api/paas/v4/"
EFFORT = "high"
MAX_TOKENS = 131072

_client = None


def client():
    global _client
    if _client is None:
        from openai import OpenAI
        _client = OpenAI(api_key=os.environ["ZAI_API_KEY"], base_url=BASE_URL, timeout=3600, max_retries=2)
    return _client


def stream(messages: List[Dict], max_tokens: int = MAX_TOKENS, model: str = MODEL, effort: str = EFFORT) -> Dict:
    """One streamed call. `messages` are chat-completions messages (string content; an assistant
    turn carries its reasoning_content). Returns {"text", "thinking", "usage", "finish", "seconds"}
    with usage = {"input" (fresh), "cache_read", "output" (reasoning included), "reasoning"}.
    Raises if no usage came back (the cost would be unknown)."""
    t0 = time.time()
    resp = client().chat.completions.create(
        model=model, messages=messages, stream=True, stream_options={"include_usage": True},
        max_tokens=max_tokens, temperature=1, top_p=0.95, reasoning_effort=effort,
        extra_body={"thinking": {"type": "enabled"}})
    think, text, usage, finish = [], [], None, None
    for ch in resp:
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
    if usage is None:
        raise RuntimeError("GLM: no usage came back; cost unknown")
    prompt = usage.prompt_tokens or 0
    cached = getattr(getattr(usage, "prompt_tokens_details", None), "cached_tokens", 0) or 0
    completion = usage.completion_tokens or 0
    reasoning = getattr(getattr(usage, "completion_tokens_details", None), "reasoning_tokens", 0) or 0
    return {"text": "".join(text), "thinking": "".join(think), "finish": finish,
            "usage": {"input": prompt - cached, "cache_read": cached, "output": completion, "reasoning": reasoning},
            "seconds": time.time() - t0}


def chat_messages(messages: List[Dict]) -> List[Dict]:
    """Anthropic-shaped forest-writer messages -> GLM chat messages. A user turn's text blocks are
    joined (cache_control dropped; Z.ai caches by itself); an assistant turn's content is the saved
    {"text", "reasoning"} of an earlier GLM call, sent back unmodified."""
    out = []
    for m in messages:
        if m["role"] == "assistant":
            c = m["content"]
            out.append({"role": "assistant", "content": c["text"], "reasoning_content": c["reasoning"]})
        elif isinstance(m["content"], str):
            out.append({"role": m["role"], "content": m["content"]})
        else:
            out.append({"role": m["role"],
                        "content": "".join(b["text"] for b in m["content"] if b.get("type") == "text")})
    return out
