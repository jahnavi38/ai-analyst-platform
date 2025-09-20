from pathlib import Path
import sys
sys.path.insert(0, str(Path('.').resolve()))
from backend.agents.analysis_agent.agent import call_agent_run

r = call_agent_run({'id':'company-123','normalized_name':'TestCo'})
print('TYPE:', type(r))
try:
    print('HAS model_dump:', hasattr(r, 'model_dump'))
    print('HAS to_dict:', hasattr(r, 'to_dict'))
except Exception:
    pass
print('REPR:', r)
