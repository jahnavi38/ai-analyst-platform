import os

# SQLAlchemy database URL. Uses DATABASE_URL env if present, else default to local Postgres
DB_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/ai_analyst")

# Path to Google service account JSON for Drive/Vision
GCP_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "")
import os

DB_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/ai_analyst")
GCP_PROJECT = os.getenv("GCP_PROJECT", None)
GCP_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS", None)
