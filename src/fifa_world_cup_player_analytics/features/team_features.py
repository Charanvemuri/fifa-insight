"""Team-level analytics features."""

from __future__ import annotations

import pandas as pd

from fifa_world_cup_player_analytics.features.common import safe_divide


def build_team_tournament_summary(
    team_appearances: pd.DataFrame, tournament_standings: pd.DataFrame
) -> pd.DataFrame:
    """Create one analytics row per team and tournament."""
    group_cols = ["tournament_id", "tournament_name", "team_id", "team_name", "team_code"]
    summary = (
        team_appearances.groupby(group_cols, dropna=False)
        .agg(
            matches_played=("match_id", "nunique"),
            wins=("win", "sum"),
            draws=("draw", "sum"),
            losses=("lose", "sum"),
            goals_for=("goals_for", "sum"),
            goals_against=("goals_against", "sum"),
            goal_difference=("goal_differential", "sum"),
            clean_sheets=("goals_against", lambda values: int((values == 0).sum())),
        )
        .reset_index()
    )
    count_cols = [
        "matches_played",
        "wins",
        "draws",
        "losses",
        "goals_for",
        "goals_against",
        "goal_difference",
        "clean_sheets",
    ]
    summary[count_cols] = summary[count_cols].astype("Int64")
    summary["points"] = summary["wins"] * 3 + summary["draws"]
    summary["win_percentage"] = (
        safe_divide(summary["wins"], summary["matches_played"]) * 100
    ).round(2)

    finish = tournament_standings[["tournament_id", "team_id", "position"]].rename(
        columns={"position": "tournament_finish"}
    )
    summary = summary.merge(
        finish, on=["tournament_id", "team_id"], how="left", validate="one_to_one"
    )
    summary["tournament_finish"] = summary["tournament_finish"].astype("Int64")
    return summary.sort_values(["tournament_id", "team_name"]).reset_index(drop=True)


def build_team_all_time_summary(team_tournament_summary: pd.DataFrame) -> pd.DataFrame:
    """Create one analytics row per team across all tournaments."""
    group_cols = ["team_id", "team_name", "team_code"]
    summary = (
        team_tournament_summary.groupby(group_cols, dropna=False)
        .agg(
            tournaments_played=("tournament_id", "nunique"),
            matches_played=("matches_played", "sum"),
            wins=("wins", "sum"),
            draws=("draws", "sum"),
            losses=("losses", "sum"),
            goals_for=("goals_for", "sum"),
            goals_against=("goals_against", "sum"),
            goal_difference=("goal_difference", "sum"),
            points=("points", "sum"),
            clean_sheets=("clean_sheets", "sum"),
            best_finish=("tournament_finish", "min"),
        )
        .reset_index()
    )
    int_cols = [
        "tournaments_played",
        "matches_played",
        "wins",
        "draws",
        "losses",
        "goals_for",
        "goals_against",
        "goal_difference",
        "points",
        "clean_sheets",
        "best_finish",
    ]
    summary[int_cols] = summary[int_cols].astype("Int64")
    summary["win_percentage"] = (
        safe_divide(summary["wins"], summary["matches_played"]) * 100
    ).round(2)
    return summary.sort_values(["team_name"]).reset_index(drop=True)


def reconcile_team_goals(team_appearances: pd.DataFrame) -> list[str]:
    """Validate goals_for/goals_against reconciliation across opposing teams."""
    issues: list[str] = []
    for match_id, group in team_appearances.groupby("match_id"):
        if len(group) != 2:
            issues.append(f"{match_id}: expected 2 team rows, found {len(group)}")
            continue
        first, second = group.iloc[0], group.iloc[1]
        if int(first["goals_for"]) != int(second["goals_against"]):
            issues.append(f"{match_id}: first goals_for does not match second goals_against")
        if int(second["goals_for"]) != int(first["goals_against"]):
            issues.append(f"{match_id}: second goals_for does not match first goals_against")
    return issues
