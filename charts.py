import plotly.graph_objects as go

BLUE = "#245690"
SLATE = "#8195AD"
GRID = "#DCE4ED"


def chart_layout(figure, height):
    return figure.update_layout(
        height=height,
        margin=dict(l=64, r=20, t=40, b=34),
        legend=dict(orientation="h", x=0, y=1.04, xanchor="left", yanchor="bottom"),
        hovermode="x unified",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#202A35", size=12),
    )


def schedule_chart(months, scores, goal):
    figure = go.Figure()
    figure.add_scatter(
        x=months, y=scores, name="On time", mode="lines+markers",
        line=dict(color=BLUE, width=3), hovertemplate="On time: %{y:.1f}%<extra></extra>",
    )
    figure.add_scatter(
        x=months, y=[goal] * len(months), name=f"{goal:.0f}% goal", mode="lines",
        line=dict(color=SLATE, width=2, dash="dash"),
        hovertemplate="%{y:.0f}% goal<extra></extra>",
    )
    figure.update_yaxes(
        range=[max(0, min(85, min(scores) - 3, goal - 5)), 100],
        ticksuffix="%", gridcolor=GRID, fixedrange=True, automargin=True,
    )
    figure.update_xaxes(type="category", fixedrange=True, automargin=True)
    return chart_layout(figure, 250)


def cash_chart(months, forecast, actual, variance, view):
    figure = go.Figure()
    money_hover = "$%{y:,.0f}"
    if view == "Variance":
        figure.add_bar(
            x=months, y=variance, name="Actual minus forecast", marker_color=BLUE,
            hovertemplate="$%{y:+,.0f}<extra></extra>",
        )
    elif view == "Cumulative":
        figure.add_scatter(
            x=months, y=forecast, name="Forecast", mode="lines+markers",
            line=dict(color=SLATE, dash="dash"),
            hovertemplate=money_hover + "<extra>Forecast</extra>",
        )
        figure.add_scatter(
            x=months, y=actual, name="Actual", mode="lines+markers",
            line=dict(color=BLUE, width=3), marker=dict(size=7),
            hovertemplate=money_hover + "<extra>Actual</extra>",
        )
    else:
        figure.add_bar(
            x=months, y=forecast, name="Forecast", marker_color=SLATE,
            hovertemplate=money_hover + "<extra>Forecast</extra>",
        )
        figure.add_bar(
            x=months, y=actual, name="Actual", marker_color=BLUE,
            hovertemplate=money_hover + "<extra>Actual</extra>",
        )
    figure.update_layout(barmode="group", bargap=0.28)
    figure.update_yaxes(
        rangemode="tozero", tickformat="$~s", gridcolor=GRID, fixedrange=True,
        zeroline=True, zerolinecolor=SLATE, automargin=True,
    )
    figure.update_xaxes(type="category", fixedrange=True, automargin=True)
    return chart_layout(figure, 275)


def risk_chart(categories, counts):
    figure = go.Figure(go.Bar(
        x=counts, y=categories, orientation="h", marker_color=BLUE, width=0.48,
        text=counts, textposition="outside", cliponaxis=False,
        hovertemplate="%{y}: %{x} risks<extra></extra>",
    ))
    figure.update_xaxes(
        visible=False, range=[0, max(counts) + 1], fixedrange=True,
    )
    figure.update_yaxes(autorange="reversed", fixedrange=True, automargin=True)
    chart_layout(figure, 150)
    return figure.update_layout(hovermode="closest", margin=dict(l=82, r=28, t=8, b=8))
