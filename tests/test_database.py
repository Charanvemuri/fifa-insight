from __future__ import annotations

from pathlib import Path

import pandas as pd

from database.database import ANALYTICS_DIR, TABLE_LOAD_ORDER, connect, list_indexes
from database.load_database import build_database


def test_database_creation(tmp_path: Path) -> None:
    db_path = tmp_path / "fifa_world_cup.db"

    issues = build_database(db_path, ANALYTICS_DIR)

    assert issues == []
    assert db_path.exists()


def test_foreign_keys_resolve(tmp_path: Path) -> None:
    db_path = tmp_path / "fifa_world_cup.db"
    build_database(db_path, ANALYTICS_DIR)

    with connect(db_path) as connection:
        violations = connection.execute("PRAGMA foreign_key_check").fetchall()

    assert violations == []


def test_indexes_created(tmp_path: Path) -> None:
    db_path = tmp_path / "fifa_world_cup.db"
    build_database(db_path, ANALYTICS_DIR)

    with connect(db_path) as connection:
        indexes = set(list_indexes(connection))

    assert "idx_matches_tournament" in indexes
    assert "idx_goal_events_player" in indexes
    assert "idx_team_tournament_team" in indexes


def test_table_counts_match_analytics_csvs(tmp_path: Path) -> None:
    db_path = tmp_path / "fifa_world_cup.db"
    build_database(db_path, ANALYTICS_DIR)

    with connect(db_path) as connection:
        for table_name, filename in TABLE_LOAD_ORDER:
            expected = len(pd.read_csv(ANALYTICS_DIR / filename))
            actual = connection.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
            assert actual == expected


def test_primary_keys_have_no_duplicates(tmp_path: Path) -> None:
    db_path = tmp_path / "fifa_world_cup.db"
    build_database(db_path, ANALYTICS_DIR)

    checks = {
        "tournaments": ["tournament_id"],
        "teams": ["team_id"],
        "players": ["player_id"],
        "matches": ["match_id"],
        "goal_events": ["goal_id"],
        "discipline_events": ["tournament_id", "team_id", "player_id"],
        "player_tournament_summary": ["tournament_id", "team_id", "player_id"],
        "team_tournament_summary": ["tournament_id", "team_id"],
    }
    with connect(db_path) as connection:
        for table, columns in checks.items():
            column_sql = ", ".join(columns)
            duplicates = connection.execute(
                f"""
                SELECT COUNT(*) FROM (
                    SELECT {column_sql}, COUNT(*) AS n
                    FROM {table}
                    GROUP BY {column_sql}
                    HAVING n > 1
                )
                """
            ).fetchone()[0]
            assert duplicates == 0
