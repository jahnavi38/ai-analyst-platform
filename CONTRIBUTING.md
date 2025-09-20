Getting started

1. Create a GitHub repository and push this folder. Example:

   git init
   git add .
   git commit -m "initial scaffold"
   gh repo create my-org/ai-analyst-platform --public --source=. --remote=origin
   git push -u origin main

2. Enable Google Drive API and Vision API in your GCP project, create a service account with roles to access Drive and Vision, and download the JSON key. Set env var:

   $env:GOOGLE_APPLICATION_CREDENTIALS = "C:\path\to\sa.json"

ADK setup
---------
If you want agents implemented using Google ADK, install the ADK package and
the companion dependencies pinned in `backend/requirements-adk.txt`.

Example (PowerShell):

   .\.venv\Scripts\Activate.ps1
   pip install -r backend/requirements-adk.txt

Place the service account JSON somewhere local (do NOT commit it to git). You
can also use API key-based access for some SDKs; see `.env.example` for
recommended environment variables.

   $env:GOOGLE_APPLICATION_CREDENTIALS = "C:\path\to\service-account.json"

The repository contains ADK wrapper files under `backend/agents/adk_agent2.py` and `adk_agent3.py`.
When `google.adk` is importable the agent router will prefer ADK-based agents.
