import sys, json
sys.path.insert(0, r"c:\dev\personal\psalms")
from src.agents.macro_analyst import MacroAnalyst, MACRO_ANALYST_PROMPT
from src.utils.model_effort import apply_effort
m = MacroAnalyst()
pt = m.db.get_psalm(88)
txt = m._format_psalm_text(pt)
rag = m.rag_manager.format_for_prompt(m.rag_manager.get_rag_context(88), include_framework=False)
full = MACRO_ANALYST_PROMPT.format(psalm_number=88, psalm_text=txt, rag_context=rag)
heb = "\n".join(f"{v.verse}: {v.hebrew}" for v in pt.verses)
eng = "\n".join(f"{v.verse}: {v.english}" for v in pt.verses)
variants = {
 "full_dump": full,
 "no_rag": MACRO_ANALYST_PROMPT.format(psalm_number=88, psalm_text=txt, rag_context="(none)"),
 "plain_both": "Write a short scholarly literary analysis of Psalm 88 (structure, imagery, key Hebrew terms).\n\n" + txt,
 "plain_hebrew": "Write a short scholarly literary analysis of Psalm 88 (structure, imagery, key Hebrew terms).\n\n" + heb,
 "plain_english": "Write a short scholarly literary analysis of Psalm 88 (structure, imagery).\n\n" + eng,
}
which = sys.argv[1:] or list(variants)
for k in which:
    kw = {"model": "claude-opus-5-5", "max_tokens": 48000, "thinking": {"type": "adaptive"},
          "messages": [{"role": "user", "content": variants[k]}]}
    apply_effort(kw, kw["model"], m.logger)
    with m.anthropic_client.messages.stream(**kw) as s:
        for _ in s: pass
        f = s.get_final_message()
    print(f"{k}: chars={len(variants[k])} stop={f.stop_reason} out={f.usage.output_tokens}", flush=True)
    if k == "full_dump":
        d = f.model_dump(); d["content"] = [{"type": b.get("type")} for b in d.get("content", [])]
        print(json.dumps(d, default=str, ensure_ascii=False)[:1500], flush=True)
