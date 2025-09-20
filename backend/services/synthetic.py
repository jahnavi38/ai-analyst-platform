import random
import datetime


def _rand_date(start_year=2010, end_year=2024):
    year = random.randint(start_year, end_year)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    return f"{year:04d}-{month:02d}-{day:02d}"


def generate_synthetic_company(idx: int):
    # Populate required fields with synthetic values
    c = {
        "id": f"company-{idx}",
        "normalized_name": f"Startup {idx}",
        "category_code": random.choice(["software", "biotech", "fintech"]),
        "status": random.choice(["operating", "acquired", "closed"]),
        "founded_at": _rand_date(2008, 2023),
        "closed_at": None,
        "domain": f"startup{idx}.example.com",
        "homepage_url": f"https://startup{idx}.example.com",
        "twitter_username": f"startup{idx}",
        "logo_url": None,
        "short_description": "Synthetic company for testing",
        "description": "This is generated synthetic data used for testing the ingestion pipeline.",
        "overview": "An example synthetic startup",
        "tag_list": ["ai", "ml"] if idx % 2 == 0 else ["saas"],
        "country_code": "US",
        "state_code": "CA",
        "city": "San Francisco",
        "region": "bay area",
        "first_investment_at": _rand_date(2010, 2022),
        "last_investment_at": _rand_date(2015, 2024),
        "investment_rounds": random.randint(0, 5),
        "invested_companies": [],
        "first_funding_at": _rand_date(2010, 2015),
        "last_funding_at": _rand_date(2016, 2024),
        "funding_rounds": random.randint(0, 6),
        "funding_total_usd": random.randint(0, 50000000),
        "first_milestone_at": _rand_date(2009, 2018),
        "last_milestone_at": _rand_date(2019, 2024),
        "milestones": ["mvp", "first customers"],
        "founder_names": [f"Founder {idx}"],
        "founder_skills": ["engineering", "product"],
        "founder_roles": ["CEO"],
        "founder_experience": ["ex-Google"],
        "company_age": random.randint(0, 15),
        "company_paidup_capital": None,
        "company_investor_capital": None,
        "company_investor_profile": [],
        "company_team_size": random.randint(1, 50),
        "company_1yr_hiring": random.randint(0, 10),
        "company_2yr_hiring": random.randint(0, 10),
        "company_3yr_hiring": random.randint(0, 10),
        "company_1yr_revenue": random.randint(0, 2000000),
        "company_2yr_revenue": random.randint(0, 5000000),
        "customer_logos": [],
        "customer_number": random.randint(0, 200),
        "customer_size": random.choice(["small", "medium", "large"]),
    }
    return c
