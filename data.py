from contextlib import closing
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent


def load_database():
    """Create a fresh, read-only-in-practice sample database for this run."""
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    for filename in ("schema.sql", "sample_data.sql"):
        connection.executescript((ROOT / filename).read_text(encoding="utf-8"))
    return connection


def load_dashboard(project_name, month):
    """Use the same project and report date for all dashboard queries."""
    with closing(load_database()) as connection:
        history = connection.execute("""
            SELECT p.name AS project, p.sector, m.*
            FROM monthly_metrics AS m
            JOIN projects AS p ON p.id = m.project_id
            WHERE (? IS NULL OR p.name = ?) AND m.month <= ?
            ORDER BY m.month, p.name
        """, (project_name, project_name, month)).fetchall()

        cash = connection.execute("""
            SELECT m.month, SUM(m.forecast_usd) AS forecast, SUM(m.actual_usd) AS actual
            FROM monthly_metrics AS m
            JOIN projects AS p ON p.id = m.project_id
            WHERE (? IS NULL OR p.name = ?) AND m.month <= ?
            GROUP BY m.month
            ORDER BY m.month
        """, (project_name, project_name, month)).fetchall()

        risks = connection.execute("""
            SELECT p.name AS project, r.name, r.severity, r.likelihood, r.mitigation,
                   CASE WHEN r.closed_month <= ? THEN 'Closed' ELSE 'Open' END AS status
            FROM risks AS r
            JOIN projects AS p ON p.id = r.project_id
            WHERE (? IS NULL OR p.name = ?) AND r.opened_month <= ?
            ORDER BY status DESC, p.name, r.name
        """, (month, project_name, project_name, month)).fetchall()

    return [dict(row) for row in history], [dict(row) for row in cash], [dict(row) for row in risks]


def filter_options():
    with closing(load_database()) as connection:
        projects = connection.execute("SELECT name FROM projects ORDER BY name")
        months = connection.execute("SELECT DISTINCT month FROM monthly_metrics ORDER BY month DESC")
        return [row["name"] for row in projects], [row["month"] for row in months]
