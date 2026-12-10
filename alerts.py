from datetime import date

SCHEDULE_GOAL = 95.0


def month_number(month):
    day = date.fromisoformat(month + "-01")
    return day.year * 12 + day.month


def next_month(month):
    day = date.fromisoformat(month + "-01")
    if day.month == 12:
        return f"{day.year + 1}-01"
    return f"{day.year}-{day.month + 1:02d}"


def schedule_projection(history, report_month):
    """Project next month from the mean of the last two monthly changes."""
    available = [row for row in history if row["month"] <= report_month]
    recent = sorted(available, key=lambda row: row["month"])[-3:]
    end = month_number(report_month)
    if [month_number(row["month"]) for row in recent] != [end - 2, end - 1, end]:
        return None

    first, middle, current = [row["schedule_pct"] for row in recent]
    average_change = ((middle - first) + (current - middle)) / 2
    projected = min(100.0, max(0.0, current + average_change))
    return {
        "current": current,
        "projected": projected,
        "average_change": average_change,
        "warning": current >= SCHEDULE_GOAL and projected < SCHEDULE_GOAL,
    }
