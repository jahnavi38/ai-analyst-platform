from fastapi import APIRouter, HTTPException
from typing import List
from backend.db import db

router = APIRouter()


@router.get("/")
def list_companies():
    rows = db.list_companies()
    return {"companies": rows}


@router.get("/{company_id}")
def get_company(company_id: str):
    rows = db.list_companies()
    for r in rows:
        if r.get('id') == company_id:
            return r
    raise HTTPException(status_code=404, detail="company not found")
