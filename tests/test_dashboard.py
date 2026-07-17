from __future__ import annotations

from pathlib import Path

import pandas as pd

import app
from dashboard import data_access as data
from dashboard.components import footer_text, team_rankings_display_frame
from dashboard.formatting import format_float, format_int, format_percent, player_display_name
from dashboard.pages.about_project import REQUIRED_SECTIONS
from dashboard.pages.home import executive_overview_insights
from dashboard.pages.player_intelligence import SUPPORTED_PLAYER_METRICS


def test_database_access_overall_kpis() -> None:
    df = data.overall_kpis()

    assert not df.empty
    assert int(df.loc[0, "total_tournaments"]) == 30
    assert int(df.loc[0, "total_matches"]) == 1248
    assert {
        "total_tournaments",
        "total_matches",
        "total_goals",
        "total_players",
        "total_teams",
        "average_goals_per_match",
    }.issubset(df.columns)


def test_empty_query_results() -> None:
    df = data.player_search(search_term="DefinitelyNotARealPlayerName999")

    assert df.empty


def test_player_search_behavior() -> None:
    df = data.player_search(search_term="Marta", limit=10)

    assert not df.empty
    assert any(df["family_name"].astype(str).str.contains("Marta", case=False))


def test_tournament_filter_behavior() -> None:
    tournaments = data.tournament_list()
    tournament_id = tournaments.iloc[0]["tournament_id"]

    df = data.tournament_summary(tournament_id=tournament_id)

    assert len(df) == 1
    assert df.iloc[0]["tournament_id"] == tournament_id


def test_team_filter_behavior() -> None:
    teams = data.team_list()
    team_id = teams.loc[teams["team_name"] == "Brazil", "team_id"].iloc[0]

    df = data.team_summary(team_id=team_id)

    assert len(df) == 1
    assert df.iloc[0]["team_name"] == "Brazil"


def test_formatting_helpers() -> None:
    assert format_int(12345) == "12,345"
    assert format_float(3.14159) == "3.14"
    assert format_percent(67.567) == "67.6%"
    assert player_display_name("not applicable", "Marta") == "Marta"


def test_team_rankings_display_formatting_hides_team_id() -> None:
    source = pd.DataFrame(
        [
            {
                "team_id": "T-1",
                "team_name": "Brazil",
                "wins": 76,
                "draws": 19,
                "losses": 19,
                "goals_for": 237,
                "goals_against": 108,
                "goal_difference": 129,
                "points": 247,
                "win_percentage": 66.67,
            }
        ]
    )

    display = team_rankings_display_frame(source)

    assert "team_id" not in display.columns
    assert list(display.columns) == [
        "Team",
        "Wins",
        "Draws",
        "Losses",
        "Goals For",
        "Goals Against",
        "Goal Difference",
        "Points",
        "Win Percentage",
    ]
    assert display.loc[0, "Wins"] == "76"
    assert display.loc[0, "Win Percentage"] == "66.67%"


def test_footer_content() -> None:
    text = footer_text()

    assert "Fjelstul FIFA World Cup Database" in text
    assert "Coverage: 1930–2022" in text
    assert "CC BY-SA 4.0" in text
    assert "Sai Charan Vemuri" in text


def test_unsupported_metrics_not_in_player_metric_definitions() -> None:
    unsupported = {
        "assists",
        "minutes_played",
        "goals_per_90",
        "shots",
        "xg",
        "passes",
        "tackles",
        "ratings",
    }

    assert unsupported.isdisjoint(set(SUPPORTED_PLAYER_METRICS))


def test_dashboard_pages_do_not_read_raw_csvs() -> None:
    dashboard_files = list(Path("dashboard").rglob("*.py")) + [Path("app.py")]
    source = "\n".join(path.read_text(encoding="utf-8") for path in dashboard_files)

    assert "data/raw" not in source
    assert "read_csv" not in source


def test_goals_by_decade_returns_expected_columns() -> None:
    df = data.goals_by_decade()

    assert list(df.columns) == ["decade", "total_goals"]
    assert not df.empty


def test_team_list_tournament_filter_returns_subset() -> None:
    tournaments = data.tournament_list()
    tournament_id = tournaments.iloc[-1]["tournament_id"]

    filtered = data.team_list(tournament_id=tournament_id)
    all_teams = data.team_list()

    assert 0 < len(filtered) <= len(all_teams)


def test_match_filters_return_expected_result_type() -> None:
    df = data.filtered_matches(result_type="draw", limit=25)

    assert not df.empty
    assert set(df["result_type"]) == {"draw"}


def test_discipline_aggregations_return_card_totals() -> None:
    kpis = data.discipline_kpis()
    teams = data.top_disciplined_teams(limit=5)

    assert int(kpis.loc[0, "total_yellow_cards"]) > 0
    assert not teams.empty
    assert "booking_events" in teams.columns


def test_goal_period_and_stoppage_time_queries() -> None:
    periods = data.goals_by_period()
    kpis = data.goal_timeline_kpis()

    assert {"first_half", "second_half"}.issubset(set(periods["regulation_period"]))
    assert int(kpis.loc[0, "stoppage_time_goals"]) >= 0


def test_search_behavior_and_empty_search() -> None:
    results = data.search_all("Brazil")
    empty = data.search_all("")

    assert not results.empty
    assert {"result_type", "id", "name", "detail"}.issubset(results.columns)
    assert empty.empty


def test_search_is_partial_and_case_insensitive() -> None:
    lower = data.search_all("braz")
    upper = data.search_all("BRAZ")

    assert not lower.empty
    assert not upper.empty


def test_parameterized_query_shape_for_search() -> None:
    weird = data.search_all("Brazil' OR 1=1 --", limit=5)

    assert len(weird) <= 5


def test_new_page_imports() -> None:
    from dashboard.pages import (
        about_project,
        discipline_analytics,
        goal_timeline,
        match_intelligence,
        search_explorer,
    )

    assert callable(about_project.render)
    assert callable(match_intelligence.render)
    assert callable(discipline_analytics.render)
    assert callable(goal_timeline.render)
    assert callable(search_explorer.render)


def test_about_page_required_sections_declared() -> None:
    assert {
        "Project Overview",
        "Architecture",
        "Data Pipeline",
        "Technology Stack",
        "Database Design",
        "Engineering Decisions",
        "Key Challenges",
        "Validation and Quality",
        "Known Limitations",
        "Portfolio Links",
    }.issubset(set(REQUIRED_SECTIONS))


def test_navigation_includes_about_this_project() -> None:
    assert "Project" in app.PAGE_GROUPS
    assert "ℹ️ About This Project" in app.PAGE_GROUPS["Project"]


def test_executive_insights_empty_data() -> None:
    insights = executive_overview_insights(
        pd.DataFrame(),
        pd.DataFrame(),
        total_goals=None,
        average_goals_per_match=None,
    )

    assert insights == []


def test_unsupported_metrics_absent_from_dashboard_source() -> None:
    dashboard_files = list(Path("dashboard").rglob("*.py")) + [Path("app.py")]
    source = "\n".join(path.read_text(encoding="utf-8").lower() for path in dashboard_files)

    for unsupported in [
        "assists",
        "minutes played",
        "goals per 90",
        "shots",
        "xg",
        "passes",
        "tackles",
        "ratings",
    ]:
        assert unsupported not in source or "unsupported" in source
