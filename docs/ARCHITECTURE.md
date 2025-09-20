Architecture overview

- UI: React + Tailwind, communicates with backend over REST.
- Backend: FastAPI, agents (ADK-style) for ingestion, analysis and insights.
- Storage: PostgreSQL for JSON payloads and analyses.
- Drive: Google Drive stores company materials; ingestion agent downloads and parses.
- GCP: Vision API for OCR, Cloud Storage optional, GKE for deployment.

Agents communicate via database and by reading/writing JSON payloads.
