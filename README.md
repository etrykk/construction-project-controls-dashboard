# Construction Project Controls Dashboard

## Live Dashboard

[Launch the construction dashboard](https://bnxlhi7dihwfqgjm82oneu.streamlit.app/)

## Project Overview

I built this dashboard to explore how Python and SQL can support construction project controls. The starting point was CSM Group’s public dashboard example. I wanted one view where I could check schedule performance, compare forecast and actual cash flow, and see which risks need a closer look.

The demo uses synthetic data for four projects across six reporting months. Project names, financial figures, risks, and KPI goals are all sample data. This is an independent portfolio project.

## Dashboard Features

- **Project KPIs** track on-time milestones, cost variance, safety incidents, and open RFIs.
- **Cash flow** compares forecast and actual amounts by month or cumulatively, with a separate variance view.
- **Risk breakdown** groups risks by status, severity, or likelihood. The register includes mitigation notes.
- **Project details** show monthly history and include CSV exports. The project and reporting month filters apply across the dashboard.

## How the Schedule Warning Works

**Needs attention** shows KPIs that have already missed a goal. **Schedule early warnings** flags a project that meets its schedule goal today but could miss it next month.

I use the last three consecutive months to calculate two month-to-month changes. I average those changes and add the result to the latest on-time milestone percentage. If the project is currently at or above the goal and the projection falls below it, the dashboard shows a warning.

### Sample Walkthrough

Open **Oct 2026** and look for **Hawthorne Process Expansion**.

| Reporting month | Milestones on time |
| --- | ---: |
| Aug 2026 | 96% |
| Sep 2026 | 96% |
| Oct 2026 | 95% |

The two changes are **0** and **−1 percentage point**, so the average change is **−0.5 percentage points**. Adding that to October’s **95%** gives a November projection of **94.5%**, below the **95%** goal.

Switch to **Nov 2026** to see the outcome. Hawthorne actually reached **96%** in the sample, so the warning was a false alarm. I use this example to show both the reasoning behind the warning and the limit of projecting from a short trend. The calculation uses only months available at the time of the report. It needs three consecutive months to produce a projection.

## Technologies

**Python | SQLite | pandas | Streamlit | Plotly**

I used SQLite to store the sample records. The SQL joins metrics to projects, applies the report filters, and groups cash flow by month. Python calculates the schedule warning, and Streamlit and Plotly display the results.

| File | Purpose |
| --- | --- |
| `schema.sql` | Defines the project, monthly metric, and risk tables. |
| `sample_data.sql` | Loads the synthetic records. |
| `data.py` | Runs the queries and returns the dashboard data. |
| `alerts.py` | Calculates the one-month schedule projection. |
| `charts.py` | Builds the schedule, cash flow, and risk charts. |
| `app.py` | Runs the dashboard and its controls. |

## Run Locally

From the project folder in Anaconda Prompt or another terminal with Python 3.10 or newer:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The sample database is created in memory when the app runs. No database server or API keys are required.

## Project Reference

[CSM Group’s Technology and Innovation page](https://www.csmgroup.com/about-us/technology-innovation) describes its use of KPI dashboards and risk registers.
