"""Session 417: an Opus 5.5 refusal is re-asked of Gemini 4 Neon (high thinking), once, in macro,
synthesis discovery and echoes v3; the refusing model is never re-asked."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.utils import refusal_fallback as rf  # noqa: E402
from src.utils.cost_tracker import CostTracker, resolve_pricing  # noqa: E402


def test_fallback_is_neon_high_and_priced():
    assert (rf.FALLBACK_MODEL, rf.FALLBACK_THINKING) == ("gemini-4-neon", "high")
    assert resolve_pricing(rf.FALLBACK_MODEL) is not None
    assert rf.prompt_text("abc") == "abc"
    assert rf.prompt_text([{"type": "text", "text": "a"}, {"type": "text", "text": "b"}]) == "ab"


class _Stream:
    def __init__(self, stop, pieces=()):
        self.stop, self.pieces = stop, pieces

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def __iter__(self):
        for p in self.pieces:
            yield SimpleNamespace(type="content_block_delta", delta=SimpleNamespace(type="text_delta", text=p))

    def get_final_message(self):
        return SimpleNamespace(stop_reason=self.stop, usage=SimpleNamespace(
            input_tokens=6696, output_tokens=1307, cache_read_input_tokens=0, cache_creation_input_tokens=0))


class _Client:
    def __init__(self, stop):
        self.stop, self.streams = stop, []
        self.messages = self

    def stream(self, **kw):
        self.streams.append(kw)
        return _Stream(self.stop)


def test_synthesis_discovery_refusal_goes_to_the_fallback_once(monkeypatch):
    import src.agents.synthesis_discovery as sd
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    agent = sd.SynthesisDiscoveryAgent(cost_tracker=CostTracker(), model="claude-opus-5-5")
    agent.client = _Client("refusal")
    sent = []

    def fake(prompt, **kw):
        sent.append(prompt)
        return ("---CROSS-VERSE-OBSERVATIONS-START---\nOBS\n---CROSS-VERSE-OBSERVATIONS-END---", "T",
                {"input": 100, "cache_read": 0, "cache_write": 0, "output": 50, "thinking": 20})
    monkeypatch.setattr(rf, "generate_text", fake)
    res = agent.discover(88, "PT", "M", "m", "B", "P", "F", shared_dossier="DOSSIER", cache_shared=False)
    assert len(agent.client.streams) == 1                     # Opus asked once, never again
    assert len(sent) == 1 and sent[0].startswith("DOSSIER") and "SYNTHESIS DISCOVERY" in sent[0]
    assert res["observations_markdown"] == "OBS"
    assert agent.fallback_model == "gemini-4-neon"
    assert res["usage"]["output"] == 1307 + 50 + 20


def test_macro_refusal_goes_to_the_fallback_once(monkeypatch):
    from src.agents import macro_analyst as ma
    agent = ma.MacroAnalyst.__new__(ma.MacroAnalyst)
    agent.model, agent.openai_client = "claude-opus-5-5", None
    agent.cost_tracker = CostTracker()
    agent.anthropic_client = _Client("refusal")
    agent.logger = ma.get_logger("test_macro_refusal") if hasattr(ma, "get_logger") else __import__("logging").getLogger("t")
    for name in ("log_api_call",):
        if not hasattr(agent.logger, name):
            setattr(agent.logger, name, lambda **kw: None)
    psalm = SimpleNamespace(verse_count=1, verses=[SimpleNamespace(verse=1, hebrew="א", english="a")])
    agent.db = SimpleNamespace(get_psalm=lambda n: psalm)
    agent.rag_manager = SimpleNamespace(get_rag_context=lambda n: None, format_for_prompt=lambda r, include_framework=False: "")
    monkeypatch.setattr(agent, "_format_psalm_text", lambda p: "1: א / a")
    data = {"psalm_number": 88, "thesis_statement": "T", "genre": "lament", "historical_context": "",
            "structural_outline": [], "poetic_devices": [], "research_questions": [], "working_notes": ""}
    calls = []
    monkeypatch.setattr(rf, "generate_text", lambda prompt, **kw: (calls.append(prompt) or (json.dumps(data), "", {})))
    analysis = agent.analyze_psalm(88)
    assert len(agent.anthropic_client.streams) == 1 and len(calls) == 1
    assert analysis.thesis_statement == "T" and agent.fallback_model == "gemini-4-neon"


def test_echoes_refusal_switches_to_the_fallback_at_high(monkeypatch):
    from src.agents import echoes_v3
    agent = echoes_v3.EchoesV3Agent()
    claude, gemini = [], []

    def refuse(stage, model, prompt, t0):
        claude.append(model)
        raise rf.ClaudeRefusal("refusal")

    monkeypatch.setattr(agent, "_call_claude", refuse)
    monkeypatch.setattr(agent, "_call_gemini",
                        lambda stage, model, prompt, schema, effort, t0: (gemini.append((model, effort)) or ({"ok": 1}, "")))
    out = agent._call("propose", "claude-opus-5-5", "P", {}, effort="low")
    assert out == ({"ok": 1}, "") and claude == ["claude-opus-5-5"] and gemini == [("gemini-4-neon", "high")]
