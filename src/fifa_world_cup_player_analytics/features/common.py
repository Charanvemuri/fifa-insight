"""Shared helpers for analytics-ready feature tables."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

PROCESSED_DIR = Path("data/processed")
ANALYTICS_DIR = PROCESSED_DIR / "analytics"

UNSUPPORTED_METRICS: frozenset[str] = frozenset(
    {
        "assists",
        "minutes_played",
        "goals_per_90",
        "shots",
        "xg",
        "passes",
        "tackles",
        "player_ratings",
        "total_attendance",
        "average_attendance",
    }
)


def read_processed_table(processed_dir: Path, table: str) -> pd.DataFrame:
    """Read a cleaned table from data/processed."""
    path = processed_dir / f"{table}.csv"
    if not path.exists():
        raise FileNotFoundError(f"Missing processed table: {path}")
    return pd.read_csv(path)


def safe_divide(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    """Divide two series while preserving missing values for zero denominators."""
    denominator_numeric = pd.to_numeric(denominator, errors="coerce").astype(float)
    numerator_numeric = pd.to_numeric(numerator, errors="coerce").astype(float)
    result = numerator_numeric / denominator_numeric.mask(denominator_numeric == 0)
    return result.round(4)


def ensure_unique_grain(df: pd.DataFrame, columns: list[str], table_name: str) -> None:
    """Raise an error if a table has duplicate rows for its expected grain."""
    duplicate_count = int(df.duplicated(columns).sum())
    if duplicate_count:
        raise ValueError(
            f"{table_name} has {duplicate_count} duplicate row(s) for grain {columns}."
        )


def validate_no_unsupported_columns(df: pd.DataFrame, table_name: str) -> None:
    """Raise an error if unsupported metrics appear in a feature table."""
    found = sorted(set(df.columns) & set(UNSUPPORTED_METRICS))
    if found:
        raise ValueError(f"{table_name} contains unsupported metric column(s): {found}")


def write_analytics_table(df: pd.DataFrame, output_dir: Path, filename: str) -> None:
    """Write an analytics-ready table deterministically."""
    output_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_dir / filename, index=False)
