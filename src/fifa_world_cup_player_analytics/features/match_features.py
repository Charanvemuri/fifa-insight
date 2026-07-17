"""Match-level analytics features."""

from __future__ import annotations

import pandas as pd

HIGH_SCORING_MATCH_THRESHOLD = 5


def classify_match_result(row: pd.Series) -> str:
    """Classify a match result from the home/away result label."""
    result = str(row["result"])
    if result == "home team win":
        return "home_win"
    if result == "away team win":
        return "away_win"
    if result == "draw":
        return "draw"
    raise ValueError(f"Unsupported match result value: {result}")


def tournament_stage_group(stage_name: object) -> str:
    """Group detailed stage names into broader stage families."""
    stage = str(stage_name).lower()
    if "group" in stage or "final round" in stage:
        return "group_or_round_robin"
    if "final" in stage or "quarter" in stage or "semi" in stage or "round of 16" in stage:
        return "knockout"
    return "other"


def build_match_analytics(matches: pd.DataFrame) -> pd.DataFrame:
    """Create one analytics row per match."""
    df = matches.copy()
    match_date = pd.to_datetime(df["match_date"], errors="coerce")
    df["total_match_goals"] = df["home_team_score"] + df["away_team_score"]
    df["result_type"] = df.apply(classify_match_result, axis=1)
    df["goal_difference"] = (df["home_team_score"] - df["away_team_score"]).abs()
    df["clean_sheet_home"] = df["away_team_score"].eq(0)
    df["clean_sheet_away"] = df["home_team_score"].eq(0)
    df["knockout_flag"] = df["knockout_stage"].astype("boolean")
    df["extra_time_flag"] = df["extra_time"].astype("boolean")
    df["penalty_shootout_flag"] = df["penalty_shootout"].astype("boolean")
    df["high_scoring_match"] = df["total_match_goals"].ge(HIGH_SCORING_MATCH_THRESHOLD)
    df["decade"] = (match_date.dt.year // 10 * 10).astype("Int64")
    df["tournament_stage_group"] = df["stage_name"].map(tournament_stage_group)

    columns = [
        "tournament_id",
        "tournament_name",
        "match_id",
        "match_name",
        "match_date",
        "decade",
        "stage_name",
        "group_name",
        "tournament_stage_group",
        "home_team_id",
        "home_team_name",
        "home_team_code",
        "away_team_id",
        "away_team_name",
        "away_team_code",
        "home_team_score",
        "away_team_score",
        "total_match_goals",
        "result_type",
        "goal_difference",
        "clean_sheet_home",
        "clean_sheet_away",
        "knockout_flag",
        "extra_time_flag",
        "penalty_shootout_flag",
        "high_scoring_match",
    ]
    return (
        df[columns].sort_values(["tournament_id", "match_date", "match_id"]).reset_index(drop=True)
    )
