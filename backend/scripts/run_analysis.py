from backend.db import db
from backend.agents import agent2_analysis, agent3_insights


def main():
    rows = db.list_companies()
    db.init_db()
    for r in rows:
        cid = r.get('id')
        print(f"Analyzing {cid}...")
        analysis = agent2_analysis.analyze_company(r)
        analysis['company_id'] = cid
        insights = agent3_insights.generate_insights(analysis)
        # write to analysis table
        try:
            from sqlalchemy.dialects.postgresql import insert as pg_insert
            with db.engine.connect() as conn:
                insert_stmt = pg_insert(db.analysis).values(company_id=cid, analysis={**analysis, 'insights': insights})
                upsert = insert_stmt.on_conflict_do_update(index_elements=[db.analysis.c.company_id], set_={"analysis": insert_stmt.excluded.analysis})
                conn.execute(upsert)
                conn.commit()
            print(f"Wrote analysis for {cid}")
        except Exception as e:
            print(f"Failed to write analysis for {cid}: {e}")


if __name__ == '__main__':
    main()
