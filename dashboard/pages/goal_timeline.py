"""Goal Timeline Analytics page."""

from __future__ import annotations

import streamlit as st

from dashboard import data_access as data
from dashboard.charts import bar_chart, histogram_chart, line_chart, stacked_bar_chart
from dashboard.components import dataframe_with_download, metric_definitions, metric_row, page_title


def render() -> None:
    """Render Goal Timeline Analytics."""
    page_title(
        "Goal Timeline Analytics",
        "Explore when goals happen across match periods and tournament history.",
    )
    st.caption(
        "Normalized event minute is regulation minute plus stoppage-time minute where available."
    )

    kpis = data.goal_timeline_kpis().iloc[0]
    metric_row(
        [
            ("Goals", kpis["total_goals"], "int"),
            ("First-half goals", kpis["first_half_goals"], "int"),
            ("Second-half goals", kpis["second_half_goals"], "int"),
            ("Extra-time goals", kpis["extra_time_goals"], "int"),
            ("Stoppage-time goals", kpis["stoppage_time_goals"], "int"),
            ("Opening goals", kpis["opening_goals"], "int"),
            ("Penalty goals", kpis["penalty_goals"], "int"),
            ("Own goals", kpis["own_goals"], "int"),
        ]
    )
    metric_definitions(
        {
            "Normalized event minute": "minute_regulation + minute_stoppage.",
            "Stoppage-time goal": "A goal where minute_stoppage is greater than zero.",
            "Extra-time goal": "A goal where match_period is classified as extra_time.",
        }
    )

    minutes = data.goals_by_minute()
    periods = data.goals_by_period()
    decades = data.goals_by_decade()
    tournaments = data.goals_by_tournament()
    top_minutes = data.top_scoring_minutes()
    special = data.penalty_own_goal_trends()

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            histogram_chart(
                minutes,
                "normalized_event_minute",
                "goals",
                "Goal-minute histogram",
                {"normalized_event_minute": "Normalized minute", "goals": "Goals"},
            ),
            use_container_width=True,
        )
    with col2:
        st.plotly_chart(
            bar_chart(
                periods,
                "regulation_period",
                "goals",
                "Goals by match period",
                {"regulation_period": "Period", "goals": "Goals"},
            ),
            use_container_width=True,
        )

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(
            line_chart(
                decades,
                "decade",
                "total_goals",
                "Goals by decade",
                {"decade": "Decade", "total_goals": "Goals"},
            ),
            use_container_width=True,
        )
    with col4:
        st.plotly_chart(
            line_chart(
                tournaments,
                "year",
                "total_goals",
                "Goals by tournament",
                {"year": "Year", "total_goals": "Goals"},
            ),
            use_container_width=True,
        )

    col5, col6 = st.columns(2)
    with col5:
        st.plotly_chart(
            bar_chart(
                top_minutes,
                "normalized_event_minute",
                "goals",
                "Top scoring minutes",
                {"normalized_event_minute": "Normalized minute", "goals": "Goals"},
            ),
            use_container_width=True,
        )
    with col6:
        st.plotly_chart(
            stacked_bar_chart(
                special,
                "tournament_name",
                ["penalty_goals", "own_goals"],
                "Penalty and own-goal trends",
                {"tournament_name": "Tournament"},
            ),
            use_container_width=True,
        )

    st.subheader("Top scoring minutes")
    dataframe_with_download(top_minutes, "top scoring minutes", "top_scoring_minutes.csv")
