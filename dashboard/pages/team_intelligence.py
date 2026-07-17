"""Team Intelligence page."""

from __future__ import annotations

import streamlit as st

from dashboard import data_access as data
from dashboard.charts import bar_chart, grouped_bar_chart, line_chart, scatter_chart
from dashboard.components import dataframe_with_download, metric_definitions, metric_row, page_title


def render() -> None:
    """Render team intelligence."""
    page_title(
        "Team Intelligence",
        "Inspect all-time and tournament-level team performance from the SQLite warehouse.",
    )

    teams = data.team_list()
    selected_team = st.sidebar.selectbox("Team", teams["team_name"].tolist())
    team_id = teams.loc[teams["team_name"] == selected_team, "team_id"].iloc[0]

    tournaments = data.tournament_list()
    tournament_options = ["All tournaments", *tournaments["tournament_name"].tolist()]
    selected_tournament = st.sidebar.selectbox("Tournament filter", tournament_options)
    tournament_id = None
    if selected_tournament != "All tournaments":
        tournament_id = tournaments.loc[
            tournaments["tournament_name"] == selected_tournament, "tournament_id"
        ].iloc[0]

    summary = data.team_summary(team_id=team_id, tournament_id=tournament_id)
    if summary.empty:
        st.info("No team data is available for the selected filters.")
        return
    row = summary.iloc[0]
    metric_row(
        [
            ("Matches", row["matches_played"], "int"),
            ("Wins", row["wins"], "int"),
            ("Draws", row["draws"], "int"),
            ("Losses", row["losses"], "int"),
            ("Goals for", row["goals_for"], "int"),
            ("Goals against", row["goals_against"], "int"),
            ("Goal diff", row["goal_difference"], "int"),
            ("Win %", row["win_percentage"], "float"),
        ]
    )
    metric_definitions(
        {
            "Win percentage": "Wins divided by matches played.",
            "Goals for/against": "Match goals excluding penalty shootout goals.",
            "Tournament appearances": "Distinct tournaments in team tournament summaries.",
        }
    )

    history = data.team_history(team_id)
    top_teams = data.top_team_comparison(limit=10)

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            grouped_bar_chart(
                history,
                "tournament_name",
                ["wins", "draws", "losses"],
                "Results by tournament",
                {"tournament_name": "Tournament"},
            ),
            use_container_width=True,
        )
    with col2:
        st.plotly_chart(
            scatter_chart(
                history,
                "goals_for",
                "goals_against",
                "Goals for versus goals against",
                {"goals_for": "Goals for", "goals_against": "Goals against"},
                hover_name="tournament_name",
            ),
            use_container_width=True,
        )

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(
            line_chart(
                history,
                "year",
                "win_percentage",
                "Win percentage trend",
                {"year": "Year", "win_percentage": "Win percentage"},
            ),
            use_container_width=True,
        )
    with col4:
        st.plotly_chart(
            bar_chart(
                top_teams,
                "team_name",
                "wins",
                "Top teams comparison",
                {"team_name": "Team", "wins": "Wins"},
            ),
            use_container_width=True,
        )

    st.subheader("Tournament-level history")
    dataframe_with_download(history, "team history", "team_history.csv")
