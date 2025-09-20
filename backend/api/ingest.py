from fastapi import APIRouter, Query
from backend.services.synthetic import generate_synthetic_company
from backend.api import companies as companies_router

router = APIRouter()


@router.post("/synthetic")
def create_synthetic(count: int = Query(1, ge=1, le=100)):
    companies = [generate_synthetic_company(i) for i in range(count)]
    # store in the in-memory store for the prototype
    for c in companies:
        companies_router._STORE[c["id"]] = c
    return {"created": len(companies), "companies": companies}
