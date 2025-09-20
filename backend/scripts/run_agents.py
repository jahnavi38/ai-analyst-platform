"""Run analysis and insights agents locally.

If `google.adk` is not available this script injects a fake `google.adk.agents.Agent`
for local testing. It then calls `call_agent_run` on both agents and prints results.
"""
from pathlib import Path
import sys

# Ensure project root on sys.path
sys.path.insert(0, str(Path('.').resolve()))

# Try importing real ADK; if not present, inject a fake implementation
try:
    import google.adk.agents as _ga  # type: ignore
    ADK_PRESENT = True
except Exception:
    ADK_PRESENT = False

if not ADK_PRESENT:
    from types import ModuleType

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
            # Return different structures for analysis vs insights for clarity
            if isinstance(payload, dict) and payload.get("normalized_name"):
                return FakeResponse({
                    "analysis_founder": 0.8,
                    "analysis_business_model_traction": 0.65,
                    "summary": f"Fake analysis for {payload.get('normalized_name')}"
                })
            return FakeResponse({"summary": "Fake insights generated", "actions": ["monitor", "introduce"]})

    agents.Agent = FakeAgent
    sys.modules["google"] = google
    sys.modules["google.adk"] = adk
    sys.modules["google.adk.agents"] = agents

# Import the agent helpers
from backend.agents.analysis_agent.agent import call_agent_run as call_analysis
from backend.agents.insights_agent.agent import call_agent_run as call_insights

print(f"ADK present: {ADK_PRESENT}")

analysis_payload = {
    "id": "company-123",
    "normalized_name": "TestCo",
    "tag_list": ["ai", "ml"],
    "company_team_size": 10,
    "company_age": 3,
}

insights_payload = {
    "analysis_founder": 0.8,
    "analysis_business_model_traction": 0.65,
    "analysis_technology_product": 0.7,
}

print('\nRunning analysis agent...')
try:
    ares = call_analysis(analysis_payload)
    print('Analysis result:', ares)
except Exception as e:
    print('Analysis agent error:', type(e).__name__, e)

print('\nRunning insights agent...')
try:
    ires = call_insights(insights_payload)
    print('Insights result:', ires)
except Exception as e:
    print('Insights agent error:', type(e).__name__, e)
