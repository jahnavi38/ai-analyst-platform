from pathlib import Path
import sys
sys.path.insert(0, str(Path('.').resolve()))
import os
os.environ.setdefault('DATABASE_URL', 'postgresql+psycopg://postgres:postgres@localhost:5433/ai_analyst')

# Optional: force a fake ADK for local end-to-end testing. This must be injected
# before importing the agent helper so the agent wrapper sees the fake module.
if os.environ.get('FORCE_FAKE_ADK'):
    from types import ModuleType

    google = ModuleType('google')
    adk = ModuleType('google.adk')
    agents = ModuleType('google.adk.agents')

    class FakeResponse(dict):
        def to_dict(self):
            return dict(self)

    class FakeAgent:
        def __init__(self, name=None, model=None, description=None, instruction=None):
            self.name = name
            self.model = model
            self.description = description
            self.instruction = instruction

        def __call__(self, payload):
            if isinstance(payload, dict) and payload.get('normalized_name'):
                return FakeResponse({
                    'analysis_founder': 0.8,
                    'analysis_business_model_traction': 0.65,
                    'summary': f"Fake analysis for {payload.get('normalized_name')}"
                })
            return FakeResponse({'summary': 'Fake insights generated', 'actions': ['monitor', 'introduce']})

    agents.Agent = FakeAgent
    sys.modules['google'] = google
    sys.modules['google.adk'] = adk
    sys.modules['google.adk.agents'] = agents

from backend.agents.analysis_agent.agent import call_agent_run
from backend.db import db

# Initialize DB (creates tables if needed)
db.init_db()

# Example company payload
company = {
    'id': 'company-xyz',
    'normalized_name': 'PersistCo',
    'company_team_size': 5,
    'company_age': 2,
    'tag_list': ['saas', 'b2b']
}

print('Calling analysis agent...')
analysis = call_agent_run(company)
print('Analysis returned:', analysis)

# Merge analysis fields into the payload under analysis_* keys where available
for k, v in analysis.items():
    # Only persist simple scalar values; otherwise stringify
    if isinstance(v, (int, float, str)):
        company[k] = v
    else:
        company[k] = str(v)

print('Inserting into DB...')
company_id = db.insert_company(company)
print('Inserted company_id:', company_id)

print('Listing companies:')
print(db.list_companies())
