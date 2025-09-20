import importlib, traceback, sys
from pathlib import Path

# Ensure project root is on sys.path so absolute imports like `backend.*` resolve
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

modules = [
    "backend.agents.analysis_agent.agent",
    "backend.agents.insights_agent.agent",
    "backend.agents.adk_agent2",
    "backend.agents.adk_agent3",
    "backend.agents.agent2_analysis",
    "backend.agents.agent3_insights",
]

failed = False
for m in modules:
    try:
        importlib.import_module(m)
        print(f"OK: {m}")
    except Exception as e:
        print(f"ERR: {m} -> {type(e).__name__}: {e}")
        traceback.print_exc()
        failed = True

sys.exit(1 if failed else 0)
