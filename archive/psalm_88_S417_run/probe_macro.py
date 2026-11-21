import sys
sys.path.insert(0, r"c:\dev\personal\psalms")
from src.agents.macro_analyst import MacroAnalyst, MACRO_ANALYST_PROMPT
from src.utils.model_effort import apply_effort
m = MacroAnalyst()
pn = int(sys.argv[1]) if len(sys.argv) > 1 else 88
pt = m.db.get_psalm(pn)
rag = m.rag_manager.get_rag_context(pn)
prompt = MACRO_ANALYST_PROMPT.format(psalm_number=pn, psalm_text=m._format_psalm_text(pt),
    rag_context=m.rag_manager.format_for_prompt(rag, include_framework=False))
MODEL = sys.argv[2] if len(sys.argv) > 2 else m.model
kw = {"model": MODEL, "max_tokens": 48000, "thinking": {"type": "adaptive"},
      "messages": [{"role": "user", "content": prompt}]}
apply_effort(kw, MODEL, m.logger)
print("model", m.model, "effort", kw.get("output_config"), "prompt chars", len(prompt))
with m.anthropic_client.messages.stream(**kw) as s:
    for _ in s: pass
    f = s.get_final_message()
print("stop_reason", f.stop_reason)
print("stop_details", getattr(f, "stop_details", None))
print("usage", f.usage)
print("blocks", [(b.type, len(getattr(b, "text", "") or getattr(b, "thinking", "") or "")) for b in f.content])
