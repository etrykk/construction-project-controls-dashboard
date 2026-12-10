PRAGMA foreign_keys = ON;

CREATE TABLE projects (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    sector TEXT NOT NULL
);

CREATE TABLE monthly_metrics (
    project_id INTEGER NOT NULL REFERENCES projects(id),
    month TEXT NOT NULL,
    schedule_pct REAL NOT NULL CHECK (schedule_pct BETWEEN 0 AND 100),
    cost_variance_pct REAL NOT NULL,
    incidents INTEGER NOT NULL,
    open_rfis INTEGER NOT NULL,
    forecast_usd INTEGER NOT NULL,
    actual_usd INTEGER NOT NULL,
    completed INTEGER NOT NULL,
    in_progress INTEGER NOT NULL,
    planned INTEGER NOT NULL,
    PRIMARY KEY (project_id, month)
);

CREATE TABLE risks (
    id INTEGER PRIMARY KEY,
    project_id INTEGER NOT NULL REFERENCES projects(id),
    name TEXT NOT NULL,
    severity TEXT NOT NULL,
    likelihood TEXT NOT NULL,
    opened_month TEXT NOT NULL,
    closed_month TEXT,
    mitigation TEXT NOT NULL
);
