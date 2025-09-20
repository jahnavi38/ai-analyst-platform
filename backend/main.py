from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.api import ingest, companies
from backend.api import analysis

app = FastAPI(title="AI Analyst Platform API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(ingest.router, prefix="/ingest")
app.include_router(companies.router, prefix="/companies")
app.include_router(analysis.router, prefix="/analysis")
