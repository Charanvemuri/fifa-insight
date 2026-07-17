"""Tournament-level analytics features."""

from __future__ import annotations

import pandas as pd

from fifa_world_cup_player_analytics.features.common import safe_divide


def build_tournament_summary(
    tournaments: pd.DataFrame,
    matches: pd.DataFrame,
    goals: pd.DataFrame,
    team_appearances: pd.DataFrame,
    squads: pd.DataFrame,
    tournament_standings: pd.DataFrame,
) -> pd.DataFrame:
    """Create one analytics row per tournament."""
    base = tournaments[
        ["tournament_id", "tournament_name", "year", "host_country", "winner"]
    ].copy()

    match_counts = matches.groupby("tournament_id").agg(total_matches=("match_id", "nunique"))
    goal_counts = goals.groupby("tournament_id").agg(total_goals=("goal_id", "count"))
    team_counts = team_appearances.groupby("tournament_id").agg(
        participating_teams=("team_id", "nunique")
    )
    player_counts = squads.groupby("tournament_id").agg(total_players=("player_id", "nunique"))

    finish = tournament_standings.pivot_table(
        index="tournament_id", columns="position", values="team_name", aggfunc="first"
    ).rename(columns={2: "runner_up", 3: "third_place"})
    finish = finish[[column for column in ["runner_up", "third_place"] if column in finish.columns]]

    summary = (
        base.merge(match_counts, on="tournament_id", how="left", validate="one_to_one")
        .merge(goal_counts, on="tournament_id", how="left", validate="one_to_one")
        .merge(team_counts, on="tournament_id", how="left", validate="one_to_one")
        .merge(player_counts, on="tournament_id", how="left", validate="one_to_one")
        .merge(finish, on="tournament_id", how="left", validate="one_to_one")
    )
    for column in ["total_matches", "total_goals", "participating_teams", "total_players"]:
        summary[column] = summary[column].fillna(0).astype("Int64")
    summary["average_goals_per_match"] = safe_divide(
        summary["total_goals"], summary["total_matches"]
    )
    return summary.sort_values("year").reset_index(drop=True)
