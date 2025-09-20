from typing import List, Dict, Any
from backend.config.config import DB_URL

try:
    # Preferred: SQLAlchemy-backed normalized schema (investments)
    from sqlalchemy import (
        create_engine,
        Table,
        Column,
        MetaData,
        Integer,
        Text,
        String,
        Date,
        Numeric,
        TIMESTAMP,
        select,
    )
    from sqlalchemy.dialects.postgresql import JSONB
    from sqlalchemy.engine import Engine

    engine: Engine = create_engine(DB_URL, echo=False, future=True)
    metadata = MetaData(schema="investments")

    company = Table(
        "company",
        metadata,
        Column("company_id", Integer, primary_key=True),
        Column("company_user_id", Integer, nullable=False, default=0),
        Column("company_name", String(255), nullable=False),
        Column("normalized_name", String(255)),
        Column("industry", String(255)),
        Column("sector", String(255)),
        Column("founded_on", Date),
        Column("domain", String(25)),
        Column("homepage_url", String(255)),
        Column("twitter_username", String(255)),
        Column("linkedin_url", String(255)),
        Column("logo_url", String(255)),
        Column("hq_country_code", String(255)),
        Column("hq_state_code", String(255)),
        Column("hq_city", String(255)),
        Column("hq_region", String(255)),
        Column("created_at", TIMESTAMP),
        Column("company_team_size", Integer),
        Column("company_age", Integer),
        Column("customer_size", Integer),
    )

    analysis = Table(
        "analysis",
        metadata,
        Column("analysis_id", Integer, primary_key=True),
        Column("company_id", Integer, nullable=False),
        Column("analysis_founder", String(500)),
        Column("analysis_problem_solution", String(500)),
        Column("analysis_business_model_traction", String(500)),
        Column("analysis_technology_product", String(500)),
        Column("analysis_financials_valuation", String(500)),
        Column("analysis_legal_compliance", String(500)),
        Column("analysis_market_investor_signals", String(500)),
        Column("analysis_risk_factors", String(500)),
    )

    company_desc = Table(
        "company_desc",
        metadata,
        Column("company_desc_id", Integer, primary_key=True),
        Column("company_id", Integer, nullable=False),
        Column("short_description", Text),
        Column("description", Text),
        Column("overview", Text),
    )

    company_desc_tag = Table(
        "company_desc_tag",
        metadata,
        Column("company_tag_id", Integer, primary_key=True),
        Column("company_id", Integer, nullable=False),
        Column("tag_list", String(255)),
    )

    founder = Table(
        "founder",
        metadata,
        Column("founder_id", Integer, primary_key=True),
        Column("company_id", Integer, nullable=False),
        Column("name", String(255), nullable=False),
        Column("role", String(255)),
        Column("email", String(255)),
        Column("linkedin_url", String(500)),
        Column("experience", Integer),
    )

    founder_skill = Table(
        "founder_skill",
        metadata,
        Column("founder_skill_id", Integer, primary_key=True),
        Column("founder_id", Integer, nullable=False),
        Column("skills", String(255)),
    )

    journey = Table(
        "journey",
        metadata,
        Column("journey_id", Integer, primary_key=True),
        Column("company_id", Integer, nullable=False),
        Column("company_1yr_hiring", Integer),
        Column("company_2yr_hiring", Integer),
        Column("company_3yr_hiring", Integer),
        Column("company_1yr_revenue", Numeric(18, 2)),
        Column("company_2yr_revenue", Numeric(18, 2)),
        Column("company_3yr_revenue", Numeric(18, 2)),
    )

    company_finance = Table(
        "company_finance",
        metadata,
        Column("finance_id", Integer, primary_key=True),
        Column("company_id", Integer, nullable=False),
        Column("funding_rounds", String(100)),
        Column("funding_total_usd", Numeric(18, 2)),
        Column("company_paidup_capital", Numeric(18, 2)),
        Column("company_investor_capital", Numeric(18, 2)),
        Column("investment_request", Numeric(18, 2)),
        Column("ticket_size", Numeric(18, 2)),
        Column("proposed_share", Integer),
        Column("stage", String(100)),
    )


    def init_db():
        # Ensure schema exists before creating tables
        with engine.begin() as conn:
            from sqlalchemy import text
            conn.execute(text("CREATE SCHEMA IF NOT EXISTS investments"))
        metadata.create_all(engine)


    def insert_company(payload: Dict[str, Any]):
        """Insert a company into normalized tables. Returns company_id."""
        # Map payload fields to company columns where possible
        values: Dict[str, Any] = {
            "company_name": payload.get("company_name") or payload.get("normalized_name") or payload.get("id"),
            "normalized_name": payload.get("normalized_name"),
            "industry": payload.get("industry") or payload.get("category_code"),
            "sector": payload.get("sector"),
            "domain": payload.get("domain"),
            "homepage_url": payload.get("homepage_url") or payload.get("homepage_url"),
            "twitter_username": payload.get("twitter_username"),
            "linkedin_url": payload.get("linkedin_url"),
            "logo_url": payload.get("logo_url"),
            "hq_country_code": payload.get("country_code"),
            "hq_state_code": payload.get("state_code"),
            "hq_city": payload.get("city"),
            "hq_region": payload.get("region"),
            "company_team_size": payload.get("company_team_size"),
            "company_age": payload.get("company_age"),
            "customer_size": payload.get("customer_size"),
        }
        # Remove None values
        insert_vals = {k: v for k, v in values.items() if v is not None}

        with engine.begin() as conn:
            stmt = company.insert().values(**insert_vals)
            res = conn.execute(stmt)
            # Retrieve inserted primary key (SQLAlchemy 1.4+ returns inserted_primary_key)
            pk = None
            try:
                pk = res.inserted_primary_key[0]
            except Exception:
                # best-effort fallback: attempt to select last row (not robust)
                row = conn.execute(select(company.c.company_id).order_by(company.c.company_id.desc()).limit(1)).scalar()
                pk = row

            # Insert company_desc if descriptions provided
            if payload.get("short_description") or payload.get("description") or payload.get("overview"):
                desc_vals = {
                    "company_id": pk,
                    "short_description": payload.get("short_description"),
                    "description": payload.get("description"),
                    "overview": payload.get("overview"),
                }
                conn.execute(company_desc.insert().values(**{k: v for k, v in desc_vals.items() if v is not None}))

            # Insert company_desc_tag if tag_list present
            if payload.get("tag_list"):
                tag_str = ",".join(payload.get("tag_list")) if isinstance(payload.get("tag_list"), (list, tuple)) else str(payload.get("tag_list"))
                conn.execute(company_desc_tag.insert().values(company_id=pk, tag_list=tag_str))

            # Insert founders if present: expect payload keys 'founder_names', 'founder_roles', 'founder_experience', 'founder_emails', 'founder_linkedin'
            founder_names = payload.get("founder_names") or []
            founder_roles = payload.get("founder_roles") or []
            founder_emails = payload.get("founder_emails") or []
            founder_linkedin = payload.get("founder_linkedin") or []
            founder_experience = payload.get("founder_experience") or []
            for idx, name in enumerate(founder_names):
                f_vals = {
                    "company_id": pk,
                    "name": name,
                    "role": founder_roles[idx] if idx < len(founder_roles) else None,
                    "email": founder_emails[idx] if idx < len(founder_emails) else None,
                    "linkedin_url": founder_linkedin[idx] if idx < len(founder_linkedin) else None,
                    "experience": None,
                }
                resf = conn.execute(founder.insert().values(**{k: v for k, v in f_vals.items() if v is not None}))
                try:
                    founder_pk = resf.inserted_primary_key[0]
                except Exception:
                    founder_pk = None
                # Insert founder skills if present
                skills = (payload.get("founder_skills") or [])
                # skills could be list of lists or single list per founder; handle simple list
                if skills and isinstance(skills[0], str):
                    # treat as one list of skills for first founder
                    skill_str = ",".join(skills)
                    if founder_pk:
                        conn.execute(founder_skill.insert().values(founder_id=founder_pk, skills=skill_str))

            # Insert journey if present
            if any(k in payload for k in ("company_1yr_hiring", "company_2yr_hiring", "company_3yr_hiring", "company_1yr_revenue")):
                j_vals = {
                    "company_id": pk,
                    "company_1yr_hiring": payload.get("company_1yr_hiring"),
                    "company_2yr_hiring": payload.get("company_2yr_hiring"),
                    "company_3yr_hiring": payload.get("company_3yr_hiring"),
                    "company_1yr_revenue": payload.get("company_1yr_revenue"),
                    "company_2yr_revenue": payload.get("company_2yr_revenue"),
                    "company_3yr_revenue": payload.get("company_3yr_revenue"),
                }
                conn.execute(journey.insert().values(**{k: v for k, v in j_vals.items() if v is not None}))

            # Insert company_finance if present
            if any(k in payload for k in ("funding_rounds", "funding_total_usd", "company_paidup_capital")):
                f_vals = {
                    "company_id": pk,
                    "funding_rounds": payload.get("funding_rounds") or payload.get("funding_rounds"),
                    "funding_total_usd": payload.get("funding_total_usd"),
                    "company_paidup_capital": payload.get("company_paidup_capital"),
                    "company_investor_capital": payload.get("company_investor_capital"),
                    "investment_request": payload.get("investment_request"),
                    "ticket_size": payload.get("ticket_size"),
                    "proposed_share": payload.get("proposed_share"),
                    "stage": payload.get("stage"),
                }
                conn.execute(company_finance.insert().values(**{k: v for k, v in f_vals.items() if v is not None}))

            return pk


    def list_companies() -> List[Dict[str, Any]]:
        with engine.connect() as conn:
            stmt = select(
                company.c.company_id,
                company.c.company_name,
                company.c.normalized_name,
                company.c.homepage_url,
            )
            rows = conn.execute(stmt).all()
            results = []
            for r in rows:
                results.append({
                    "id": f"company-{r.company_id}",
                    "company_id": r.company_id,
                    "normalized_name": r.normalized_name or r.company_name,
                    "homepage_url": r.homepage_url,
                })
            return results

except Exception:
    # Fallback: lightweight in-memory store if SQLAlchemy or DB isn't available.
    import datetime

    _IN_MEMORY = {
        "companies": [],
    }


    def init_db():
        # no-op for in-memory
        return None


    def insert_company(payload: Dict[str, Any]):
        # Keep prior behavior: store payload JSON-like object
        _IN_MEMORY["companies"].append(payload)
        return payload.get("id")


    def list_companies() -> List[Dict[str, Any]]:
        return list(_IN_MEMORY["companies"])

