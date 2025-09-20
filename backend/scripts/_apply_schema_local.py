from pathlib import Path
import sys
sys.path.insert(0, str(Path('.').resolve()))
import sqlalchemy
from backend.config.config import DB_URL

sqlfile = Path('db/schema.sql')
if not sqlfile.exists():
    print('db/schema.sql not found')
    raise SystemExit(1)

print('Using DB_URL:', DB_URL)
engine = sqlalchemy.create_engine(DB_URL)
with engine.connect() as conn:
    sql = sqlfile.read_text()
    print('Ensuring schema investments exists')
    conn.execute(sqlalchemy.text('CREATE SCHEMA IF NOT EXISTS investments'))
    print('Applying schema...')
    for stmt in sql.split(';'):
        s = stmt.strip()
        if not s:
            continue
        conn.execute(sqlalchemy.text(s))
    conn.commit()
    print('Schema applied successfully')
