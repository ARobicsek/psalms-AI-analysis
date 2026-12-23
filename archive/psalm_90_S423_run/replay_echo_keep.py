"""S423: put the echo-keep verse edit (echo_keep/) into the Ps 90 guide through the normal pipeline.

The pipeline runs from the writer step (--skip-macro --skip-micro --skip-lit-echoes --reuse-synthesis-discovery
--fact-check). Inside the writer, no model is called:
  - the essay comes from the saved essay call (rebuilt into its resumable form here; any essay call raises);
  - the verse DRAFT is the one the first rerun wrote (already billed in psalm_090_cost.json, so billed $0 here);
  - Carbon's notes and GLM's edit are echo_keep's, billed here with their real usage (32c, spent in
    echo_keep_rerun.py and not yet in the cost record).
Everything downstream (fact check, revision, copy edit, DOCX) runs as usual.
Run from the repo root: python archive/psalm_90_S423_run/replay_echo_keep.py
"""
import json
import runpy
import sys
from pathlib import Path

sys.path.insert(0, ".")
from src.agents import master_editor as me  # noqa: E402
from src.agents import writer_helper as wh  # noqa: E402

PS, O = 90, Path("output/psalm_90")
A = Path("archive/psalm_90_S423_run")
SNAP, EK = A / "rerun1_far_cut", A / "echo_keep"

# 1. the essay call file, resumable again (the first rerun marked it done)
p = O / f"psalm_{PS:03d}_forest_essay_call.json"
d = json.loads(p.read_text(encoding="utf-8"))
if d.get("verse_call_done"):
    edited = d["result"]
    draft_text = (SNAP / f"psalm_{PS:03d}_essay_draft_before_edit.md").read_text(encoding="utf-8")
    notes = (SNAP / f"psalm_{PS:03d}_essay_helper_notes.md").read_text(encoding="utf-8").strip()
    p.write_text(json.dumps({
        "turn1_sha256": d["turn1_sha256"],
        "result": {"text": draft_text, "thinking": edited["draft_thinking"],
                   "content": {"text": draft_text, "reasoning": edited["draft_thinking"]}},
        "edit": {"text": edited["text"], "thinking": edited["thinking"], "content": edited["content"]},
        "edit_request": wh.essay_edit_request(notes, draft_text)}, ensure_ascii=False), encoding="utf-8")

# 2. the saved results
rest_draft = (SNAP / f"psalm_{PS:03d}_verses_draft_before_edit.md").read_text(encoding="utf-8")
rest_reasoning = (SNAP / f"psalm_{PS:03d}_master_writer_v4_forest_verses_thinking.txt").read_text(
    encoding="utf-8").split("\n\nEditing pass:\n\n")[0]
ek_notes = (EK / f"psalm_{PS:03d}_verses_helper_notes.md").read_text(encoding="utf-8").strip()
ek_notes_thinking = (EK / f"psalm_{PS:03d}_verses_helper_thinking.txt").read_text(encoding="utf-8")
ek_edit = (EK / f"psalm_{PS:03d}_verses_edited.md").read_text(encoding="utf-8")
ek_edit_thinking = (EK / f"psalm_{PS:03d}_verses_edit_thinking.txt").read_text(encoding="utf-8")
ek_calls = {c["label"]: c for c in json.loads((EK / "calls.json").read_text(encoding="utf-8"))["calls"]}


def replay_glm(self, base_kwargs, messages, label, keepalive_turn=None):
    if label == "verses":
        self._forest_record("glm-5.4", "verses (reused draft, billed in the first rerun)",
                            {"input": 0, "cache_write": 0, "cache_write_1h": 0, "cache_read": 0, "output": 0},
                            0, "stop")
        return {"text": rest_draft, "thinking": rest_reasoning,
                "content": {"text": rest_draft, "reasoning": rest_reasoning}}
    if label == "verses_edit":
        c = ek_calls["verses_edit"]
        self._forest_record(c["model"], "verses_edit (echo_keep)", c["usage"], c["seconds"], c["stop_reason"])
        # the request the pipeline built must be the one echo_keep sent
        assert messages[-1]["content"][0]["text"] == wh.verse_edit_request(ek_notes, rest_draft)
        return {"text": ek_edit, "thinking": ek_edit_thinking,
                "content": {"text": ek_edit, "reasoning": ek_edit_thinking}}
    raise RuntimeError(f"REPLAY GUARD: unexpected GLM call '{label}'; stopping before any spend")


def replay_helper(self, label, prompt, out_dir, stem):
    if label != "verses_helper":
        raise RuntimeError(f"REPLAY GUARD: unexpected helper call '{label}'")
    assert prompt == (EK / f"{stem}_verses_helper_prompt.txt").read_text(encoding="utf-8"), "helper prompt differs"
    c = ek_calls["verses_helper"]
    self._forest_record(c["model"], "verses_helper (echo_keep)", c["usage"], c["seconds"], c["stop_reason"])
    (out_dir / f"{stem}_{label}_prompt.txt").write_text(prompt, encoding="utf-8")
    (out_dir / f"{stem}_{label}_notes.md").write_text(ek_notes + "\n", encoding="utf-8")
    (out_dir / f"{stem}_{label}_thinking.txt").write_text(ek_notes_thinking, encoding="utf-8")
    return ek_notes


me.MasterEditor._forest_glm, me.MasterEditor._helper_notes = replay_glm, replay_helper
sys.argv = ["scripts/run_enhanced_pipeline.py", str(PS), "--fact-check", "--skip-macro", "--skip-micro",
            "--skip-lit-echoes", "--reuse-synthesis-discovery"]
runpy.run_path("scripts/run_enhanced_pipeline.py", run_name="__main__")
