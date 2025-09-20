import sys
from pathlib import Path
sys.path.insert(0, str(Path('.').resolve()))

from backend.db import db
from backend.services.synthetic import generate_synthetic_company


def test_in_memory_insert_and_list():
    db.init_db()
    # clear any existing in-memory companies (if present)
    try:
        _ = db.list_companies()
    except Exception:
        pass
    # insert
    for i in range(2):
        c = generate_synthetic_company(i)
        db.insert_company(c)
    rows = db.list_companies()
    assert isinstance(rows, list)
    assert len(rows) >= 2
