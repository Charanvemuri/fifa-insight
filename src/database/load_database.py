"""Load Phase 5 analytics CSVs into the SQLite warehouse."""

from __future__ import annotations

import logging
import sqlite3
from pathlib import Path

import pandas as pd

from database.database import (
    ANALYTICS_DIR,
    DATABASE_PATH,
    TABLE_LOAD_ORDER,
    connect,
    create_schema,
    drop_schema,
    validate_database,
)

LOGGER = logging.getLogger(__name__)


def _read_csv(path: Path) -> pd.DataFrame:
    """Read an analytics CSV and convert pandas missing values for SQLite insertion."""
    if not path.exists():
        raise FileNotFoundError(f"Missing analytics CSV: {path}")
    df = pd.read_csv(path)
    return df.astype(object).where(pd.notna(df), None)


def load_table(
    connection: sqlite3.Connection,
    table_name: str,
    csv_path: Path,
) -> int:
    """Load one CSV into an existing SQLite table."""
    df = _read_csv(csv_path)
    LOGGER.info("Loading %s from %s (%d rows)", table_name, csv_path, len(df))
    df.to_sql(table_name, connection, if_exists="append", index=False)
    return len(df)


def build_database(
    database_path: Path = DATABASE_PATH,
    analytics_dir: Path = ANALYTICS_DIR,
) -> list[str]:
    """Create and validate the SQLite analytics warehouse."""
    if database_path.exists():
        database_path.unlink()
    expected_counts: dict[str, int] = {}
    with connect(database_path) as connection:
        drop_schema(connection)
        create_schema(connection)
        for table_name, filename in TABLE_LOAD_ORDER:
            expected_counts[table_name] = load_table(
                connection, table_name, analytics_dir / filename
            )
        connection.commit()
        return validate_database(connection, expected_counts)
