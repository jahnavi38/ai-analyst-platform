"""Agent-3: Generate recommendations, SWOT and investment insights (stub)
"""
from typing import Dict

try:
    from backend.agents.insights_agent.agent import root_agent, call_agent_run
    ADK3_PRESENT = True
except Exception:
    ADK3_PRESENT = False


def generate_insights(analysis_json: Dict) -> Dict:
    if ADK3_PRESENT:
        try:
            return call_agent_run(analysis_json)
        except Exception:
            pass

    # fallback: simple rule-based insight summarizer
    score = sum(analysis_json.get(k, 0) for k in analysis_json if k.startswith('analysis_'))
    avg = score / max(1, len([k for k in analysis_json if k.startswith('analysis_')]))
    summary = "Overall moderate" if avg < 0.6 else "Overall strong"
    insights = {"summary": summary, "avg_score": avg}
    return {"summary": summary, "insights": insights}
