"""Test the ADK agent modules by injecting a fake google.adk.agents.Agent.

This allows validating the agent code paths without installing the real ADK package.
"""
import sys
from types import ModuleType
from pathlib import Path

# Ensure project root on path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

# Create fake package modules for google.adk.agents
google = ModuleType("google")
adk = ModuleType("google.adk")
agents = ModuleType("google.adk.agents")

class FakeResponse(dict):
    def to_dict(self):
        return dict(self)

class FakeAgent:
    def __init__(self, name=None, model=None, description=None, instruction=None):
        self.name = name
        self.model = model
        self.description = description
        self.instruction = instruction

    def run(self, payload):
        # Return a fake analysis/insights dict depending on input
        if isinstance(payload, dict) and payload.get("normalized_name"):
            return FakeResponse({
                "analysis_founder": 0.75,
                "analysis_business_model_traction": 0.6,
                "summary": f"Fake analysis for {payload.get('normalized_name')}"
            })
        # for insights
        return FakeResponse({"summary": "Fake insights", "insights": {"action": "monitor"}})

agents.Agent = FakeAgent
# attach packages into sys.modules
sys.modules["google"] = google
sys.modules["google.adk"] = adk
sys.modules["google.adk.agents"] = agents

# Now import the agent modules and call the helpers
from backend.agents.analysis_agent.agent import call_agent_run as call_analysis
from backend.agents.insights_agent.agent import call_agent_run as call_insights

print("Calling analysis agent with fake ADK...")
res1 = call_analysis({"normalized_name": "TestCo", "tag_list": ["ai"]})
print("analysis result:", res1)

print("Calling insights agent with fake ADK...")
res2 = call_insights({"analysis_founder": 0.75, "analysis_business_model_traction": 0.6})
print("insights result:", res2)
