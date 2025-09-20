import sys
from types import ModuleType
from pathlib import Path

# Ensure project root on path
sys.path.insert(0, str(Path('.').resolve()))

# Inject fake google.adk.agents.Agent
google = ModuleType("google")
adk = ModuleType("google.adk")
agents = ModuleType("google.adk.agents")

class FakeResponse(dict):
    def to_dict(self):
        return dict(self)

class FakeAgent:
    def __init__(self, name=None, model=None, description=None, instruction=None):
        self.name = name

    def run(self, payload):
        return FakeResponse({"ok": True, "payload_received": payload})

agents.Agent = FakeAgent
sys.modules["google"] = google
sys.modules["google.adk"] = adk
sys.modules["google.adk.agents"] = agents

from backend.agents.analysis_agent.agent import call_agent_run as call_analysis
from backend.agents.insights_agent.agent import call_agent_run as call_insights


def test_analysis_call():
    res = call_analysis({"normalized_name": "TestCo"})
    assert isinstance(res, dict)
    assert res.get("ok") is True


def test_insights_call():
    res = call_insights({"analysis": {"a": 1}})
    assert isinstance(res, dict)
    assert res.get("ok") is True
