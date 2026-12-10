from datetime import date

import pandas as pd
import streamlit as st

from alerts import SCHEDULE_GOAL, next_month, schedule_projection
from charts import cash_chart, risk_chart, schedule_chart
from data import filter_options, load_dashboard

COST_GOAL = 2.0
RFI_GOAL = 10


def month_label(month):
    return date.fromisoformat(month + "-01").strftime("%b %Y")


def chart_months(months):
    return [date.fromisoformat(month + "-01").strftime("%b") for month in months]


def show_chart(figure, key):
    st.plotly_chart(
        figure, key=key, theme=None,
        config={"displayModeBar": False, "scrollZoom": False},
    )


def download_csv(table, filename, label):
    st.download_button(label, table.to_csv(index=False), filename, "text/csv", on_click="ignore")


def current_issues(row):
    issues = []
    if row["schedule_pct"] < SCHEDULE_GOAL:
        issues.append(f"{row['schedule_pct']:.1f}% milestones on time (goal {SCHEDULE_GOAL:.0f}%)")
    if row["cost_variance_pct"] > COST_GOAL:
        issues.append(f"{row['cost_variance_pct']:+.1f}% cost variance (limit +{COST_GOAL:.0f}%)")
    if row["incidents"]:
        issues.append(f"{row['incidents']} recordable safety incident(s)")
    if row["open_rfis"] > RFI_GOAL:
        issues.append(f"{row['open_rfis']} open RFIs (limit {RFI_GOAL})")
    return issues


def show_early_warnings(history, projects, report_month):
    st.subheader("Schedule early warnings")
    st.caption("One-month projections based on the last three consecutive reporting months.")
    warnings = []
    missing = []
    for project in projects:
        project_history = [row for row in history if row["project"] == project]
        projection = schedule_projection(project_history, report_month)
        if projection is None:
            missing.append(project)
        elif projection["warning"]:
            warnings.append((project, projection))

    for project, projection in warnings:
        st.warning(
            f"**{project}** may miss its {month_label(next_month(report_month))} schedule goal. "
            f"On-time milestones are at {projection['current']:.1f}% and trend to "
            f"{projection['projected']:.1f}% against a {SCHEDULE_GOAL:.0f}% goal. "
            f"Average monthly change: {projection['average_change']:+.1f} percentage points."
        )
    if not warnings and len(missing) < len(projects):
        st.write("No upcoming misses projected for projects with enough history.")
    if missing:
        st.info("Insufficient consecutive history: " + ", ".join(missing))


def show_kpis(current):
    metrics = pd.DataFrame(current)
    schedule, cost, safety, rfis = st.columns(4)
    schedule.metric("Milestones on time", f"{metrics['schedule_pct'].mean():.1f}%")
    schedule.caption(f"Goal: ≥ {SCHEDULE_GOAL:.0f}%")
    cost.metric("Cost variance", f"{metrics['cost_variance_pct'].mean():+.1f}%")
    cost.caption(f"Goal: ≤ +{COST_GOAL:.0f}%")
    safety.metric("Recordable incidents", int(metrics["incidents"].sum()))
    safety.caption("Goal: 0")
    rfis.metric("Open RFIs", int(metrics["open_rfis"].sum()))
    rfis.caption(f"Goal: ≤ {RFI_GOAL} per project")


def show_schedule(history):
    st.subheader("Schedule performance")
    trend = pd.DataFrame(history).groupby("month")["schedule_pct"].mean().reset_index()
    show_chart(schedule_chart(chart_months(trend["month"]), trend["schedule_pct"], SCHEDULE_GOAL),
               "schedule-chart")
    with st.expander("View schedule values"):
        values = trend.rename(columns={"month": "Month", "schedule_pct": "On time (%)"})
        values["On time (%)"] = values["On time (%)"].round(1)
        values["Goal (%)"] = SCHEDULE_GOAL
        st.dataframe(values, hide_index=True)


def show_current_issues(current):
    st.subheader("Needs attention")
    flagged = [(row["project"], current_issues(row)) for row in current]
    flagged = [(project, issues) for project, issues in flagged if issues]
    if not flagged:
        st.write("All selected projects met their current KPI goals.")
    for project, issues in flagged:
        st.markdown(f"**{project}**")
        for issue in issues:
            st.write(issue)


def show_activity(current):
    st.subheader("Activity progress")
    completed, in_progress, planned = pd.DataFrame(current)[
        ["completed", "in_progress", "planned"]
    ].sum()
    total = int(completed + in_progress + planned)
    st.progress(
        float(completed / total) if total else 0.0,
        text=f"{completed} completed · {in_progress} in progress · {planned} planned · {total} total",
    )


def show_cash(cash):
    st.subheader("Cash flow", anchor="cash-flow")
    view = st.radio("Cash flow view", ["Monthly", "Cumulative", "Variance"], horizontal=True)
    table = pd.DataFrame(cash).rename(
        columns={"month": "Month", "forecast": "Forecast", "actual": "Actual"}
    )
    if view == "Cumulative":
        table[["Forecast", "Actual"]] = table[["Forecast", "Actual"]].cumsum()
    table["Variance"] = table["Actual"] - table["Forecast"]
    latest = table.iloc[-1]
    st.write(
        f"**{month_label(latest['Month'])}** · Actual {latest['Actual']:,.0f} · "
        f"Forecast {latest['Forecast']:,.0f} · Difference {latest['Variance']:+,.0f} USD"
    )
    figure = cash_chart(chart_months(table["Month"]), table["Forecast"], table["Actual"],
                        table["Variance"], view)
    show_chart(figure, "cash-chart")
    with st.expander("View cash flow values in USD"):
        st.caption("Variance is actual minus forecast.")
        st.dataframe(table, hide_index=True)
        download_csv(table, "cash-flow.csv", "Download cash flow CSV")


def show_risks(risks, report_month):
    st.subheader("Risk breakdown", anchor="risks")
    group = st.selectbox("Group risks by", ["Status", "Severity", "Likelihood"])
    categories = {
        "Status": ["Open", "Closed"],
        "Severity": ["High", "Medium", "Low"],
        "Likelihood": ["Likely", "Possible", "Unlikely"],
    }
    visible = risks if group == "Status" else [risk for risk in risks if risk["status"] == "Open"]
    st.caption(
        f"{len(visible)} {'recorded' if group == 'Status' else 'open'} risks as of "
        f"{month_label(report_month)}."
    )
    if not visible:
        st.info("No risks match this view.")
        return
    counts = pd.DataFrame(visible)[group.lower()].value_counts().reindex(categories[group], fill_value=0)
    show_chart(risk_chart(list(counts.index), counts.tolist()), "risk-chart")
    with st.expander("View risk register"):
        category = st.selectbox("Show risk category", ["All categories", *categories[group]],
                                key=f"risk-category-{group}")
        filtered = [risk for risk in visible
                    if category == "All categories" or risk[group.lower()] == category]
        if not filtered:
            st.info("No risks in this category.")
            return
        fields = ["project", "name", "status", "severity", "likelihood", "mitigation"]
        register = pd.DataFrame(filtered)[fields].rename(columns={"name": "risk"})
        register = register.rename(columns=str.title)
        st.dataframe(register, hide_index=True)
        download_csv(register, "risk-register.csv", "Download risk register CSV")


def focus_project(name):
    st.session_state["project-filter"] = name


def show_projects(current, history, risks, report_month):
    st.subheader("Projects", anchor="projects")
    search = st.text_input("Search by project or sector").strip().casefold()
    results = []
    for row in current:
        if search in f"{row['project']} {row['sector']}".casefold():
            results.append({
                "Project": row["project"],
                "Sector": row["sector"],
                "On time (%)": row["schedule_pct"],
                "Cost variance (%)": row["cost_variance_pct"],
                "Recordable incidents": row["incidents"],
                "Open RFIs": row["open_rfis"],
                "Status": "Needs attention" if current_issues(row) else "On target",
            })
    if results:
        st.dataframe(results, hide_index=True)
    else:
        st.info("No projects match that search.")
        return

    with st.expander("Project details"):
        name = st.selectbox("Review a project", [row["Project"] for row in results])
        project_history = [row for row in history if row["project"] == name]
        projection = schedule_projection(project_history, report_month)
        open_risks = sum(risk["project"] == name and risk["status"] == "Open" for risk in risks)
        st.write(f"**{name}** · {open_risks} open risk(s) in {month_label(report_month)}")
        if projection:
            st.write(
                f"{month_label(next_month(report_month))} schedule projection: "
                f"**{projection['projected']:.1f}%** against a {SCHEDULE_GOAL:.0f}% goal."
            )
        else:
            st.info("Three consecutive months are needed for a schedule projection.")
        fields = ["month", "schedule_pct", "cost_variance_pct", "forecast_usd", "actual_usd"]
        report = pd.DataFrame(project_history)[fields]
        report.columns = ["Month", "On time (%)", "Cost variance (%)", "Forecast (USD)", "Actual (USD)"]
        st.dataframe(report, hide_index=True)
        download_csv(report, "project-history.csv", "Download project history CSV")
        st.button("Filter dashboard to this project", on_click=focus_project, args=(name,))


st.set_page_config(page_title="Construction Dashboard | CSM Group", layout="wide")
st.title("Construction dashboard", anchor="dashboard")
st.caption("CSM Group · Sample data and illustrative KPI goals")

project_names, months = filter_options()
project_filter, month_filter = st.columns(2)
selected = project_filter.selectbox("Project", ["All projects", *project_names], key="project-filter")
report_month = month_filter.selectbox(
    "Reporting month", months, index=months.index("2026-10"), format_func=month_label
)
project = None if selected == "All projects" else selected
projects = project_names if project is None else [project]
history, cash, risks = load_dashboard(project, report_month)
current = [row for row in history if row["month"] == report_month]
if not current:
    st.info("No metrics were reported for this selection.")
    st.stop()

st.markdown("[Early warnings](#schedule-early-warnings) · [Cash flow](#cash-flow) · "
            "[Risks](#risks) · [Projects](#projects)")
show_kpis(current)
show_early_warnings(history, projects, report_month)

schedule_column, issues_column = st.columns([3, 2], gap="medium")
with schedule_column:
    show_schedule(history)
with issues_column:
    show_current_issues(current)

cash_column, risk_column = st.columns([3, 2], gap="medium")
with cash_column:
    show_cash(cash)
with risk_column:
    show_risks(risks, report_month)

show_activity(current)
show_projects(current, history, risks, report_month)
