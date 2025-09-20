"""Agent-2: Scoring & evaluation (stub)
"""
from typing import Dict
from backend.db import db

try:
    from backend.agents.analysis_agent.agent import root_agent, call_agent_run
    ADK_PRESENT = True
except Exception:
    ADK_PRESENT = False


def score_founder(founder_names, founder_experience) -> float:
    score = 0.5
    if founder_names and len(founder_names) > 0:
        score += 0.2
    if founder_experience and any('ex-' in e.lower() for e in (founder_experience or [])):
        score += 0.1
    return min(1.0, score)


def analyze_company(company_json: Dict) -> Dict:
    # prefer ADK agent if available
    if ADK_PRESENT:
        try:
            # delegate to ADK root_agent; helper normalizes output
            return call_agent_run(company_json)
        except Exception:
            pass

    # fallback rule-based scoring
    founder_score = score_founder(company_json.get("founder_names"), company_json.get("founder_experience"))
    traction = 0.5
    if company_json.get("company_1yr_revenue", 0) > 100000:
        traction += 0.3
    tech = 0.5
    if 'ai' in (company_json.get('tag_list') or []):
        tech += 0.2

    analysis = {
        "analysis_founder": founder_score,
        "analysis_problem_solution": 0.6,
        "analysis_business_model_traction": traction,
        "analysis_technology_product": tech,
        "analysis_financials_valuation": 0.4,
        "analysis_legal_compliance": 0.5,
        "analysis_market_investor_signals": 0.3,
        "analysis_risk_factors": 0.4,
    }

    return analysis
