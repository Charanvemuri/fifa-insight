"""Home / Executive Overview page."""

from __future__ import annotations

import streamlit as st

from dashboard import data_access as data
from dashboard.charts import horizontal_bar_chart, line_chart
from dashboard.components import (
    context_caption,
    insight_box,
    metric_definitions,
    metric_row,
    product_hero,
    render_chart,
    section_divider,
    team_rankings_table,
)
from dashboard.config import (
    APP_DESCRIPTION,
    APP_NAME,
    APP_SUBTITLE,
    APP_VERSION,
    DATASET_ATTRIBUTION,
    DATASET_COVERAGE,
    DATASET_COVERAGE_SHORT,
    TECHNOLOGY_LINE,
)
from dashboard.formatting import format_float, format_int, player_display_name


def executive_overview_insights(
    teams,
    scorers,
    total_goals: object | None,
    average_goals_per_match: object | None,
) -> list[str]:
    """Create deterministic Executive Overview insights from displayed data."""
    insights: list[str] = []
    if not teams.empty and {"team_name", "wins"}.issubset(teams.columns):
        top_team = teams.sort_values("wins", ascending=False).iloc[0]
        insights.append(
            f"{top_team['team_name']} has the most all-time wins among the displayed teams."
        )
    if not scorers.empty and {"player_name", "goals"}.issubset(scorers.columns):
        top_scorer = scorers.sort_values("goals", ascending=False).iloc[0]
        insights.append(
            f"{top_scorer['player_name']} is the leading displayed goal scorer "
            f"with {format_int(top_scorer['goals'])} goals."
        )
    if total_goals is not None:
        insights.append(f"The warehouse contains {format_int(total_goals)} historical goals.")
    if average_goals_per_match is not None:
        insights.append(
            f"The historical average is {format_float(average_goals_per_match)} goals per match."
        )
    return insights


def render() -> None:
    """Render the executive overview page."""
    product_hero(
        APP_NAME,
        APP_SUBTITLE,
        TECHNOLOGY_LINE,
        APP_DESCRIPTION,
        caption=f"Version {APP_VERSION}",
    )

    kpis = data.overall_kpis().iloc[0]
    metric_row(
        [
            ("Total Tournaments", kpis["total_tournaments"], "int"),
            ("Total Matches", kpis["total_matches"], "int"),
            ("Total Goals", kpis["total_goals"], "int"),
            ("Total Players", kpis["total_players"], "int"),
            ("Total Teams", kpis["total_teams"], "int"),
            ("Average Goals per Match", kpis["average_goals_per_match"], "float"),
        ]
    )
    context_caption(DATASET_COVERAGE_SHORT)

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
        render_chart(
            line_chart(
                goals,
                "year",
                "total_goals",
                "Goals by tournament year",
                {"year": "Year", "total_goals": "Goals"},
                color=None,
            ),
        )
    with col2:
        render_chart(
            line_chart(
                goals,
                "year",
                "total_matches",
                "Matches by tournament year",
                {"year": "Year", "total_matches": "Matches"},
            ),
        )

    col3, col4 = st.columns(2)
    with col3:
        render_chart(
            horizontal_bar_chart(
                teams,
                "wins",
                "team_name",
                "Top Teams by Wins",
                {"team_name": "Team", "wins": "Wins"},
                text="wins",
            ),
        )
    with col4:
        render_chart(
            horizontal_bar_chart(
                scorers,
                "goals",
                "player_name",
                "Top Goal Scorers",
                {"player_name": "Player", "goals": "Goals"},
                text="goals",
            ),
        )

    insight_box(
        executive_overview_insights(
            teams,
            scorers,
            kpis["total_goals"],
            kpis["average_goals_per_match"],
        )
    )

    section_divider("All-Time Team Rankings")
    team_rankings_table(teams)

    with st.expander("Data coverage, attribution, and limitations"):
        st.markdown(
            f"- Source: {DATASET_ATTRIBUTION}.\n"
            f"- {DATASET_COVERAGE}\n"
            "- The app does not display unsupported fields such as assists, minutes played, "
            "shots, xG, passes, tackles, or ratings.\n"
            "- Match goals exclude penalty shootout goals; advancement results include "
            "shootout outcomes where applicable."
        )
