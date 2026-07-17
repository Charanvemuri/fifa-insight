"""Match Intelligence page."""

from __future__ import annotations

import streamlit as st

from dashboard import data_access as data
from dashboard.charts import bar_chart, grouped_bar_chart, line_chart
from dashboard.components import dataframe_with_download, metric_definitions, metric_row, page_title


def _selected_id(frame, name_column: str, id_column: str, selected: str) -> str | None:
    if selected.startswith("All"):
        return None
    return frame.loc[frame[name_column] == selected, id_column].iloc[0]


def render() -> None:
    """Render Match Intelligence."""
    page_title("Match Intelligence", "Filter and inspect match-level scoring, outcomes, and flags.")
    st.caption(
        "Venue, attendance, and referee fields are not available in the current SQLite warehouse."
    )

    tournaments = data.tournament_list()
    tournament_names = ["All tournaments", *tournaments["tournament_name"].tolist()]
    selected_tournament = st.sidebar.selectbox("Tournament", tournament_names)
    tournament_id = _selected_id(
        tournaments, "tournament_name", "tournament_id", selected_tournament
    )

    options = data.match_filter_options()
    stage_names = ["All stages", *options["stages"]["stage_name"].tolist()]
    selected_stage = st.sidebar.selectbox("Stage", stage_names)
    stage = None if selected_stage == "All stages" else selected_stage

    home_names = ["All home teams", *options["home_teams"]["team_name"].tolist()]
    away_names = ["All away teams", *options["away_teams"]["team_name"].tolist()]
    home_team_id = _selected_id(
        options["home_teams"], "team_name", "team_id", st.sidebar.selectbox("Home team", home_names)
    )
    away_team_id = _selected_id(
        options["away_teams"], "team_name", "team_id", st.sidebar.selectbox("Away team", away_names)
    )

    result_types = ["All results", *options["result_types"]["result_type"].tolist()]
    selected_result = st.sidebar.selectbox("Result type", result_types)
    result_type = None if selected_result == "All results" else selected_result

    high_scoring = st.sidebar.checkbox("High-scoring matches only")
    extra_time = st.sidebar.checkbox("Extra-time matches only")
    shootout = st.sidebar.checkbox("Penalty-shootout matches only")

    matches = data.filtered_matches(
        tournament_id=tournament_id,
        stage_name=stage,
        home_team_id=home_team_id,
        away_team_id=away_team_id,
        result_type=result_type,
        high_scoring=True if high_scoring else None,
        extra_time=True if extra_time else None,
        penalty_shootout=True if shootout else None,
    )
    if matches.empty:
        st.info("No matches satisfy the current filters.")
        return

    metric_row(
        [
            ("Matches", len(matches), "int"),
            ("Goals", matches["total_match_goals"].sum(), "int"),
            ("Avg goals", matches["total_match_goals"].mean(), "float"),
            ("High scoring", matches["high_scoring_match"].sum(), "int"),
            ("Extra time", matches["extra_time_flag"].sum(), "int"),
            ("Shootouts", matches["penalty_shootout_flag"].sum(), "int"),
        ]
    )
    metric_definitions(
        {
            "High-scoring match": "A Phase 5 flag where total match goals are at least 5.",
            "Shootouts": (
                "Penalty shootout flag from match analytics. "
                "Shootout goals are excluded from match goals."
            ),
        }
    )

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            bar_chart(
                data.goals_by_stage(tournament_id)
                if tournament_id
                else matches.groupby("stage_name", as_index=False)["total_match_goals"]
                .sum()
                .rename(columns={"total_match_goals": "goals"}),
                "stage_name",
                "goals",
                "Goals by stage",
                {"stage_name": "Stage", "goals": "Goals"},
            ),
            use_container_width=True,
        )
    with col2:
        st.plotly_chart(
            bar_chart(
                data.match_result_distribution(tournament_id),
                "result_type",
                "matches",
                "Match-result distribution",
                {"result_type": "Result", "matches": "Matches"},
            ),
            use_container_width=True,
        )

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(
            bar_chart(
                data.highest_scoring_matches(tournament_id),
                "match_name",
                "total_match_goals",
                "Highest-scoring matches",
                {"match_name": "Match", "total_match_goals": "Goals"},
            ),
            use_container_width=True,
        )
    with col4:
        st.plotly_chart(
            line_chart(
                data.goals_by_tournament(),
                "year",
                "average_goals_per_match",
                "Average goals by tournament",
                {"year": "Year", "average_goals_per_match": "Average goals"},
            ),
            use_container_width=True,
        )

    col5, col6 = st.columns(2)
    with col5:
        st.plotly_chart(
            grouped_bar_chart(
                data.home_away_scoring(tournament_id),
                "tournament_name",
                ["home_goals", "away_goals"],
                "Home versus away scoring",
                {"tournament_name": "Tournament"},
            ),
            use_container_width=True,
        )
    with col6:
        st.info(
            "Attendance by tournament is not available because attendance fields are "
            "not present in the Phase 6 warehouse."
        )

    visible_cols = [
        "match_date",
        "tournament_name",
        "stage_name",
        "match_name",
        "home_team_score",
        "away_team_score",
        "total_match_goals",
        "result_type",
        "extra_time_flag",
        "penalty_shootout_flag",
        "high_scoring_match",
    ]
    st.subheader("Filtered match table")
    dataframe_with_download(matches[visible_cols], "filtered matches", "filtered_matches.csv")
