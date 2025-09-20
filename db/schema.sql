-- Companies table stores the normalized JSON payload
CREATE TABLE IF NOT EXISTS companies (
    id TEXT PRIMARY KEY,
    payload JSONB NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

-- Analysis table stores analysis JSON per company
CREATE TABLE IF NOT EXISTS analysis (
    company_id TEXT PRIMARY KEY REFERENCES companies(id) ON DELETE CASCADE,
    analysis JSONB NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);
