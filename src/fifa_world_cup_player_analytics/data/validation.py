"""Validation helpers for the FIFA Insight Version 1 source tables."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pandas as pd

V1_TABLES: tuple[str, ...] = (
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
)

REQUIRED_COLUMNS: dict[str, tuple[str, ...]] = {
    "bookings": (
        "key_id",
        "booking_id",
        "tournament_id",
        "match_id",
        "match_date",
        "stage_name",
        "team_id",
        "player_id",
        "minute_label",
        "minute_regulation",
        "minute_stoppage",
        "match_period",
        "yellow_card",
        "red_card",
        "second_yellow_card",
        "sending_off",
    ),
    "goals": (
        "key_id",
        "goal_id",
        "tournament_id",
        "match_id",
        "match_date",
        "stage_name",
        "team_id",
        "player_id",
        "player_team_id",
        "minute_label",
        "minute_regulation",
        "minute_stoppage",
        "match_period",
        "own_goal",
        "penalty",
    ),
    "group_standings": (
        "key_id",
        "tournament_id",
        "stage_name",
        "group_name",
        "position",
        "team_id",
        "played",
        "wins",
        "draws",
        "losses",
        "goals_for",
        "goals_against",
        "goal_difference",
        "points",
        "advanced",
    ),
    "matches": (
        "key_id",
        "tournament_id",
        "match_id",
        "match_date",
        "stage_name",
        "home_team_id",
        "away_team_id",
        "home_team_score",
        "away_team_score",
        "result",
    ),
    "player_appearances": (
        "key_id",
        "tournament_id",
        "match_id",
        "match_date",
        "team_id",
        "player_id",
        "shirt_number",
        "position_name",
        "position_code",
        "starter",
        "substitute",
    ),
    "players": (
        "key_id",
        "player_id",
        "family_name",
        "given_name",
        "birth_date",
        "female",
        "goal_keeper",
        "defender",
        "midfielder",
        "forward",
        "count_tournaments",
    ),
    "squads": (
        "key_id",
        "tournament_id",
        "team_id",
        "player_id",
        "shirt_number",
        "position_name",
        "position_code",
    ),
    "substitutions": (
        "key_id",
        "substitution_id",
        "tournament_id",
        "match_id",
        "match_date",
        "team_id",
        "player_id",
        "minute_label",
        "minute_regulation",
        "minute_stoppage",
        "match_period",
        "going_off",
        "coming_on",
    ),
    "team_appearances": (
        "key_id",
        "tournament_id",
        "match_id",
        "match_date",
        "team_id",
        "opponent_id",
        "goals_for",
        "goals_against",
        "goal_differential",
        "result",
        "win",
        "lose",
        "draw",
    ),
    "teams": ("key_id", "team_id", "team_name", "team_code", "mens_team", "womens_team"),
    "tournament_standings": (
        "key_id",
        "tournament_id",
        "position",
        "team_id",
    ),
    "tournaments": (
        "key_id",
        "tournament_id",
        "tournament_name",
        "year",
        "start_date",
        "end_date",
        "host_country",
        "winner",
        "count_teams",
    ),
}

PRIMARY_KEYS: dict[str, tuple[str, ...]] = {
    "bookings": ("booking_id",),
    "goals": ("goal_id",),
    "matches": ("match_id",),
    "players": ("player_id",),
    "substitutions": ("substitution_id",),
    "teams": ("team_id",),
    "tournaments": ("tournament_id",),
}

FOREIGN_KEYS: dict[str, tuple[tuple[str, str, str], ...]] = {
    "bookings": (
        ("tournament_id", "tournaments", "tournament_id"),
        ("match_id", "matches", "match_id"),
        ("team_id", "teams", "team_id"),
        ("player_id", "players", "player_id"),
    ),
    "goals": (
        ("tournament_id", "tournaments", "tournament_id"),
        ("match_id", "matches", "match_id"),
        ("team_id", "teams", "team_id"),
        ("player_team_id", "teams", "team_id"),
        ("player_id", "players", "player_id"),
    ),
    "group_standings": (
        ("tournament_id", "tournaments", "tournament_id"),
        ("team_id", "teams", "team_id"),
    ),
    "matches": (
        ("tournament_id", "tournaments", "tournament_id"),
        ("home_team_id", "teams", "team_id"),
        ("away_team_id", "teams", "team_id"),
    ),
    "player_appearances": (
        ("tournament_id", "tournaments", "tournament_id"),
        ("match_id", "matches", "match_id"),
        ("team_id", "teams", "team_id"),
        ("player_id", "players", "player_id"),
    ),
    "squads": (
        ("tournament_id", "tournaments", "tournament_id"),
        ("team_id", "teams", "team_id"),
        ("player_id", "players", "player_id"),
    ),
    "substitutions": (
        ("tournament_id", "tournaments", "tournament_id"),
        ("match_id", "matches", "match_id"),
        ("team_id", "teams", "team_id"),
        ("player_id", "players", "player_id"),
    ),
    "team_appearances": (
        ("tournament_id", "tournaments", "tournament_id"),
        ("match_id", "matches", "match_id"),
        ("team_id", "teams", "team_id"),
        ("opponent_id", "teams", "team_id"),
    ),
    "tournament_standings": (
        ("tournament_id", "tournaments", "tournament_id"),
        ("team_id", "teams", "team_id"),
    ),
}

DATE_COLUMNS: dict[str, tuple[str, ...]] = {
    "bookings": ("match_date",),
    "goals": ("match_date",),
    "matches": ("match_date",),
    "player_appearances": ("match_date",),
    "players": ("birth_date",),
    "substitutions": ("match_date",),
    "team_appearances": ("match_date",),
    "tournaments": ("start_date", "end_date"),
}

NUMERIC_COLUMNS: dict[str, tuple[str, ...]] = {
    "bookings": ("key_id", "shirt_number", "minute_regulation", "minute_stoppage"),
    "goals": ("key_id", "shirt_number", "minute_regulation", "minute_stoppage"),
    "group_standings": (
        "key_id",
        "stage_number",
        "position",
        "played",
        "wins",
        "draws",
        "losses",
        "goals_for",
        "goals_against",
        "goal_difference",
        "points",
    ),
    "matches": (
        "key_id",
        "home_team_score",
        "away_team_score",
        "home_team_score_margin",
        "away_team_score_margin",
        "home_team_score_penalties",
        "away_team_score_penalties",
    ),
    "player_appearances": ("key_id", "shirt_number"),
    "players": ("key_id", "count_tournaments"),
    "squads": ("key_id", "shirt_number"),
    "substitutions": ("key_id", "shirt_number", "minute_regulation", "minute_stoppage"),
    "team_appearances": (
        "key_id",
        "goals_for",
        "goals_against",
        "goal_differential",
        "penalties_for",
        "penalties_against",
    ),
    "teams": ("key_id",),
    "tournament_standings": ("key_id", "position"),
    "tournaments": ("key_id", "year", "count_teams"),
}

BOOLEAN_COLUMNS: dict[str, tuple[str, ...]] = {
    "bookings": (
        "home_team",
        "away_team",
        "yellow_card",
        "red_card",
        "second_yellow_card",
        "sending_off",
    ),
    "goals": ("home_team", "away_team", "own_goal", "penalty"),
    "group_standings": ("advanced",),
    "matches": (
        "group_stage",
        "knockout_stage",
        "replayed",
        "replay",
        "extra_time",
        "penalty_shootout",
        "home_team_win",
        "away_team_win",
        "draw",
    ),
    "player_appearances": ("home_team", "away_team", "starter", "substitute"),
    "players": ("female", "goal_keeper", "defender", "midfielder", "forward"),
    "substitutions": ("home_team", "away_team", "going_off", "coming_on"),
    "team_appearances": (
        "group_stage",
        "knockout_stage",
        "replayed",
        "replay",
        "home_team",
        "away_team",
        "extra_time",
        "penalty_shootout",
        "win",
        "lose",
        "draw",
    ),
    "teams": ("mens_team", "womens_team"),
    "tournaments": (
        "host_won",
        "group_stage",
        "second_group_stage",
        "final_round",
        "round_of_16",
        "quarter_finals",
        "semi_finals",
        "third_place_match",
        "final",
    ),
}

CATEGORICAL_VALUES: dict[str, dict[str, set[str]]] = {
    "matches": {"result": {"home team win", "away team win", "draw"}},
    "team_appearances": {"result": {"win", "lose", "draw"}},
}

NON_NEGATIVE_NUMERIC_COLUMNS: dict[str, tuple[str, ...]] = {
    table: tuple(
        col
        for col in cols
        if col
        not in {
            "goal_difference",
            "goal_differential",
            "home_team_score_margin",
            "away_team_score_margin",
        }
    )
    for table, cols in NUMERIC_COLUMNS.items()
}


@dataclass
class TableValidationResult:
    """Validation findings for one table."""

    table: str
    rows: int
    columns: int
    missing_required_columns: list[str] = field(default_factory=list)
    duplicate_rows: int = 0
    primary_key_issues: list[str] = field(default_factory=list)
    missing_values: dict[str, dict[str, float]] = field(default_factory=dict)
    invalid_numeric_values: dict[str, int] = field(default_factory=dict)
    invalid_years: int = 0
    malformed_dates: dict[str, int] = field(default_factory=dict)
    inconsistent_categories: dict[str, dict[str, int]] = field(default_factory=dict)
    foreign_key_issues: list[str] = field(default_factory=list)

    @property
    def has_issues(self) -> bool:
        """Return whether any validation issue was recorded."""
        return any(
            (
                self.missing_required_columns,
                self.duplicate_rows,
                self.primary_key_issues,
                self.invalid_numeric_values,
                self.invalid_years,
                self.malformed_dates,
                self.inconsistent_categories,
                self.foreign_key_issues,
            )
        )


def read_csv(path: Path) -> pd.DataFrame:
    """Read a raw CSV file without mutating source data."""
    return pd.read_csv(path)


def validate_required_columns(
    df: pd.DataFrame, required_columns: tuple[str, ...] | list[str]
) -> list[str]:
    """Return required columns that are absent from a dataframe."""
    return [column for column in required_columns if column not in df.columns]


def count_duplicate_rows(df: pd.DataFrame) -> int:
    """Count exact duplicate rows."""
    return int(df.duplicated().sum())


def validate_primary_key(df: pd.DataFrame, key_columns: tuple[str, ...]) -> list[str]:
    """Validate non-null uniqueness for primary-key candidate columns."""
    issues: list[str] = []
    missing = validate_required_columns(df, key_columns)
    if missing:
        return [f"Missing primary-key column(s): {', '.join(missing)}"]
    if df[list(key_columns)].isna().any().any():
        issues.append(f"Primary key {key_columns} contains missing values.")
    duplicate_count = int(df.duplicated(list(key_columns)).sum())
    if duplicate_count:
        issues.append(f"Primary key {key_columns} has {duplicate_count} duplicate row(s).")
    return issues


def missing_value_summary(df: pd.DataFrame) -> dict[str, dict[str, float]]:
    """Return missing-value counts and percentages by column."""
    row_count = len(df)
    summary: dict[str, dict[str, float]] = {}
    for column in df.columns:
        count = int(df[column].isna().sum())
        pct = (count / row_count * 100) if row_count else 0.0
        summary[column] = {"count": count, "percent": round(pct, 2)}
    return summary


def detect_invalid_numeric_values(df: pd.DataFrame, columns: tuple[str, ...]) -> dict[str, int]:
    """Detect non-coercible or negative numeric values in selected columns."""
    invalid: dict[str, int] = {}
    for column in columns:
        if column not in df.columns:
            continue
        original = df[column]
        converted = pd.to_numeric(original, errors="coerce")
        non_coercible = int(original.notna().sum() - converted.notna().sum())
        negative = int((converted.dropna() < 0).sum())
        total = non_coercible + negative
        if total:
            invalid[column] = total
    return invalid


def detect_malformed_dates(df: pd.DataFrame, columns: tuple[str, ...]) -> dict[str, int]:
    """Detect non-empty date values that cannot be safely parsed."""
    malformed: dict[str, int] = {}
    for column in columns:
        if column not in df.columns:
            continue
        parsed = pd.to_datetime(df[column], errors="coerce")
        count = int(df[column].notna().sum() - parsed.notna().sum())
        if count:
            malformed[column] = count
    return malformed


def detect_invalid_tournament_years(df: pd.DataFrame) -> int:
    """Detect tournament years outside the known World Cup historical range."""
    if "year" not in df.columns:
        return 0
    years = pd.to_numeric(df["year"], errors="coerce")
    invalid = years.isna() | (years < 1930) | (years > 2026)
    return int(invalid.sum())


def detect_inconsistent_categories(
    df: pd.DataFrame, allowed_values: dict[str, set[str]]
) -> dict[str, dict[str, int]]:
    """Detect values outside a declared categorical domain."""
    issues: dict[str, dict[str, int]] = {}
    for column, allowed in allowed_values.items():
        if column not in df.columns:
            continue
        values = df[column].dropna().astype(str)
        bad = values[~values.isin(allowed)]
        if not bad.empty:
            issues[column] = bad.value_counts().to_dict()
    return issues


def validate_foreign_keys(
    tables: dict[str, pd.DataFrame],
    relationships: dict[str, tuple[tuple[str, str, str], ...]] = FOREIGN_KEYS,
) -> dict[str, list[str]]:
    """Validate practical foreign-key relationships between loaded tables."""
    issues: dict[str, list[str]] = {}
    for table, checks in relationships.items():
        if table not in tables:
            continue
        current = tables[table]
        for source_column, target_table, target_column in checks:
            if target_table not in tables:
                continue
            if (
                source_column not in current.columns
                or target_column not in tables[target_table].columns
            ):
                continue
            source_values = set(current[source_column].dropna().astype(str))
            target_values = set(tables[target_table][target_column].dropna().astype(str))
            missing = sorted(source_values - target_values)
            if missing:
                issues.setdefault(table, []).append(
                    f"{source_column} -> {target_table}.{target_column}: "
                    f"{len(missing)} unmatched value(s)"
                )
    return issues


def validate_tables(tables: dict[str, pd.DataFrame]) -> dict[str, TableValidationResult]:
    """Validate all provided Version 1 tables and return structured results."""
    fk_issues = validate_foreign_keys(tables)
    results: dict[str, TableValidationResult] = {}
    for table, df in tables.items():
        result = TableValidationResult(table=table, rows=len(df), columns=len(df.columns))
        result.missing_required_columns = validate_required_columns(df, REQUIRED_COLUMNS[table])
        result.duplicate_rows = count_duplicate_rows(df)
        if table in PRIMARY_KEYS:
            result.primary_key_issues = validate_primary_key(df, PRIMARY_KEYS[table])
        result.missing_values = missing_value_summary(df)
        result.invalid_numeric_values = detect_invalid_numeric_values(
            df, NON_NEGATIVE_NUMERIC_COLUMNS.get(table, ())
        )
        result.invalid_years = detect_invalid_tournament_years(df)
        result.malformed_dates = detect_malformed_dates(df, DATE_COLUMNS.get(table, ()))
        result.inconsistent_categories = detect_inconsistent_categories(
            df, CATEGORICAL_VALUES.get(table, {})
        )
        result.foreign_key_issues = fk_issues.get(table, [])
        results[table] = result
    return results


def result_to_dict(result: TableValidationResult) -> dict[str, Any]:
    """Convert a validation result into a serializable dictionary."""
    return {
        "table": result.table,
        "rows": result.rows,
        "columns": result.columns,
        "missing_required_columns": result.missing_required_columns,
        "duplicate_rows": result.duplicate_rows,
        "primary_key_issues": result.primary_key_issues,
        "missing_values": result.missing_values,
        "invalid_numeric_values": result.invalid_numeric_values,
        "invalid_years": result.invalid_years,
        "malformed_dates": result.malformed_dates,
        "inconsistent_categories": result.inconsistent_categories,
        "foreign_key_issues": result.foreign_key_issues,
    }
