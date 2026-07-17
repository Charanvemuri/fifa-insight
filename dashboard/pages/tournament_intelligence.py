"""Tournament Intelligence page."""

from __future__ import annotations

import streamlit as st

from dashboard import data_access as data
from dashboard.charts import bar_chart, grouped_bar_chart, line_chart
from dashboard.components import dataframe_with_download, metric_definitions, metric_row, page_title
from dashboard.formatting import player_display_name


def render() -> None:
    """Render tournament intelligence."""
    page_title(
        "Tournament Intelligence",
        "Compare tournament outcomes, scoring, stages, and team performance.",
    )

    tournaments = data.tournament_list()
    categories = ["All", *sorted(tournaments["tournament_category"].dropna().unique().tolist())]
    category = st.sidebar.selectbox("Tournament category", categories)
    category_filter = None if category == "All" else category
    filtered_tournaments = (
        tournaments
        if category_filter is None
        else tournaments[tournaments["tournament_category"] == category_filter]
    )

    selected_name = st.sidebar.selectbox(
        "Tournament",
        filtered_tournaments["tournament_name"].tolist(),
    )
    selected_tournament_id = filtered_tournaments.loc[
        filtered_tournaments["tournament_name"] == selected_name, "tournament_id"
    ].iloc[0]

    teams = data.team_list(tournament_id=selected_tournament_id)
    team_options = ["All teams", *teams["team_name"].tolist()]
    selected_team = st.sidebar.selectbox("Team", team_options)
    selected_team_id = None
    if selected_team != "All teams":
        selected_team_id = teams.loc[teams["team_name"] == selected_team, "team_id"].iloc[0]

    summary = data.tournament_summary(tournament_id=selected_tournament_id)
    if summary.empty:
        st.info("No tournament data found for the selected filters.")
        return
    row = summary.iloc[0]
    metric_row(
        [
            ("Host", row["host_country"], "text"),
            ("Winner", row["winner"], "text"),
            ("Runner-up", row["runner_up"], "text"),
            ("Matches", row["total_matches"], "int"),
            ("Goals", row["total_goals"], "int"),
            ("Avg goals / match", row["average_goals_per_match"], "float"),
            ("Teams", row["participating_teams"], "int"),
        ]
    )
    metric_definitions(
        {
            "Winner": "Tournament winner from the source tournament summary.",
            "Runner-up": "Team with tournament finishing position 2 where available.",
            "Average goals per match": "Total tournament goals divided by total matches.",
        }
    )

    team_results = data.tournament_team_results(selected_tournament_id, selected_team_id)
    stage_goals = data.goals_by_stage(selected_tournament_id)
    top_scorers = data.top_goal_scorers(limit=10, tournament_id=selected_tournament_id)
    top_scorers = top_scorers.assign(
        player_name=top_scorers.apply(
            lambda row: player_display_name(row["given_name"], row["family_name"]), axis=1
        )
    )
    comparison = data.tournament_summary(category=category_filter)

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            grouped_bar_chart(
                team_results.head(12),
                "team_name",
                ["wins", "draws", "losses"],
                "Team results for selected tournament",
                {"team_name": "Team"},
            ),
            use_container_width=True,
        )
    with col2:
        st.plotly_chart(
            bar_chart(
                stage_goals,
                "stage_name",
                "goals",
                "Goals by stage",
                {"stage_name": "Stage", "goals": "Goals"},
            ),
            use_container_width=True,
        )

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(
            bar_chart(
                top_scorers,
                "player_name",
                "goals",
                "Top scorers in selected tournament",
                {"player_name": "Player", "goals": "Goals"},
            ),
            use_container_width=True,
        )
    with col4:
        st.plotly_chart(
            line_chart(
                comparison,
                "year",
                "average_goals_per_match",
                "Tournament scoring comparison over time",
                {"year": "Year", "average_goals_per_match": "Avg goals per match"},
            ),
            use_container_width=True,
        )

    st.subheader("Tournament team table")
    dataframe_with_download(team_results, "tournament team results", "tournament_team_results.csv")
