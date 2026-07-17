"""Goal, booking, and substitution event features."""

from __future__ import annotations

import pandas as pd


def normalized_event_minute(df: pd.DataFrame) -> pd.Series:
    """Create a normalized event minute from regulation and stoppage-time columns."""
    return df["minute_regulation"].fillna(0) + df["minute_stoppage"].fillna(0)


def classify_event_period(match_period: object) -> str:
    """Classify a detailed match period into first half, second half, extra time, or other."""
    period = str(match_period).lower()
    if "extra time" in period:
        return "extra_time"
    if "first half" in period:
        return "first_half"
    if "second half" in period:
        return "second_half"
    return "other"


def _score_state_flags(match_goals: pd.DataFrame) -> pd.DataFrame:
    """Compute opening, equalizer, and winning-goal flags for one match."""
    ordered = match_goals.sort_values(["minute_regulation", "minute_stoppage", "goal_id"]).copy()
    home_team_id = ordered["home_team_id"].iloc[0]
    away_team_id = ordered["away_team_id"].iloc[0]
    final_home = int(ordered["home_team_score"].iloc[0])
    final_away = int(ordered["away_team_score"].iloc[0])
    final_winner = None
    if final_home > final_away:
        final_winner = home_team_id
    elif final_away > final_home:
        final_winner = away_team_id

    home_score = 0
    away_score = 0
    leaders_after: list[object | None] = []
    opening_goal: list[bool] = []
    equalizer: list[bool] = []
    for _, row in ordered.iterrows():
        before_home = home_score
        before_away = away_score
        scoring_team = row["team_id"]
        if scoring_team == home_team_id:
            home_score += 1
        elif scoring_team == away_team_id:
            away_score += 1

        opening_goal.append(before_home == 0 and before_away == 0)
        equalizer.append(before_home != before_away and home_score == away_score)
        if home_score > away_score:
            leaders_after.append(home_team_id)
        elif away_score > home_score:
            leaders_after.append(away_team_id)
        else:
            leaders_after.append(None)

    winning_goal = [False] * len(ordered)
    if final_winner is not None:
        for idx, leader in enumerate(leaders_after):
            if leader == final_winner and all(
                later == final_winner for later in leaders_after[idx:] if later is not None
            ):
                winning_goal[idx] = True
                break

    ordered["opening_goal"] = opening_goal
    ordered["equalizer"] = equalizer
    ordered["winning_goal"] = winning_goal
    return ordered


def build_goal_events_analytics(goals: pd.DataFrame, matches: pd.DataFrame) -> pd.DataFrame:
    """Create one analytics row per goal event."""
    match_columns = [
        "match_id",
        "home_team_id",
        "away_team_id",
        "home_team_score",
        "away_team_score",
    ]
    df = goals.merge(matches[match_columns], on="match_id", how="left", validate="many_to_one")
    df["normalized_event_minute"] = normalized_event_minute(df)
    df["regulation_period"] = df["match_period"].map(classify_event_period)
    df["stoppage_time"] = df["minute_stoppage"].fillna(0).gt(0)
    if df.empty:
        return df
    scored = [_score_state_flags(group) for _, group in df.groupby("match_id", sort=False)]
    out = pd.concat(scored, ignore_index=True)
    columns = [
        "goal_id",
        "tournament_id",
        "tournament_name",
        "match_id",
        "match_name",
        "match_date",
        "stage_name",
        "group_name",
        "team_id",
        "team_name",
        "team_code",
        "player_id",
        "family_name",
        "given_name",
        "player_team_id",
        "player_team_name",
        "minute_label",
        "minute_regulation",
        "minute_stoppage",
        "normalized_event_minute",
        "match_period",
        "regulation_period",
        "stoppage_time",
        "own_goal",
        "penalty",
        "opening_goal",
        "equalizer",
        "winning_goal",
    ]
    return (
        out[columns]
        .sort_values(["match_id", "normalized_event_minute", "goal_id"])
        .reset_index(drop=True)
    )


def build_discipline_summary(bookings: pd.DataFrame) -> pd.DataFrame:
    """Aggregate card events by tournament, team, and player."""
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
    summary = (
        bookings.groupby(group_cols, dropna=False)
        .agg(
            yellow_cards=("yellow_card", "sum"),
            second_yellow_cards=("second_yellow_card", "sum"),
            red_cards=("red_card", "sum"),
            sending_offs=("sending_off", "sum"),
            booking_events=("booking_id", "count"),
        )
        .reset_index()
    )
    count_cols = [
        "yellow_cards",
        "second_yellow_cards",
        "red_cards",
        "sending_offs",
        "booking_events",
    ]
    summary[count_cols] = summary[count_cols].astype("Int64")
    return summary.sort_values(
        ["tournament_id", "team_name", "family_name", "given_name"]
    ).reset_index(drop=True)
