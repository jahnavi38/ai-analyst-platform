"""Seed synthetic companies and list them in the same process to validate in-memory DB fallback."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path('.').resolve()))

from backend.db import db
from backend.services.synthetic import generate_synthetic_company

# initialize and insert
db.init_db()
for i in range(3):
    c = generate_synthetic_company(i)
    db.insert_company(c)

print('Listed companies:', db.list_companies())
