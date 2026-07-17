"""Cleaning helpers for the FIFA Insight Version 1 source tables."""

from __future__ import annotations

import hashlib
import logging
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pandas as pd

from fifa_world_cup_player_analytics.data.validation import (
    BOOLEAN_COLUMNS,
    DATE_COLUMNS,
    NUMERIC_COLUMNS,
    REQUIRED_COLUMNS,
    V1_TABLES,
    read_csv,
)

LOGGER = logging.getLogger(__name__)


@dataclass
class CleaningResult:
    """Cleaning audit information for one table."""

    table: str
    rows_before: int
    rows_after: int
    duplicates_removed: int
    transformations: list[str] = field(default_factory=list)
    invalid_values: dict[str, int] = field(default_factory=dict)
    unresolved_issues: list[str] = field(default_factory=list)


def snake_case(name: str) -> str:
    """Return a conservative snake_case version of a column name."""
    cleaned = re.sub(r"[^0-9a-zA-Z]+", "_", name.strip())
    cleaned = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", cleaned)
    return cleaned.strip("_").lower()


def standardize_column_names(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Standardize column names to snake_case when they are not already."""
    new_columns = {column: snake_case(column) for column in df.columns}
    changed = [f"{old} -> {new}" for old, new in new_columns.items() if old != new]
    return df.rename(columns=new_columns), changed


def strip_whitespace(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Strip leading and trailing whitespace from string/object columns."""
    cleaned = df.copy()
    changed_cells = 0
    for column in cleaned.select_dtypes(include=["object"]).columns:
        series = cleaned[column]
        stripped = series.map(lambda value: value.strip() if isinstance(value, str) else value)
        changed_cells += int(((series != stripped) & series.notna() & stripped.notna()).sum())
        cleaned[column] = stripped
    return cleaned, changed_cells


def convert_dates(
    df: pd.DataFrame, columns: tuple[str, ...]
) -> tuple[pd.DataFrame, dict[str, int]]:
    """Safely parse date columns and preserve missing/malformed values as missing."""
    cleaned = df.copy()
    malformed: dict[str, int] = {}
    for column in columns:
        if column not in cleaned.columns:
            continue
        parsed = pd.to_datetime(cleaned[column], errors="coerce")
        bad_count = int(cleaned[column].notna().sum() - parsed.notna().sum())
        if bad_count:
            malformed[column] = bad_count
        cleaned[column] = parsed.dt.strftime("%Y-%m-%d")
        cleaned.loc[parsed.isna(), column] = pd.NA
    return cleaned, malformed


def convert_numeric(
    df: pd.DataFrame, columns: tuple[str, ...]
) -> tuple[pd.DataFrame, dict[str, int]]:
    """Safely coerce numeric columns and log non-coercible values."""
    cleaned = df.copy()
    invalid: dict[str, int] = {}
    for column in columns:
        if column not in cleaned.columns:
            continue
        original = cleaned[column]
        converted = pd.to_numeric(original, errors="coerce")
        bad_count = int(original.notna().sum() - converted.notna().sum())
        if bad_count:
            invalid[column] = bad_count
        if converted.dropna().map(lambda value: float(value).is_integer()).all():
            cleaned[column] = converted.astype("Int64")
        else:
            cleaned[column] = converted
    return cleaned, invalid


def normalize_booleans(
    df: pd.DataFrame, columns: tuple[str, ...]
) -> tuple[pd.DataFrame, dict[str, int]]:
    """Normalize boolean-like fields to pandas nullable booleans."""
    cleaned = df.copy()
    invalid: dict[str, int] = {}
    truthy = {1, "1", "true", "True", "TRUE"}
    falsy = {0, "0", "false", "False", "FALSE"}
    for column in columns:
        if column not in cleaned.columns:
            continue

        def normalize(value: object) -> object:
            if pd.isna(value):
                return pd.NA
            if value in truthy:
                return True
            if value in falsy:
                return False
            return pd.NA

        normalized = cleaned[column].map(normalize)
        bad_count = int(cleaned[column].notna().sum() - normalized.notna().sum())
        if bad_count:
            invalid[column] = bad_count
        cleaned[column] = normalized.astype("boolean")
    return cleaned, invalid


def remove_exact_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Remove only exact duplicate rows."""
    duplicate_count = int(df.duplicated().sum())
    return df.drop_duplicates().reset_index(drop=True), duplicate_count


def clean_table(table: str, df: pd.DataFrame) -> tuple[pd.DataFrame, CleaningResult]:
    """Clean a single Version 1 table with auditable transformations."""
    if table not in REQUIRED_COLUMNS:
        raise ValueError(f"Unsupported table for Phase 4 cleaning: {table}")

    result = CleaningResult(
        table=table, rows_before=len(df), rows_after=len(df), duplicates_removed=0
    )
    cleaned, column_changes = standardize_column_names(df)
    if column_changes:
        result.transformations.append(f"Standardized column names: {', '.join(column_changes)}")

    cleaned, whitespace_count = strip_whitespace(cleaned)
    result.transformations.append(
        f"Stripped leading/trailing whitespace in {whitespace_count} cell(s)."
    )

    cleaned, date_issues = convert_dates(cleaned, DATE_COLUMNS.get(table, ()))
    result.invalid_values.update({f"malformed_date:{k}": v for k, v in date_issues.items()})
    if DATE_COLUMNS.get(table):
        result.transformations.append(
            f"Safely parsed date columns: {', '.join(DATE_COLUMNS.get(table, ()))}."
        )

    cleaned, numeric_issues = convert_numeric(cleaned, NUMERIC_COLUMNS.get(table, ()))
    result.invalid_values.update({f"numeric:{k}": v for k, v in numeric_issues.items()})
    if NUMERIC_COLUMNS.get(table):
        result.transformations.append(
            f"Coerced numeric columns: {', '.join(NUMERIC_COLUMNS.get(table, ()))}."
        )

    cleaned, boolean_issues = normalize_booleans(cleaned, BOOLEAN_COLUMNS.get(table, ()))
    result.invalid_values.update({f"boolean:{k}": v for k, v in boolean_issues.items()})
    if BOOLEAN_COLUMNS.get(table):
        result.transformations.append(
            f"Standardized boolean columns: {', '.join(BOOLEAN_COLUMNS.get(table, ()))}."
        )

    cleaned, duplicate_count = remove_exact_duplicates(cleaned)
    result.duplicates_removed = duplicate_count
    result.transformations.append(f"Removed {duplicate_count} exact duplicate row(s).")
    result.rows_after = len(cleaned)
    return cleaned, result


def sha256_file(path: Path) -> str:
    """Return the SHA-256 hash for a file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def hash_files(paths: list[Path]) -> dict[str, str]:
    """Hash a list of files by path string."""
    return {str(path): sha256_file(path) for path in paths}


def load_v1_raw_tables(raw_dir: Path) -> dict[str, pd.DataFrame]:
    """Load Version 1 raw source tables from the approved raw data directory."""
    tables: dict[str, pd.DataFrame] = {}
    for table in V1_TABLES:
        path = raw_dir / f"{table}.csv"
        if not path.exists():
            raise FileNotFoundError(f"Missing required raw table: {path}")
        LOGGER.info("Loading raw table %s", path)
        tables[table] = read_csv(path)
    return tables


def write_tables(tables: dict[str, pd.DataFrame], output_dir: Path) -> None:
    """Write cleaned/intermediate tables to a target directory."""
    output_dir.mkdir(parents=True, exist_ok=True)
    for table, df in tables.items():
        output_path = output_dir / f"{table}.csv"
        LOGGER.info("Writing %s", output_path)
        df.to_csv(output_path, index=False)


def cleaning_result_to_dict(result: CleaningResult) -> dict[str, Any]:
    """Convert cleaning result to a serializable dictionary."""
    return {
        "table": result.table,
        "rows_before": result.rows_before,
        "rows_after": result.rows_after,
        "duplicates_removed": result.duplicates_removed,
        "transformations": result.transformations,
        "invalid_values": result.invalid_values,
        "unresolved_issues": result.unresolved_issues,
    }
