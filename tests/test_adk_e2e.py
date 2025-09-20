import os
import pytest
from pathlib import Path
import sys

sys.path.insert(0, str(Path('.').resolve()))

REQUIRED = ["GOOGLE_APPLICATION_CREDENTIALS", "GOOGLE_API_KEY"]

pytestmark = pytest.mark.skipif(os.getenv("RUN_REAL_ADK") != "1", reason="Real ADK tests are gated behind RUN_REAL_ADK=1")


def _env_ok():
    for k in REQUIRED:
        if not os.getenv(k):
            return False
    return True


@pytest.mark.skipif(not _env_ok(), reason="Missing required Google env vars for real ADK run")
def test_adk_analysis_persists():
    """Calls the real ADK analysis agent, persists result to DB, and verifies the row exists.

    This test runs only when RUN_REAL_ADK=1 and required env vars are present.
    """
    from backend.agents.analysis_agent.agent import call_agent_run
    from backend.db import db

    # initialize DB
    db.init_db()

    company = {
        "id": "e2e-company",
        "normalized_name": "E2ECo",
        "company_team_size": 3,
        "company_age": 1,
    }

    analysis = call_agent_run(company)
    assert isinstance(analysis, dict)

    # merge and persist
    for k, v in analysis.items():
        if isinstance(v, (int, float, str)):
            company[k] = v
        else:
            company[k] = str(v)

    company_id = db.insert_company(company)
    assert company_id is not None

    companies = db.list_companies()
    assert any(c["normalized_name"] == "E2ECo" for c in companies)
