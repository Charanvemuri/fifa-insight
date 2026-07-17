"""Home / Executive Overview page."""

from __future__ import annotations

import streamlit as st

from dashboard import data_access as data
from dashboard.charts import bar_chart, line_chart
from dashboard.components import dataframe_with_download, metric_definitions, metric_row, page_title
from dashboard.config import APP_TAGLINE, DATASET_ATTRIBUTION, DATASET_COVERAGE
from dashboard.formatting import player_display_name


def render() -> None:
    """Render the executive overview page."""
    page_title(
        "Executive Overview",
        "A high-level view of World Cup tournaments, teams, players, goals, and match history.",
    )
    st.markdown(APP_TAGLINE)

    kpis = data.overall_kpis().iloc[0]
    metric_row(
        [
            ("Tournaments", kpis["total_tournaments"], "int"),
            ("Matches", kpis["total_matches"], "int"),
            ("Goals", kpis["total_goals"], "int"),
            ("Teams", kpis["total_teams"], "int"),
            ("Players", kpis["total_players"], "int"),
            ("Avg goals / match", kpis["average_goals_per_match"], "float"),
        ]
    )

    metric_definitions(
        {
            "Average goals per match": (
                "Total goals divided by total matches. "
                "Shootout penalties are excluded from match goals."
            ),
            "Players": "Distinct player IDs available in the analytics warehouse.",
            "Teams": "Distinct historical team IDs preserved from the source.",
        }
    )

    goals = data.goals_by_tournament()
    teams = data.top_teams(limit=10)
    scorers = data.top_goal_scorers(limit=10)
    scorers = scorers.assign(
        player_name=scorers.apply(
            lambda row: player_display_name(row["given_name"], row["family_name"]), axis=1
        )
    )

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            line_chart(
                goals,
                "year",
                "total_goals",
                "Goals by tournament year",
                {"year": "Year", "total_goals": "Goals"},
            ),
            use_container_width=True,
        )
    with col2:
        st.plotly_chart(
            line_chart(
                goals,
                "year",
                "total_matches",
                "Matches by tournament year",
                {"year": "Year", "total_matches": "Matches"},
            ),
            use_container_width=True,
        )

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(
            bar_chart(
                teams,
                "team_name",
                "wins",
                "Top 10 all-time teams by wins",
                {"team_name": "Team", "wins": "Wins"},
            ),
            use_container_width=True,
        )
    with col4:
        st.plotly_chart(
            bar_chart(
                scorers,
                "player_name",
                "goals",
                "Top 10 all-time goal scorers",
                {"player_name": "Player", "goals": "Goals"},
            ),
            use_container_width=True,
        )

    st.subheader("Top teams")
    dataframe_with_download(teams, "top teams", "top_teams.csv")

    with st.expander("Data coverage, attribution, and limitations"):
        st.markdown(
            f"- Source: {DATASET_ATTRIBUTION}.\n"
            f"- {DATASET_COVERAGE}\n"
            "- The app does not display unsupported fields such as assists, minutes played, "
            "shots, xG, passes, tackles, or ratings.\n"
            "- Match goals exclude penalty shootout goals; advancement results include "
            "shootout outcomes where applicable."
        )
