"""Tournament Intelligence page."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from dashboard import data_access as data
from dashboard.charts import (
    COLOR_PALETTE,
    RESULT_COLORS,
    apply_chart_layout,
    horizontal_bar_chart,
    horizontal_stacked_bar_chart,
)
from dashboard.components import (
    dataframe_with_download,
    insight_box,
    metric_definitions,
    metric_row,
    page_header,
    render_chart,
    section_divider,
)
from dashboard.formatting import format_float, player_display_name

STAGE_ORDER = {
    "group stage": 10,
    "first round": 20,
    "second round": 30,
    "round of 16": 40,
    "quarter-finals": 50,
    "quarterfinals": 50,
    "semi-finals": 60,
    "semifinals": 60,
    "third-place match": 70,
    "final": 80,
}


def _format_stage_name(stage_name: object) -> str:
    """Return a readable tournament stage label."""
    if stage_name is None:
        return "Unknown stage"
    text = str(stage_name).replace("_", " ").replace("-", " ").strip()
    if not text:
        return "Unknown stage"
    replacements = {
        "group stage": "Group Stage",
        "round of 16": "Round of 16",
        "quarter finals": "Quarter-finals",
        "semi finals": "Semi-finals",
        "third place match": "Third-place Match",
        "final": "Final",
    }
    return replacements.get(text.lower(), text.title())


def _stage_sort_value(stage_name: object) -> int:
    """Map stage names to an approximate tournament order."""
    key = str(stage_name).replace("_", " ").lower().strip()
    return STAGE_ORDER.get(key, 999)


def _reset_filters() -> None:
    """Reset Tournament Intelligence filters to sensible defaults."""
    for key in [
        "tournament_category_filter",
        "tournament_selector",
        "tournament_team_filter",
        "show_all_tournament_teams",
    ]:
        st.session_state.pop(key, None)
    st.rerun()


def _selected_id(frame: pd.DataFrame, name_column: str, id_column: str, selected: str) -> str:
    """Return the selected row ID from a display name."""
    return frame.loc[frame[name_column] == selected, id_column].iloc[0]


def _team_results_chart(team_results: pd.DataFrame, show_all_teams: bool) -> go.Figure:
    """Build the team results chart for the selected tournament."""
    if team_results.empty:
        return horizontal_stacked_bar_chart(
            team_results,
            "team_name",
            ["wins", "draws", "losses"],
            "Team Results",
            {"team_name": "Team"},
        )
    chart_df = team_results.sort_values(
        ["wins", "draws", "goal_difference", "goals_for"],
        ascending=[False, False, False, False],
    )
    if not show_all_teams:
        chart_df = chart_df.head(12)
    chart_df = chart_df.sort_values(["wins", "draws"], ascending=[True, True])
    return horizontal_stacked_bar_chart(
        chart_df,
        "team_name",
        ["wins", "draws", "losses"],
        "Team Results",
        {"team_name": "Team", "wins": "Wins", "draws": "Draws", "losses": "Losses"},
        RESULT_COLORS,
    )


def _stage_goals_chart(stage_goals: pd.DataFrame) -> go.Figure:
    """Build a tournament-order goals-by-stage chart."""
    if stage_goals.empty:
        return go.Figure()
    chart_df = stage_goals.assign(
        stage_label=stage_goals["stage_name"].map(_format_stage_name),
        stage_order=stage_goals["stage_name"].map(_stage_sort_value),
    ).sort_values(["stage_order", "stage_label"])
    fig = go.Figure(
        go.Bar(
            x=chart_df["stage_label"],
            y=chart_df["goals"],
            text=chart_df["goals"],
            textposition="outside",
            marker_color=COLOR_PALETTE["goals"],
            hovertemplate="Stage: %{x}<br>Goals: %{y}<extra></extra>",
        )
    )
    fig.update_layout(xaxis_title="Stage", yaxis_title="Goals")
    return apply_chart_layout(fig, "Goals by Stage")


def _scoring_trend_chart(comparison: pd.DataFrame, selected_tournament_id: str) -> go.Figure:
    """Build a scoring trend chart with the selected tournament highlighted."""
    if comparison.empty:
        return go.Figure()
    chart_df = comparison.sort_values("year")
    selected = chart_df[chart_df["tournament_id"] == selected_tournament_id]
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=chart_df["year"],
            y=chart_df["average_goals_per_match"],
            mode="lines+markers",
            name="Average goals per match",
            line={"color": COLOR_PALETTE["trend"], "width": 2},
            marker={"size": 7},
            customdata=chart_df[["tournament_name", "total_goals", "total_matches"]],
            hovertemplate=(
                "%{customdata[0]}<br>"
                "Year: %{x}<br>"
                "Avg goals/match: %{y:.2f}<br>"
                "Goals: %{customdata[1]}<br>"
                "Matches: %{customdata[2]}<extra></extra>"
            ),
        )
    )
    if not selected.empty:
        fig.add_trace(
            go.Scatter(
                x=selected["year"],
                y=selected["average_goals_per_match"],
                mode="markers",
                name="Selected tournament",
                marker={"size": 13, "color": COLOR_PALETTE["goals"], "symbol": "diamond"},
                hovertemplate="%{x}<br>Selected: %{y:.2f}<extra></extra>",
            )
        )
    fig.update_layout(
        xaxis_title="Tournament Year",
        yaxis_title="Average Goals per Match",
        xaxis={"tickformat": "d"},
    )
    return apply_chart_layout(fig, "Scoring Trend")


def _tournament_insights(
    team_results: pd.DataFrame,
    stage_goals: pd.DataFrame,
    top_scorers: pd.DataFrame,
    row: pd.Series,
) -> list[str]:
    """Create deterministic insights from currently displayed tournament data."""
    insights: list[str] = []
    if not team_results.empty:
        most_wins = team_results.sort_values(["wins", "draws"], ascending=False).iloc[0]
        highest_scoring = team_results.sort_values("goals_for", ascending=False).iloc[0]
        insights.append(f"{most_wins['team_name']} recorded the most wins.")
        insights.append(f"{highest_scoring['team_name']} scored the most team goals.")
    if not stage_goals.empty:
        top_stage = stage_goals.sort_values("goals", ascending=False).iloc[0]
        insights.append(f"{_format_stage_name(top_stage['stage_name'])} had the most goals.")
    if not top_scorers.empty:
        scorer = top_scorers.sort_values("goals", ascending=False).iloc[0]
        insights.append(
            f"{scorer['player_name']} led the scorer chart with {int(scorer['goals'])} goals."
        )
    insights.append(
        f"The tournament averaged {format_float(row['average_goals_per_match'])} goals per match."
    )
    return insights


def render() -> None:
    """Render tournament intelligence."""
    tournaments = data.tournament_list()
    categories = ["All", *sorted(tournaments["tournament_category"].dropna().unique().tolist())]

    st.sidebar.button("Reset filters", key="reset_tournament_filters", on_click=_reset_filters)
    category = st.sidebar.selectbox(
        "Tournament category",
        categories,
        key="tournament_category_filter",
        help="Filter tournaments by the source-derived men's/women's category.",
    )
    category_filter = None if category == "All" else category
    filtered_tournaments = (
        tournaments
        if category_filter is None
        else tournaments[tournaments["tournament_category"] == category_filter]
    )

    default_tournament_index = max(len(filtered_tournaments) - 1, 0)
    selected_name = st.sidebar.selectbox(
        "Tournament",
        filtered_tournaments["tournament_name"].tolist(),
        index=default_tournament_index,
        key="tournament_selector",
    )
    selected_tournament_id = _selected_id(
        filtered_tournaments,
        "tournament_name",
        "tournament_id",
        selected_name,
    )

    teams = data.team_list(tournament_id=selected_tournament_id)
    team_options = ["All teams", *teams["team_name"].tolist()]
    selected_team = st.sidebar.selectbox(
        "Team filter",
        team_options,
        key="tournament_team_filter",
    )
    selected_team_id = None
    if selected_team != "All teams":
        selected_team_id = _selected_id(teams, "team_name", "team_id", selected_team)
        st.session_state.show_all_tournament_teams = True

    st.sidebar.caption(
        f"Current selection: {selected_name}"
        + (f" • {selected_team}" if selected_team != "All teams" else "")
    )

    summary = data.tournament_summary(tournament_id=selected_tournament_id)
    if summary.empty:
        st.info("No tournament data found for the selected filters.")
        return
    row = summary.iloc[0]
    page_header(
        "Tournament Intelligence",
        "Explore tournament outcomes, scoring patterns, team performance, and top scorers.",
        context=f"Selected tournament: {selected_name}",
    )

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
            lambda scorer: player_display_name(scorer["given_name"], scorer["family_name"]),
            axis=1,
        )
    )
    comparison = data.tournament_summary(category=category_filter)

    show_all_teams = st.checkbox(
        "Display all teams in Team Results",
        value=selected_team_id is not None,
        disabled=selected_team_id is not None,
        key="show_all_tournament_teams",
        help="The default chart shows the top teams by wins and draws.",
    )

    section_divider("Tournament Charts")
    col1, col2 = st.columns([1.15, 1])
    with col1:
        render_chart(_team_results_chart(team_results, show_all_teams))
    with col2:
        render_chart(_stage_goals_chart(stage_goals))

    col3, col4 = st.columns([1, 1])
    with col3:
        render_chart(
            horizontal_bar_chart(
                top_scorers,
                "goals",
                "player_name",
                "Top Scorers",
                {"player_name": "Player", "goals": "Goals", "team_name": "Team"},
                hover_data=["team_name", "goals"],
                text="goals",
            )
        )
    with col4:
        render_chart(_scoring_trend_chart(comparison, selected_tournament_id))

    insight_box(_tournament_insights(team_results, stage_goals, top_scorers, row))

    section_divider("Tournament Team Table")
    dataframe_with_download(team_results, "tournament team results", "tournament_team_results.csv")
