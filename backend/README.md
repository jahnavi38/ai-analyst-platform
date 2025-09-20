Backend README
===============

Overview
--------
This backend contains a lightweight FastAPI app and agent wrappers. Important
components:

- `backend/agents/*` — ADK agent packages and compatibility wrappers
- `backend/db/db.py` — database access layer. Supports two modes:
  - SQLAlchemy-backed, normalized `investments` schema (if SQLAlchemy and DB are available)
  - In-memory fallback for local testing without DB drivers
- `backend/scripts` — helpful scripts to seed data, apply schema, and run import checks

DB mapping notes
----------------
- Normalized tables (implemented via SQLAlchemy if available):
  - `company` (company_id, company_name, normalized_name, domain, homepage_url, etc.)
  - `company_desc` (short_description, description, overview)
  - `company_desc_tag` (tag_list)
  - `founder`, `founder_skill`
  - `journey`
  - `company_finance`
  - `analysis`

- `insert_company(payload)` attempts to map common fields from the incoming
  payload into normalized tables. If SQLAlchemy or DB is not available the
  in-memory fallback stores the payload as-is in a list and `list_companies()`
  returns the raw payloads.

Applying the SQL schema
-----------------------
To apply the `schema_dump.sql` to your DB referenced by `DB_URL` in
`backend/config/config.py`:

```powershell
.\.venv\Scripts\Activate.ps1
pip install sqlalchemy psycopg[binary]
python backend/scripts/apply_schema.py
```

Testing locally
---------------
- ADK agent mock test (no ADK installed required):
  ```powershell
  python backend/scripts/test_adk_mock.py
  ```
- Seed & list (in-memory fallback):
  ```powershell
  python backend/scripts/seed_and_list.py
  ```

Adding real DB
--------------
- Create and configure a Postgres DB, update `DB_URL` in env or
  `backend/config/config.py`, then run the `apply_schema.py` script to create
  tables.

Quick local Postgres with Docker
-------------------------------
If you don't have a Postgres instance handy you can run one locally using the
provided `backend/docker/docker-compose.postgres.yml`:

```powershell
cd backend/docker
docker compose -f docker-compose.postgres.yml up -d
```

Then set `DB_URL` in your environment (PowerShell example):

```powershell
$env:DATABASE_URL = 'postgresql+psycopg://postgres:postgres@localhost:5432/ai_analyst'
```

Install SQLAlchemy and DB driver, then apply schema and verify:

```powershell
.\.venv\Scripts\Activate.ps1
pip install sqlalchemy psycopg[binary]
python backend/scripts/apply_schema.py
python backend/scripts/verify_sqlalchemy_mode.py
```

