"""Apply schema_dump.sql to the database specified by DB_URL in config.

Usage:
    .\.venv\Scripts\Activate.ps1
    python backend/scripts/apply_schema.py

This script reads `schema_dump.sql` from the repo root and executes it against
`DB_URL`. Make sure `DB_URL` is set correctly and the DB user has permission to
create schemas/tables.
"""
from pathlib import Path
import sqlalchemy
from backend.config.config import DB_URL

SQL_FILE = Path('schema_dump.sql')

if not SQL_FILE.exists():
    print('schema_dump.sql not found in repo root')
    raise SystemExit(1)

print('Using DB_URL:', DB_URL)
engine = sqlalchemy.create_engine(DB_URL)
with engine.connect() as conn:
    sql = SQL_FILE.read_text()
    print('Ensuring schema investments exists')
    conn.execute(sqlalchemy.text('CREATE SCHEMA IF NOT EXISTS investments'))
    print('Applying schema...')
    # Execute the SQL file content (may contain multiple statements)
    for stmt in sql.split(';'):
        s = stmt.strip()
        if not s:
            continue
        conn.execute(sqlalchemy.text(s))
    conn.commit()
    print('Schema applied successfully')
