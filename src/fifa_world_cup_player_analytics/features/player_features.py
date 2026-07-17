"""Player-level analytics features."""

from __future__ import annotations

import pandas as pd


def build_player_tournament_summary(
    player_appearances: pd.DataFrame,
    goals: pd.DataFrame,
    bookings: pd.DataFrame,
) -> pd.DataFrame:
    """Create one analytics row per player and tournament."""
    group_cols = [
        "tournament_id",
        "tournament_name",
        "team_id",
        "team_name",
        "team_code",
        "player_id",
        "family_name",
        "given_name",
    ]
    appearance_identities = player_appearances[group_cols].drop_duplicates()
    goal_identities = goals.assign(
        team_id=goals["player_team_id"],
        team_name=goals["player_team_name"],
        team_code=goals["player_team_code"],
    )[group_cols].drop_duplicates()
    booking_identities = bookings[group_cols].drop_duplicates()
    base = (
        pd.concat([appearance_identities, goal_identities, booking_identities], ignore_index=True)
        .drop_duplicates()
        .reset_index(drop=True)
    )

    appearances = (
        player_appearances.groupby(group_cols, dropna=False)
        .agg(
            appearances=("match_id", "nunique"),
            starts=("starter", "sum"),
            substitute_appearances=("substitute", "sum"),
        )
        .reset_index()
    )

    goals_for_player_team = goals.assign(
        team_id=goals["player_team_id"],
        team_name=goals["player_team_name"],
        team_code=goals["player_team_code"],
    )
    scoring_goals = goals_for_player_team[~goals_for_player_team["own_goal"].astype(bool)].copy()
    goals_summary = (
        scoring_goals.groupby(["tournament_id", "team_id", "player_id"], dropna=False)
        .agg(
            goals=("goal_id", "count"),
            penalty_goals=("penalty", "sum"),
            matches_scored_in=("match_id", "nunique"),
            first_goal_minute=("minute_regulation", "min"),
            average_goal_minute=("minute_regulation", "mean"),
        )
        .reset_index()
    )
    own_goals = (
        goals_for_player_team[goals_for_player_team["own_goal"].astype(bool)]
        .groupby(["tournament_id", "team_id", "player_id"], dropna=False)
        .agg(own_goals=("goal_id", "count"))
        .reset_index()
    )
    cards = (
        bookings.groupby(["tournament_id", "team_id", "player_id"], dropna=False)
        .agg(
            yellow_cards=("yellow_card", "sum"),
            second_yellow_cards=("second_yellow_card", "sum"),
            red_cards=("red_card", "sum"),
            sending_offs=("sending_off", "sum"),
        )
        .reset_index()
    )

    summary = (
        base.merge(appearances, on=group_cols, how="left", validate="one_to_one")
        .merge(
            goals_summary,
            on=["tournament_id", "team_id", "player_id"],
            how="left",
            validate="one_to_one",
        )
        .merge(
            own_goals,
            on=["tournament_id", "team_id", "player_id"],
            how="left",
            validate="one_to_one",
        )
        .merge(
            cards, on=["tournament_id", "team_id", "player_id"], how="left", validate="one_to_one"
        )
    )
    fill_cols = [
        "goals",
        "penalty_goals",
        "matches_scored_in",
        "own_goals",
        "yellow_cards",
        "second_yellow_cards",
        "red_cards",
        "sending_offs",
    ]
    summary[fill_cols] = summary[fill_cols].fillna(0).astype("Int64")
    summary[["appearances", "starts", "substitute_appearances"]] = (
        summary[["appearances", "starts", "substitute_appearances"]].fillna(0).astype("Int64")
    )
    summary["average_goal_minute"] = summary["average_goal_minute"].round(2)
    summary["tournaments_appeared"] = 1
    return summary.sort_values(
        ["tournament_id", "team_name", "family_name", "given_name"]
    ).reset_index(drop=True)


def build_player_all_time_summary(player_tournament_summary: pd.DataFrame) -> pd.DataFrame:
    """Create one analytics row per player across all tournaments."""
    group_cols = ["player_id", "family_name", "given_name"]
    summary = (
        player_tournament_summary.groupby(group_cols, dropna=False)
        .agg(
            tournaments_appeared=("tournament_id", "nunique"),
            appearances=("appearances", "sum"),
            starts=("starts", "sum"),
            substitute_appearances=("substitute_appearances", "sum"),
            goals=("goals", "sum"),
            penalty_goals=("penalty_goals", "sum"),
            own_goals=("own_goals", "sum"),
            yellow_cards=("yellow_cards", "sum"),
            second_yellow_cards=("second_yellow_cards", "sum"),
            red_cards=("red_cards", "sum"),
            sending_offs=("sending_offs", "sum"),
            matches_scored_in=("matches_scored_in", "sum"),
            first_goal_minute=("first_goal_minute", "min"),
            average_goal_minute=("average_goal_minute", "mean"),
        )
        .reset_index()
    )
    int_cols = [
        "tournaments_appeared",
        "appearances",
        "starts",
        "substitute_appearances",
        "goals",
        "penalty_goals",
        "own_goals",
        "yellow_cards",
        "second_yellow_cards",
        "red_cards",
        "sending_offs",
        "matches_scored_in",
    ]
    summary[int_cols] = summary[int_cols].astype("Int64")
    summary["average_goal_minute"] = summary["average_goal_minute"].round(2)
    return summary.sort_values(["family_name", "given_name", "player_id"]).reset_index(drop=True)
