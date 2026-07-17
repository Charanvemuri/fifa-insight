"""SQLite schema and validation helpers for the FIFA Insight analytics warehouse."""

from __future__ import annotations

import sqlite3
from pathlib import Path

DATABASE_PATH = Path("database/fifa_world_cup.db")
ANALYTICS_DIR = Path("data/processed/analytics")


CREATE_TABLES_SQL: tuple[str, ...] = (
    """
    CREATE TABLE IF NOT EXISTS tournaments (
        tournament_id TEXT PRIMARY KEY,
        tournament_name TEXT NOT NULL,
        year INTEGER NOT NULL,
        host_country TEXT,
        winner TEXT,
        total_matches INTEGER NOT NULL CHECK (total_matches >= 0),
        total_goals INTEGER NOT NULL CHECK (total_goals >= 0),
        participating_teams INTEGER NOT NULL CHECK (participating_teams >= 0),
        total_players INTEGER NOT NULL CHECK (total_players >= 0),
        runner_up TEXT,
        third_place TEXT,
        average_goals_per_match REAL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS teams (
        team_id TEXT PRIMARY KEY,
        team_name TEXT NOT NULL,
        team_code TEXT,
        tournaments_played INTEGER NOT NULL CHECK (tournaments_played >= 0),
        matches_played INTEGER NOT NULL CHECK (matches_played >= 0),
        wins INTEGER NOT NULL CHECK (wins >= 0),
        draws INTEGER NOT NULL CHECK (draws >= 0),
        losses INTEGER NOT NULL CHECK (losses >= 0),
        goals_for INTEGER NOT NULL CHECK (goals_for >= 0),
        goals_against INTEGER NOT NULL CHECK (goals_against >= 0),
        goal_difference INTEGER NOT NULL,
        points INTEGER NOT NULL CHECK (points >= 0),
        clean_sheets INTEGER NOT NULL CHECK (clean_sheets >= 0),
        best_finish INTEGER,
        win_percentage REAL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS players (
        player_id TEXT PRIMARY KEY,
        family_name TEXT,
        given_name TEXT,
        tournaments_appeared INTEGER NOT NULL CHECK (tournaments_appeared >= 0),
        appearances INTEGER NOT NULL CHECK (appearances >= 0),
        starts INTEGER NOT NULL CHECK (starts >= 0),
        substitute_appearances INTEGER NOT NULL CHECK (substitute_appearances >= 0),
        goals INTEGER NOT NULL CHECK (goals >= 0),
        penalty_goals INTEGER NOT NULL CHECK (penalty_goals >= 0),
        own_goals INTEGER NOT NULL CHECK (own_goals >= 0),
        yellow_cards INTEGER NOT NULL CHECK (yellow_cards >= 0),
        second_yellow_cards INTEGER NOT NULL CHECK (second_yellow_cards >= 0),
        red_cards INTEGER NOT NULL CHECK (red_cards >= 0),
        sending_offs INTEGER NOT NULL CHECK (sending_offs >= 0),
        matches_scored_in INTEGER NOT NULL CHECK (matches_scored_in >= 0),
        first_goal_minute REAL,
        average_goal_minute REAL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS matches (
        match_id TEXT PRIMARY KEY,
        tournament_id TEXT NOT NULL,
        tournament_name TEXT NOT NULL,
        match_name TEXT,
        match_date TEXT,
        decade INTEGER,
        stage_name TEXT,
        group_name TEXT,
        tournament_stage_group TEXT,
        home_team_id TEXT NOT NULL,
        home_team_name TEXT,
        home_team_code TEXT,
        away_team_id TEXT NOT NULL,
        away_team_name TEXT,
        away_team_code TEXT,
        home_team_score INTEGER NOT NULL CHECK (home_team_score >= 0),
        away_team_score INTEGER NOT NULL CHECK (away_team_score >= 0),
        total_match_goals INTEGER NOT NULL CHECK (total_match_goals >= 0),
        result_type TEXT NOT NULL CHECK (result_type IN ('home_win', 'draw', 'away_win')),
        goal_difference INTEGER NOT NULL CHECK (goal_difference >= 0),
        clean_sheet_home INTEGER NOT NULL CHECK (clean_sheet_home IN (0, 1)),
        clean_sheet_away INTEGER NOT NULL CHECK (clean_sheet_away IN (0, 1)),
        knockout_flag INTEGER NOT NULL CHECK (knockout_flag IN (0, 1)),
        extra_time_flag INTEGER NOT NULL CHECK (extra_time_flag IN (0, 1)),
        penalty_shootout_flag INTEGER NOT NULL CHECK (penalty_shootout_flag IN (0, 1)),
        high_scoring_match INTEGER NOT NULL CHECK (high_scoring_match IN (0, 1)),
        FOREIGN KEY (tournament_id) REFERENCES tournaments(tournament_id),
        FOREIGN KEY (home_team_id) REFERENCES teams(team_id),
        FOREIGN KEY (away_team_id) REFERENCES teams(team_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS goal_events (
        goal_id TEXT PRIMARY KEY,
        tournament_id TEXT NOT NULL,
        tournament_name TEXT NOT NULL,
        match_id TEXT NOT NULL,
        match_name TEXT,
        match_date TEXT,
        stage_name TEXT,
        group_name TEXT,
        team_id TEXT NOT NULL,
        team_name TEXT,
        team_code TEXT,
        player_id TEXT NOT NULL,
        family_name TEXT,
        given_name TEXT,
        player_team_id TEXT,
        player_team_name TEXT,
        minute_label TEXT,
        minute_regulation INTEGER,
        minute_stoppage INTEGER,
        normalized_event_minute INTEGER,
        match_period TEXT,
        regulation_period TEXT,
        stoppage_time INTEGER NOT NULL CHECK (stoppage_time IN (0, 1)),
        own_goal INTEGER NOT NULL CHECK (own_goal IN (0, 1)),
        penalty INTEGER NOT NULL CHECK (penalty IN (0, 1)),
        opening_goal INTEGER NOT NULL CHECK (opening_goal IN (0, 1)),
        equalizer INTEGER NOT NULL CHECK (equalizer IN (0, 1)),
        winning_goal INTEGER NOT NULL CHECK (winning_goal IN (0, 1)),
        FOREIGN KEY (tournament_id) REFERENCES tournaments(tournament_id),
        FOREIGN KEY (match_id) REFERENCES matches(match_id),
        FOREIGN KEY (team_id) REFERENCES teams(team_id),
        FOREIGN KEY (player_team_id) REFERENCES teams(team_id),
        FOREIGN KEY (player_id) REFERENCES players(player_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS discipline_events (
        tournament_id TEXT NOT NULL,
        tournament_name TEXT NOT NULL,
        team_id TEXT NOT NULL,
        team_name TEXT,
        team_code TEXT,
        player_id TEXT NOT NULL,
        family_name TEXT,
        given_name TEXT,
        yellow_cards INTEGER NOT NULL CHECK (yellow_cards >= 0),
        second_yellow_cards INTEGER NOT NULL CHECK (second_yellow_cards >= 0),
        red_cards INTEGER NOT NULL CHECK (red_cards >= 0),
        sending_offs INTEGER NOT NULL CHECK (sending_offs >= 0),
        booking_events INTEGER NOT NULL CHECK (booking_events >= 0),
        PRIMARY KEY (tournament_id, team_id, player_id),
        FOREIGN KEY (tournament_id) REFERENCES tournaments(tournament_id),
        FOREIGN KEY (team_id) REFERENCES teams(team_id),
        FOREIGN KEY (player_id) REFERENCES players(player_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS player_tournament_summary (
        tournament_id TEXT NOT NULL,
        tournament_name TEXT NOT NULL,
        team_id TEXT NOT NULL,
        team_name TEXT,
        team_code TEXT,
        player_id TEXT NOT NULL,
        family_name TEXT,
        given_name TEXT,
        appearances INTEGER NOT NULL CHECK (appearances >= 0),
        starts INTEGER NOT NULL CHECK (starts >= 0),
        substitute_appearances INTEGER NOT NULL CHECK (substitute_appearances >= 0),
        goals INTEGER NOT NULL CHECK (goals >= 0),
        penalty_goals INTEGER NOT NULL CHECK (penalty_goals >= 0),
        matches_scored_in INTEGER NOT NULL CHECK (matches_scored_in >= 0),
        first_goal_minute REAL,
        average_goal_minute REAL,
        own_goals INTEGER NOT NULL CHECK (own_goals >= 0),
        yellow_cards INTEGER NOT NULL CHECK (yellow_cards >= 0),
        second_yellow_cards INTEGER NOT NULL CHECK (second_yellow_cards >= 0),
        red_cards INTEGER NOT NULL CHECK (red_cards >= 0),
        sending_offs INTEGER NOT NULL CHECK (sending_offs >= 0),
        tournaments_appeared INTEGER NOT NULL CHECK (tournaments_appeared >= 0),
        PRIMARY KEY (tournament_id, team_id, player_id),
        FOREIGN KEY (tournament_id) REFERENCES tournaments(tournament_id),
        FOREIGN KEY (team_id) REFERENCES teams(team_id),
        FOREIGN KEY (player_id) REFERENCES players(player_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS team_tournament_summary (
        tournament_id TEXT NOT NULL,
        tournament_name TEXT NOT NULL,
        team_id TEXT NOT NULL,
        team_name TEXT,
        team_code TEXT,
        matches_played INTEGER NOT NULL CHECK (matches_played >= 0),
        wins INTEGER NOT NULL CHECK (wins >= 0),
        draws INTEGER NOT NULL CHECK (draws >= 0),
        losses INTEGER NOT NULL CHECK (losses >= 0),
        goals_for INTEGER NOT NULL CHECK (goals_for >= 0),
        goals_against INTEGER NOT NULL CHECK (goals_against >= 0),
        goal_difference INTEGER NOT NULL,
        clean_sheets INTEGER NOT NULL CHECK (clean_sheets >= 0),
        points INTEGER NOT NULL CHECK (points >= 0),
        win_percentage REAL,
        tournament_finish INTEGER,
        PRIMARY KEY (tournament_id, team_id),
        FOREIGN KEY (tournament_id) REFERENCES tournaments(tournament_id),
        FOREIGN KEY (team_id) REFERENCES teams(team_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS team_all_time_summary (
        team_id TEXT PRIMARY KEY,
        team_name TEXT NOT NULL,
        team_code TEXT,
        tournaments_played INTEGER NOT NULL CHECK (tournaments_played >= 0),
        matches_played INTEGER NOT NULL CHECK (matches_played >= 0),
        wins INTEGER NOT NULL CHECK (wins >= 0),
        draws INTEGER NOT NULL CHECK (draws >= 0),
        losses INTEGER NOT NULL CHECK (losses >= 0),
        goals_for INTEGER NOT NULL CHECK (goals_for >= 0),
        goals_against INTEGER NOT NULL CHECK (goals_against >= 0),
        goal_difference INTEGER NOT NULL,
        points INTEGER NOT NULL CHECK (points >= 0),
        clean_sheets INTEGER NOT NULL CHECK (clean_sheets >= 0),
        best_finish INTEGER,
        win_percentage REAL,
        FOREIGN KEY (team_id) REFERENCES teams(team_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS tournament_summary (
        tournament_id TEXT PRIMARY KEY,
        tournament_name TEXT NOT NULL,
        year INTEGER NOT NULL,
        host_country TEXT,
        winner TEXT,
        total_matches INTEGER NOT NULL CHECK (total_matches >= 0),
        total_goals INTEGER NOT NULL CHECK (total_goals >= 0),
        participating_teams INTEGER NOT NULL CHECK (participating_teams >= 0),
        total_players INTEGER NOT NULL CHECK (total_players >= 0),
        runner_up TEXT,
        third_place TEXT,
        average_goals_per_match REAL,
        FOREIGN KEY (tournament_id) REFERENCES tournaments(tournament_id)
    )
    """,
)

INDEX_SQL: tuple[str, ...] = (
    "CREATE INDEX IF NOT EXISTS idx_matches_tournament ON matches(tournament_id)",
    "CREATE INDEX IF NOT EXISTS idx_matches_home_team ON matches(home_team_id)",
    "CREATE INDEX IF NOT EXISTS idx_matches_away_team ON matches(away_team_id)",
    "CREATE INDEX IF NOT EXISTS idx_goal_events_match ON goal_events(match_id)",
    "CREATE INDEX IF NOT EXISTS idx_goal_events_player ON goal_events(player_id)",
    "CREATE INDEX IF NOT EXISTS idx_goal_events_team ON goal_events(team_id)",
    "CREATE INDEX IF NOT EXISTS idx_discipline_player ON discipline_events(player_id)",
    "CREATE INDEX IF NOT EXISTS idx_discipline_team ON discipline_events(team_id)",
    "CREATE INDEX IF NOT EXISTS idx_player_tournament_player "
    "ON player_tournament_summary(player_id)",
    "CREATE INDEX IF NOT EXISTS idx_team_tournament_team ON team_tournament_summary(team_id)",
    "CREATE INDEX IF NOT EXISTS idx_tournament_summary_year ON tournament_summary(year)",
)

TABLE_LOAD_ORDER: tuple[tuple[str, str], ...] = (
    ("tournaments", "tournament_summary.csv"),
    ("teams", "team_all_time_summary.csv"),
    ("players", "player_all_time_summary.csv"),
    ("matches", "match_analytics.csv"),
    ("goal_events", "goal_events_analytics.csv"),
    ("discipline_events", "discipline_summary.csv"),
    ("player_tournament_summary", "player_tournament_summary.csv"),
    ("team_tournament_summary", "team_tournament_summary.csv"),
    ("team_all_time_summary", "team_all_time_summary.csv"),
    ("tournament_summary", "tournament_summary.csv"),
)


def connect(database_path: Path = DATABASE_PATH) -> sqlite3.Connection:
    """Open a SQLite connection with foreign-key enforcement enabled."""
    database_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(database_path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_schema(connection: sqlite3.Connection) -> None:
    """Create warehouse tables and indexes."""
    for statement in CREATE_TABLES_SQL:
        connection.execute(statement)
    for statement in INDEX_SQL:
        connection.execute(statement)
    connection.commit()


def drop_schema(connection: sqlite3.Connection) -> None:
    """Drop all warehouse tables in dependency-safe order."""
    for table, _ in reversed(TABLE_LOAD_ORDER):
        connection.execute(f"DROP TABLE IF EXISTS {table}")
    connection.commit()


def list_indexes(connection: sqlite3.Connection) -> list[str]:
    """Return user-created index names."""
    rows = connection.execute(
        "SELECT name FROM sqlite_master WHERE type = 'index' AND name NOT LIKE 'sqlite_%'"
    ).fetchall()
    return sorted(row[0] for row in rows)


def validate_database(connection: sqlite3.Connection, expected_counts: dict[str, int]) -> list[str]:
    """Validate row counts, primary-key uniqueness, and foreign keys."""
    issues: list[str] = []
    for table, expected_count in expected_counts.items():
        actual_count = connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        if actual_count != expected_count:
            issues.append(f"{table}: expected {expected_count} rows, found {actual_count}")

    foreign_key_issues = connection.execute("PRAGMA foreign_key_check").fetchall()
    if foreign_key_issues:
        issues.append(f"foreign_key_check returned {len(foreign_key_issues)} issue(s)")

    for table, _ in TABLE_LOAD_ORDER:
        pk_columns = [
            row[1]
            for row in connection.execute(f"PRAGMA table_info({table})").fetchall()
            if row[5] > 0
        ]
        if pk_columns:
            joined = ", ".join(pk_columns)
            duplicate_count = connection.execute(
                f"""
                SELECT COUNT(*) FROM (
                    SELECT {joined}, COUNT(*) AS n
                    FROM {table}
                    GROUP BY {joined}
                    HAVING n > 1
                )
                """
            ).fetchone()[0]
            if duplicate_count:
                issues.append(f"{table}: {duplicate_count} duplicate primary-key group(s)")
    return issues
