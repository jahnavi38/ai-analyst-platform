"""Verify SQLAlchemy DB mode: create schema/tables, insert a sample company using SQLAlchemy path and read back rows.

Run:
  python backend/scripts/verify_sqlalchemy_mode.py

This will use DB_URL from backend/config/config.py. Make sure the DB is reachable and
DB_URL is set to a Postgres instance.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path('.').resolve()))

from backend.config.config import DB_URL
from sqlalchemy import create_engine, text

print('Using DB_URL:', DB_URL)
engine = create_engine(DB_URL)

try:
    with engine.begin() as conn:
        print('Creating investments schema if not exists...')
        conn.execute(text('CREATE SCHEMA IF NOT EXISTS investments'))
    print('Calling backend.db.init_db() to create tables...')
    # import and call init_db
    from backend.db import db
    db.init_db()

    print('Inserting sample company via db.insert_company (SQLAlchemy path)')
    sample = {
        'company_name': 'VerifyCo',
        'normalized_name': 'VerifyCo',
        'domain': 'verifyco.example',
        'homepage_url': 'https://verifyco.example',
        'short_description': 'Verification company',
        'description': 'Inserted by verify script',
        'tag_list': ['verify', 'test'],
        'founder_names': ['Alice'],
        'founder_roles': ['CEO'],
        'founder_emails': ['alice@example.com'],
        'founder_linkedin': ['https://linkedin/in/alice'],
        'founder_skills': ['engineering','product'],
        'company_1yr_hiring': 2,
        'company_1yr_revenue': 10000,
        'funding_rounds': 'seed',
        'funding_total_usd': 50000,
    }
    inserted_pk = db.insert_company(sample)
    print('Inserted company pk:', inserted_pk)

    # Query back
    with engine.connect() as conn:
        rows = conn.execute(text('SELECT company_id, company_name, normalized_name FROM investments.company ORDER BY company_id DESC LIMIT 5')).fetchall()
        print('Recent companies:', rows)
        descs = conn.execute(text('SELECT company_id, short_description FROM investments.company_desc ORDER BY company_desc_id DESC LIMIT 5')).fetchall()
        print('Recent company_desc:', descs)

except Exception as e:
    print('Verification failed:', type(e).__name__, e)
    raise
