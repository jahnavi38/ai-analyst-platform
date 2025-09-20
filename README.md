# AI Analyst Platform (prototype)

Prototype for an AI-powered analyst platform that evaluates startups by synthesizing founder materials and public data to generate concise investment insights.

This repo contains:
- `ui/` - React frontend (Tailwind)
- `backend/` - FastAPI backend, agents, services
- `db/` - schema and seed SQL
- `infra/` - Docker and GCP deployment stubs
- `tests/` - unit and integration test stubs

See docs/ for architecture and design notes.

Quick start (development):

1. Backend: create virtualenv, install requirements, run:

   python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r backend/requirements.txt; uvicorn backend.main:app --reload

2. UI: cd ui; npm install; npm start

3. Postgres: start local Postgres and run `db/schema.sql` to create tables.

Next steps: enable Google Drive API, create service account, wire agents, and deploy to GCP.

CI Status
---------

Replace `<owner>` and `<repo>` below with your GitHub owner and repository name to enable live badges.

![CI](https://github.com/<owner>/<repo>/actions/workflows/ci.yml/badge.svg)
![ADK CI (adk-tests branch)](https://github.com/<owner>/<repo>/actions/workflows/ci.yml/badge.svg?query=branch%3Aadk-tests)

ADK tests (CI)
---------------
This repository supports running ADK-based integration tests in CI. To keep the
main CI fast and deterministic these ADK tests only run when you:

- push to the special branch named `adk-tests` or
- push a tag that starts with `adk-` (for example `adk-v1`)

Secrets required for ADK tests
-----------------------------
Add the following repository secrets (Repository Settings → Secrets):

- `SERVICE_ACCOUNT_JSON` — the full contents of your Google service account JSON key (used by the SDKs). In the CI job this secret is written to a file and `GOOGLE_APPLICATION_CREDENTIALS` is set to that path.
- `GOOGLE_API_KEY` — optional, if your ADK tests require an API key.

How the ADK CI step is triggered
--------------------------------
The GitHub Actions workflow `ci.yml` includes a guarded step that installs
ADK dependencies and runs `pytest -m adk`. Tag or branch rules:

- Branch: `adk-tests`
- Tag: any tag beginning with `adk-` (e.g. `adk-2025-09-19`)

To write ADK tests, mark them with the pytest marker `@pytest.mark.adk` and
ensure they use the `SERVICE_ACCOUNT_JSON` or `GOOGLE_API_KEY` secrets via the
environment.

Gated real-ADK end-to-end test
-------------------------------
We include a pytest test that runs a full end-to-end flow against the real
Google ADK; it's gated so it won't run by default. To run it locally:

```powershell
$env:RUN_REAL_ADK='1'
$env:GOOGLE_APPLICATION_CREDENTIALS='C:\path\to\service-account.json'
$env:GOOGLE_API_KEY='your_api_key_if_needed'
python -m pytest tests/test_adk_e2e.py -q
```

In CI, add a separate job or workflow that sets `RUN_REAL_ADK=1` and provides
`SERVICE_ACCOUNT_JSON` / `GOOGLE_API_KEY` as repository secrets. The test will
skip automatically if the required env vars are not present.

