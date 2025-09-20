from fastapi import APIRouter, HTTPException
from backend.agents import agent2_analysis, agent3_insights
from backend.db import db

router = APIRouter()


@router.post("/run/{company_id}")
def run_analysis(company_id: str):
    # fetch company
    rows = db.list_companies()
    company = next((r for r in rows if r.get('id') == company_id), None)
    if not company:
        raise HTTPException(status_code=404, detail="company not found")

    analysis = agent2_analysis.analyze_company(company)
    # attach company_id for agent3
    analysis['company_id'] = company_id
    insights = agent3_insights.generate_insights(analysis)

    # persist analysis in analysis table
    # use PostgreSQL upsert to avoid duplicate key errors
    from sqlalchemy.dialects.postgresql import insert as pg_insert
    with db.engine.connect() as conn:
        insert_stmt = pg_insert(db.analysis).values(company_id=company_id, analysis={**analysis, 'insights': insights})
        upsert = insert_stmt.on_conflict_do_update(
            index_elements=[db.analysis.c.company_id],
            set_={"analysis": insert_stmt.excluded.analysis},
        )
        conn.execute(upsert)
        conn.commit()

    return {"analysis": analysis, "insights": insights}


@router.get("/{company_id}")
def get_analysis(company_id: str):
    with db.engine.connect() as conn:
        res = conn.execute(db.analysis.select().where(db.analysis.c.company_id == company_id)).first()
        if not res:
            raise HTTPException(status_code=404, detail="analysis not found")
        return res._mapping['analysis']
