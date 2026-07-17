from __future__ import annotations

import pandas as pd

from fifa_world_cup_player_analytics.features.build_features import validate_feature_tables
from fifa_world_cup_player_analytics.features.common import (
    safe_divide,
    validate_no_unsupported_columns,
)
from fifa_world_cup_player_analytics.features.event_features import classify_event_period
from fifa_world_cup_player_analytics.features.match_features import (
    build_match_analytics,
    classify_match_result,
)
from fifa_world_cup_player_analytics.features.player_features import build_player_tournament_summary
from fifa_world_cup_player_analytics.features.team_features import (
    build_team_tournament_summary,
    reconcile_team_goals,
)
from fifa_world_cup_player_analytics.features.tournament_features import build_tournament_summary


def test_match_result_classification() -> None:
    assert classify_match_result(pd.Series({"result": "home team win"})) == "home_win"
    assert classify_match_result(pd.Series({"result": "draw"})) == "draw"
    assert classify_match_result(pd.Series({"result": "away team win"})) == "away_win"


def test_team_win_draw_loss_aggregation() -> None:
    team_appearances = pd.DataFrame(
        {
            "tournament_id": ["WC-1", "WC-1"],
            "tournament_name": ["Cup", "Cup"],
            "team_id": ["T-1", "T-1"],
            "team_name": ["A", "A"],
            "team_code": ["AAA", "AAA"],
            "match_id": ["M-1", "M-2"],
            "win": [True, False],
            "draw": [False, True],
            "lose": [False, False],
            "goals_for": [2, 1],
            "goals_against": [0, 1],
            "goal_differential": [2, 0],
        }
    )
    standings = pd.DataFrame({"tournament_id": ["WC-1"], "team_id": ["T-1"], "position": [1]})

    summary = build_team_tournament_summary(team_appearances, standings)

    assert int(summary.loc[0, "matches_played"]) == 2
    assert int(summary.loc[0, "wins"]) == 1
    assert int(summary.loc[0, "draws"]) == 1
    assert int(summary.loc[0, "points"]) == 4


def test_goals_for_and_against_reconciliation() -> None:
    team_appearances = pd.DataFrame(
        {
            "match_id": ["M-1", "M-1"],
            "goals_for": [2, 1],
            "goals_against": [1, 2],
        }
    )

    assert reconcile_team_goals(team_appearances) == []


def test_player_goal_and_card_aggregation() -> None:
    appearances = pd.DataFrame(
        {
            "tournament_id": ["WC-1"],
            "tournament_name": ["Cup"],
            "team_id": ["T-1"],
            "team_name": ["A"],
            "team_code": ["AAA"],
            "player_id": ["P-1"],
            "family_name": ["Player"],
            "given_name": ["One"],
            "match_id": ["M-1"],
            "starter": [True],
            "substitute": [False],
        }
    )
    goals = pd.DataFrame(
        {
            "tournament_id": ["WC-1", "WC-1"],
            "tournament_name": ["Cup", "Cup"],
            "team_id": ["T-1", "T-1"],
            "team_name": ["A", "A"],
            "team_code": ["AAA", "AAA"],
            "player_team_id": ["T-1", "T-1"],
            "player_team_name": ["A", "A"],
            "player_team_code": ["AAA", "AAA"],
            "player_id": ["P-1", "P-1"],
            "family_name": ["Player", "Player"],
            "given_name": ["One", "One"],
            "goal_id": ["G-1", "G-2"],
            "match_id": ["M-1", "M-2"],
            "penalty": [True, False],
            "own_goal": [False, True],
            "minute_regulation": [10, 20],
        }
    )
    bookings = pd.DataFrame(
        {
            "tournament_id": ["WC-1"],
            "tournament_name": ["Cup"],
            "team_id": ["T-1"],
            "team_name": ["A"],
            "team_code": ["AAA"],
            "player_id": ["P-1"],
            "family_name": ["Player"],
            "given_name": ["One"],
            "yellow_card": [True],
            "second_yellow_card": [False],
            "red_card": [False],
            "sending_off": [False],
        }
    )

    summary = build_player_tournament_summary(appearances, goals, bookings)

    assert int(summary.loc[0, "goals"]) == 1
    assert int(summary.loc[0, "penalty_goals"]) == 1
    assert int(summary.loc[0, "own_goals"]) == 1
    assert int(summary.loc[0, "yellow_cards"]) == 1


def test_tournament_total_reconciliation() -> None:
    tournaments = pd.DataFrame(
        {
            "tournament_id": ["WC-1"],
            "tournament_name": ["Cup"],
            "year": [2000],
            "host_country": ["Host"],
            "winner": ["A"],
        }
    )
    matches = pd.DataFrame({"tournament_id": ["WC-1", "WC-1"], "match_id": ["M-1", "M-2"]})
    goals = pd.DataFrame({"tournament_id": ["WC-1", "WC-1", "WC-1"], "goal_id": ["G1", "G2", "G3"]})
    teams = pd.DataFrame({"tournament_id": ["WC-1", "WC-1"], "team_id": ["T1", "T2"]})
    squads = pd.DataFrame({"tournament_id": ["WC-1", "WC-1"], "player_id": ["P1", "P2"]})
    standings = pd.DataFrame(
        {
            "tournament_id": ["WC-1", "WC-1"],
            "position": [2, 3],
            "team_name": ["B", "C"],
        }
    )

    summary = build_tournament_summary(tournaments, matches, goals, teams, squads, standings)

    assert int(summary.loc[0, "total_matches"]) == 2
    assert int(summary.loc[0, "total_goals"]) == 3


def test_division_by_zero_handling_preserves_missing() -> None:
    result = safe_divide(pd.Series([1]), pd.Series([0]))

    assert pd.isna(result.iloc[0])


def test_event_period_classification() -> None:
    assert classify_event_period("first half, stoppage time") == "first_half"
    assert classify_event_period("second half") == "second_half"
    assert classify_event_period("extra time, first half") == "extra_time"


def test_match_features_preserve_missing_group_name() -> None:
    matches = pd.DataFrame(
        {
            "tournament_id": ["WC-1"],
            "tournament_name": ["Cup"],
            "match_id": ["M-1"],
            "match_name": ["A vs B"],
            "match_date": ["2000-01-01"],
            "stage_name": ["final"],
            "group_name": [pd.NA],
            "home_team_id": ["T-1"],
            "home_team_name": ["A"],
            "home_team_code": ["AAA"],
            "away_team_id": ["T-2"],
            "away_team_name": ["B"],
            "away_team_code": ["BBB"],
            "home_team_score": [0],
            "away_team_score": [0],
            "result": ["draw"],
            "knockout_stage": [True],
            "extra_time": [False],
            "penalty_shootout": [False],
        }
    )

    out = build_match_analytics(matches)

    assert pd.isna(out.loc[0, "group_name"])


def test_prevention_of_unsupported_metric_creation() -> None:
    df = pd.DataFrame({"team_id": ["T-1"], "xg": [1.2]})

    try:
        validate_no_unsupported_columns(df, "bad_table")
    except ValueError as exc:
        assert "unsupported" in str(exc)
    else:
        raise AssertionError("Expected unsupported metric validation to fail.")


def test_feature_validation_detects_no_issues_for_consistent_minimal_tables() -> None:
    source = {
        "team_appearances": pd.DataFrame(
            {
                "match_id": ["M-1", "M-1"],
                "goals_for": [1, 0],
                "goals_against": [0, 1],
            }
        ),
        "goals": pd.DataFrame({"own_goal": [False]}),
    }
    features = {
        "tournament_summary": pd.DataFrame({"tournament_id": ["WC-1"], "total_goals": [1]}),
        "team_tournament_summary": pd.DataFrame(
            {
                "tournament_id": ["WC-1", "WC-1"],
                "team_id": ["T-1", "T-2"],
                "wins": [1, 0],
                "draws": [0, 0],
                "losses": [0, 1],
                "matches_played": [1, 1],
            }
        ),
        "team_all_time_summary": pd.DataFrame({"team_id": ["T-1", "T-2"]}),
        "player_tournament_summary": pd.DataFrame(
            {"tournament_id": ["WC-1"], "team_id": ["T-1"], "player_id": ["P-1"], "goals": [1]}
        ),
        "player_all_time_summary": pd.DataFrame({"player_id": ["P-1"]}),
        "match_analytics": pd.DataFrame({"match_id": ["M-1"], "total_match_goals": [1]}),
        "goal_events_analytics": pd.DataFrame({"goal_id": ["G-1"]}),
        "discipline_summary": pd.DataFrame(
            {"tournament_id": ["WC-1"], "team_id": ["T-1"], "player_id": ["P-1"]}
        ),
    }

    assert validate_feature_tables(source, features) == []
