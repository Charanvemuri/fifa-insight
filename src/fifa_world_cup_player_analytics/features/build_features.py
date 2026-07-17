"""Build and validate all Phase 5 analytics-ready tables."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

import pandas as pd

from fifa_world_cup_player_analytics.features.common import (
    ANALYTICS_DIR,
    PROCESSED_DIR,
    ensure_unique_grain,
    read_processed_table,
    validate_no_unsupported_columns,
    write_analytics_table,
)
from fifa_world_cup_player_analytics.features.event_features import (
    build_discipline_summary,
    build_goal_events_analytics,
)
from fifa_world_cup_player_analytics.features.match_features import build_match_analytics
from fifa_world_cup_player_analytics.features.player_features import (
    build_player_all_time_summary,
    build_player_tournament_summary,
)
from fifa_world_cup_player_analytics.features.team_features import (
    build_team_all_time_summary,
    build_team_tournament_summary,
    reconcile_team_goals,
)
from fifa_world_cup_player_analytics.features.tournament_features import build_tournament_summary

LOGGER = logging.getLogger(__name__)


OUTPUT_FILES: dict[str, str] = {
    "tournament_summary": "tournament_summary.csv",
    "team_tournament_summary": "team_tournament_summary.csv",
    "team_all_time_summary": "team_all_time_summary.csv",
    "player_tournament_summary": "player_tournament_summary.csv",
    "player_all_time_summary": "player_all_time_summary.csv",
    "match_analytics": "match_analytics.csv",
    "goal_events_analytics": "goal_events_analytics.csv",
    "discipline_summary": "discipline_summary.csv",
}


def load_processed_tables(processed_dir: Path = PROCESSED_DIR) -> dict[str, pd.DataFrame]:
    """Load only cleaned Phase 4 tables from data/processed."""
    table_names = [
        "bookings",
        "goals",
        "group_standings",
        "matches",
        "player_appearances",
        "players",
        "squads",
        "substitutions",
        "team_appearances",
        "teams",
        "tournament_standings",
        "tournaments",
    ]
    return {table: read_processed_table(processed_dir, table) for table in table_names}


def build_feature_tables(tables: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    """Build all analytics-ready Phase 5 tables."""
    match_analytics = build_match_analytics(tables["matches"])
    tournament_summary = build_tournament_summary(
        tables["tournaments"],
        tables["matches"],
        tables["goals"],
        tables["team_appearances"],
        tables["squads"],
        tables["tournament_standings"],
    )
    team_tournament_summary = build_team_tournament_summary(
        tables["team_appearances"], tables["tournament_standings"]
    )
    team_all_time_summary = build_team_all_time_summary(team_tournament_summary)
    player_tournament_summary = build_player_tournament_summary(
        tables["player_appearances"], tables["goals"], tables["bookings"]
    )
    player_all_time_summary = build_player_all_time_summary(player_tournament_summary)
    goal_events_analytics = build_goal_events_analytics(tables["goals"], tables["matches"])
    discipline_summary = build_discipline_summary(tables["bookings"])
    return {
        "tournament_summary": tournament_summary,
        "team_tournament_summary": team_tournament_summary,
        "team_all_time_summary": team_all_time_summary,
        "player_tournament_summary": player_tournament_summary,
        "player_all_time_summary": player_all_time_summary,
        "match_analytics": match_analytics,
        "goal_events_analytics": goal_events_analytics,
        "discipline_summary": discipline_summary,
    }


def validate_feature_tables(
    source_tables: dict[str, pd.DataFrame], feature_tables: dict[str, pd.DataFrame]
) -> list[str]:
    """Validate feature-table grain, reconciliations, and unsupported columns."""
    issues: list[str] = []
    grains = {
        "tournament_summary": ["tournament_id"],
        "team_tournament_summary": ["tournament_id", "team_id"],
        "team_all_time_summary": ["team_id"],
        "player_tournament_summary": ["tournament_id", "team_id", "player_id"],
        "player_all_time_summary": ["player_id"],
        "match_analytics": ["match_id"],
        "goal_events_analytics": ["goal_id"],
        "discipline_summary": ["tournament_id", "team_id", "player_id"],
    }
    for table_name, df in feature_tables.items():
        try:
            ensure_unique_grain(df, grains[table_name], table_name)
            validate_no_unsupported_columns(df, table_name)
        except ValueError as exc:
            issues.append(str(exc))

    team_summary = feature_tables["team_tournament_summary"]
    wdl_mismatch = team_summary[
        team_summary["wins"] + team_summary["draws"] + team_summary["losses"]
        != team_summary["matches_played"]
    ]
    if not wdl_mismatch.empty:
        issues.append(f"wins + draws + losses mismatch in {len(wdl_mismatch)} team rows")

    for issue in reconcile_team_goals(source_tables["team_appearances"]):
        issues.append(issue)

    player_goals = int(feature_tables["player_tournament_summary"]["goals"].sum())
    source_non_own_goals = int((~source_tables["goals"]["own_goal"].astype(bool)).sum())
    if player_goals != source_non_own_goals:
        issues.append(
            f"player non-own goals ({player_goals}) do not reconcile with goals.csv "
            f"({source_non_own_goals})"
        )

    tournament_goals = int(feature_tables["tournament_summary"]["total_goals"].sum())
    match_goals = int(feature_tables["match_analytics"]["total_match_goals"].sum())
    if tournament_goals != match_goals:
        issues.append(
            f"tournament total goals ({tournament_goals}) do not reconcile with "
            f"match-level total goals ({match_goals})"
        )

    negative_count_columns = [
        "total_matches",
        "total_goals",
        "matches_played",
        "wins",
        "draws",
        "losses",
        "goals",
        "yellow_cards",
        "red_cards",
    ]
    for table_name, df in feature_tables.items():
        for column in negative_count_columns:
            if column in df.columns and (df[column].dropna() < 0).any():
                issues.append(f"{table_name}.{column} contains negative values")
    return issues


def write_feature_tables(
    feature_tables: dict[str, pd.DataFrame], output_dir: Path = ANALYTICS_DIR
) -> None:
    """Write all feature tables to data/processed/analytics."""
    for table_name, df in feature_tables.items():
        LOGGER.info("Writing analytics table %s", OUTPUT_FILES[table_name])
        write_analytics_table(df, output_dir, OUTPUT_FILES[table_name])


def table_catalog(feature_tables: dict[str, pd.DataFrame]) -> list[dict[str, Any]]:
    """Return row counts and grain metadata for generated feature tables."""
    grains = {
        "tournament_summary": "one row per tournament",
        "team_tournament_summary": "one row per team per tournament",
        "team_all_time_summary": "one row per team",
        "player_tournament_summary": "one row per player per team per tournament",
        "player_all_time_summary": "one row per player",
        "match_analytics": "one row per match",
        "goal_events_analytics": "one row per goal event",
        "discipline_summary": "one row per player per team per tournament with bookings",
    }
    return [
        {
            "table": f"{name}.csv",
            "rows": len(df),
            "columns": len(df.columns),
            "grain": grains[name],
        }
        for name, df in feature_tables.items()
    ]
