"""Cached, parameterized SQLite access for the Streamlit dashboard."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

DEFAULT_DB_PATH = Path("database/fifa_world_cup.db")


class DashboardDataError(RuntimeError):
    """Raised when dashboard data cannot be loaded."""


def _ensure_database(db_path: Path) -> None:
    if not db_path.exists():
        raise DashboardDataError(
            f"SQLite database not found at {db_path}. Run `python scripts/load_sqlite.py` first."
        )


def _query(db_path: Path, sql: str, params: tuple[Any, ...] = ()) -> pd.DataFrame:
    """Run a parameterized SQL query and return a DataFrame."""
    _ensure_database(db_path)
    try:
        with sqlite3.connect(db_path) as connection:
            return pd.read_sql_query(sql, connection, params=params)
    except sqlite3.Error as exc:
        raise DashboardDataError(f"Database query failed: {exc}") from exc


@st.cache_data(show_spinner=False)
def overall_kpis(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return platform-level KPI values."""
    sql = """
    SELECT
        COUNT(DISTINCT tournament_id) AS total_tournaments,
        SUM(total_matches) AS total_matches,
        SUM(total_goals) AS total_goals,
        SUM(total_goals) * 1.0 / NULLIF(SUM(total_matches), 0) AS average_goals_per_match,
        (SELECT COUNT(*) FROM teams) AS total_teams,
        (SELECT COUNT(*) FROM players) AS total_players
    FROM tournament_summary;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def tournament_list(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return tournaments for filters, including inferred category."""
    sql = """
    SELECT
        tournament_id,
        tournament_name,
        year,
        CASE
            WHEN tournament_name LIKE '%Women%' THEN 'Women'
            WHEN tournament_name LIKE '%Men%' THEN 'Men'
            ELSE 'Other'
        END AS tournament_category
    FROM tournaments
    ORDER BY year;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def tournament_summary(
    tournament_id: str | None = None,
    category: str | None = None,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Return tournament summary rows with optional filters."""
    sql = """
    SELECT *
    FROM (
        SELECT
            *,
            CASE
                WHEN tournament_name LIKE '%Women%' THEN 'Women'
                WHEN tournament_name LIKE '%Men%' THEN 'Men'
                ELSE 'Other'
            END AS tournament_category
        FROM tournament_summary
    )
    WHERE (? IS NULL OR tournament_id = ?)
      AND (? IS NULL OR tournament_category = ?)
    ORDER BY year;
    """
    return _query(db_path, sql, (tournament_id, tournament_id, category, category))


@st.cache_data(show_spinner=False)
def team_list(
    tournament_id: str | None = None,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Return teams for filters, optionally scoped to one tournament."""
    if tournament_id:
        sql = """
        SELECT DISTINCT team_id, team_name, team_code
        FROM team_tournament_summary
        WHERE tournament_id = ?
        ORDER BY team_name;
        """
        return _query(db_path, sql, (tournament_id,))
    sql = "SELECT team_id, team_name, team_code FROM teams ORDER BY team_name;"
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def team_summary(
    team_id: str | None = None,
    tournament_id: str | None = None,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Return team summary rows at all-time or tournament grain."""
    if tournament_id:
        sql = """
        SELECT *
        FROM team_tournament_summary
        WHERE (? IS NULL OR team_id = ?)
          AND tournament_id = ?
        ORDER BY team_name;
        """
        return _query(db_path, sql, (team_id, team_id, tournament_id))
    sql = """
    SELECT *
    FROM teams
    WHERE (? IS NULL OR team_id = ?)
    ORDER BY wins DESC, points DESC, team_name;
    """
    return _query(db_path, sql, (team_id, team_id))


@st.cache_data(show_spinner=False)
def player_search(
    search_term: str = "",
    tournament_id: str | None = None,
    limit: int = 50,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Search players safely by name with optional tournament filter."""
    pattern = f"%{search_term.strip()}%"
    if tournament_id:
        sql = """
        SELECT DISTINCT p.player_id, p.given_name, p.family_name, p.goals, p.appearances
        FROM players p
        INNER JOIN player_tournament_summary pts ON pts.player_id = p.player_id
        WHERE pts.tournament_id = ?
          AND (p.given_name LIKE ? OR p.family_name LIKE ? OR p.player_id LIKE ?)
        ORDER BY p.goals DESC, p.family_name, p.given_name
        LIMIT ?;
        """
        return _query(db_path, sql, (tournament_id, pattern, pattern, pattern, limit))
    sql = """
    SELECT player_id, given_name, family_name, goals, appearances
    FROM players
    WHERE given_name LIKE ? OR family_name LIKE ? OR player_id LIKE ?
    ORDER BY goals DESC, family_name, given_name
    LIMIT ?;
    """
    return _query(db_path, sql, (pattern, pattern, pattern, limit))


@st.cache_data(show_spinner=False)
def player_summary(
    player_id: str | None = None,
    tournament_id: str | None = None,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Return player summary at all-time or tournament grain."""
    if tournament_id:
        sql = """
        SELECT *
        FROM player_tournament_summary
        WHERE (? IS NULL OR player_id = ?)
          AND tournament_id = ?
        ORDER BY goals DESC, family_name, given_name;
        """
        return _query(db_path, sql, (player_id, player_id, tournament_id))
    sql = """
    SELECT *
    FROM players
    WHERE (? IS NULL OR player_id = ?)
    ORDER BY goals DESC, family_name, given_name;
    """
    return _query(db_path, sql, (player_id, player_id))


@st.cache_data(show_spinner=False)
def top_goal_scorers(
    limit: int = 10,
    tournament_id: str | None = None,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Return top goal scorers, optionally scoped to a tournament."""
    if tournament_id:
        sql = """
        SELECT player_id, given_name, family_name, team_name, goals, penalty_goals, own_goals
        FROM player_tournament_summary
        WHERE tournament_id = ?
        ORDER BY goals DESC, family_name, given_name
        LIMIT ?;
        """
        return _query(db_path, sql, (tournament_id, limit))
    sql = """
    SELECT player_id, given_name, family_name, goals, penalty_goals, own_goals
    FROM players
    ORDER BY goals DESC, family_name, given_name
    LIMIT ?;
    """
    return _query(db_path, sql, (limit,))


@st.cache_data(show_spinner=False)
def top_teams(limit: int = 10, db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return top all-time teams by wins."""
    sql = """
    SELECT team_id, team_name, wins, draws, losses, goals_for, goals_against, points, win_percentage
    FROM teams
    ORDER BY wins DESC, points DESC, goals_for DESC, team_name
    LIMIT ?;
    """
    return _query(db_path, sql, (limit,))


@st.cache_data(show_spinner=False)
def goals_by_tournament(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return goals and matches by tournament year."""
    sql = """
    SELECT year, tournament_name, total_goals, total_matches, average_goals_per_match
    FROM tournament_summary
    ORDER BY year;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def goals_by_decade(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return goals by decade from match analytics."""
    sql = """
    SELECT decade, SUM(total_match_goals) AS total_goals
    FROM matches
    GROUP BY decade
    ORDER BY decade;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def tournament_team_results(
    tournament_id: str,
    team_id: str | None = None,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Return team results for a selected tournament."""
    sql = """
    SELECT *
    FROM team_tournament_summary
    WHERE tournament_id = ?
      AND (? IS NULL OR team_id = ?)
    ORDER BY points DESC, wins DESC, goal_difference DESC, goals_for DESC, team_name;
    """
    return _query(db_path, sql, (tournament_id, team_id, team_id))


@st.cache_data(show_spinner=False)
def goals_by_stage(tournament_id: str, db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return goal counts by stage for one tournament."""
    sql = """
    SELECT stage_name, COUNT(*) AS goals
    FROM goal_events
    WHERE tournament_id = ?
    GROUP BY stage_name
    ORDER BY goals DESC, stage_name;
    """
    return _query(db_path, sql, (tournament_id,))


@st.cache_data(show_spinner=False)
def player_goals_by_tournament(player_id: str, db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return a player's goals by tournament."""
    sql = """
    SELECT tournament_name, goals, penalty_goals, own_goals, appearances
    FROM player_tournament_summary
    WHERE player_id = ?
    ORDER BY tournament_id;
    """
    return _query(db_path, sql, (player_id,))


@st.cache_data(show_spinner=False)
def player_goal_minutes(player_id: str, db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return goal event periods/minutes for one player."""
    sql = """
    SELECT regulation_period, normalized_event_minute, COUNT(*) AS goals
    FROM goal_events
    WHERE player_id = ? AND own_goal = 0
    GROUP BY regulation_period, normalized_event_minute
    ORDER BY normalized_event_minute;
    """
    return _query(db_path, sql, (player_id,))


@st.cache_data(show_spinner=False)
def team_history(team_id: str, db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return tournament-level history for a team."""
    sql = """
    SELECT t.year, s.*
    FROM team_tournament_summary s
    INNER JOIN tournaments t ON t.tournament_id = s.tournament_id
    WHERE s.team_id = ?
    ORDER BY t.year;
    """
    return _query(db_path, sql, (team_id,))


@st.cache_data(show_spinner=False)
def top_team_comparison(limit: int = 10, db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return top teams for comparison charts."""
    return top_teams(limit=limit, db_path=db_path)


@st.cache_data(show_spinner=False)
def match_filter_options(db_path: Path = DEFAULT_DB_PATH) -> dict[str, pd.DataFrame]:
    """Return compact filter option tables for Match Intelligence."""
    return {
        "stages": _query(
            db_path,
            "SELECT DISTINCT stage_name FROM matches "
            "WHERE stage_name IS NOT NULL ORDER BY stage_name;",
        ),
        "home_teams": _query(
            db_path,
            "SELECT DISTINCT home_team_id AS team_id, "
            "home_team_name AS team_name FROM matches ORDER BY team_name;",
        ),
        "away_teams": _query(
            db_path,
            "SELECT DISTINCT away_team_id AS team_id, "
            "away_team_name AS team_name FROM matches ORDER BY team_name;",
        ),
        "result_types": _query(
            db_path,
            "SELECT DISTINCT result_type FROM matches ORDER BY result_type;",
        ),
    }


@st.cache_data(show_spinner=False)
def filtered_matches(
    tournament_id: str | None = None,
    stage_name: str | None = None,
    home_team_id: str | None = None,
    away_team_id: str | None = None,
    result_type: str | None = None,
    high_scoring: bool | None = None,
    extra_time: bool | None = None,
    penalty_shootout: bool | None = None,
    limit: int = 500,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Return filtered match rows using parameterized predicates."""
    sql = """
    SELECT *
    FROM matches
    WHERE (? IS NULL OR tournament_id = ?)
      AND (? IS NULL OR stage_name = ?)
      AND (? IS NULL OR home_team_id = ?)
      AND (? IS NULL OR away_team_id = ?)
      AND (? IS NULL OR result_type = ?)
      AND (? IS NULL OR high_scoring_match = ?)
      AND (? IS NULL OR extra_time_flag = ?)
      AND (? IS NULL OR penalty_shootout_flag = ?)
    ORDER BY match_date DESC, match_id DESC
    LIMIT ?;
    """
    return _query(
        db_path,
        sql,
        (
            tournament_id,
            tournament_id,
            stage_name,
            stage_name,
            home_team_id,
            home_team_id,
            away_team_id,
            away_team_id,
            result_type,
            result_type,
            None if high_scoring is None else int(high_scoring),
            None if high_scoring is None else int(high_scoring),
            None if extra_time is None else int(extra_time),
            None if extra_time is None else int(extra_time),
            None if penalty_shootout is None else int(penalty_shootout),
            None if penalty_shootout is None else int(penalty_shootout),
            limit,
        ),
    )


@st.cache_data(show_spinner=False)
def match_result_distribution(
    tournament_id: str | None = None, db_path: Path = DEFAULT_DB_PATH
) -> pd.DataFrame:
    """Return match counts by result type."""
    sql = """
    SELECT result_type, COUNT(*) AS matches
    FROM matches
    WHERE (? IS NULL OR tournament_id = ?)
    GROUP BY result_type
    ORDER BY matches DESC;
    """
    return _query(db_path, sql, (tournament_id, tournament_id))


@st.cache_data(show_spinner=False)
def highest_scoring_matches(
    tournament_id: str | None = None,
    limit: int = 15,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Return highest scoring matches."""
    sql = """
    SELECT match_id, tournament_name, match_date, match_name, stage_name, total_match_goals,
           home_team_score, away_team_score
    FROM matches
    WHERE (? IS NULL OR tournament_id = ?)
    ORDER BY total_match_goals DESC, match_date DESC
    LIMIT ?;
    """
    return _query(db_path, sql, (tournament_id, tournament_id, limit))


@st.cache_data(show_spinner=False)
def home_away_scoring(
    tournament_id: str | None = None, db_path: Path = DEFAULT_DB_PATH
) -> pd.DataFrame:
    """Return total home and away scoring by tournament."""
    sql = """
    SELECT tournament_name,
           SUM(home_team_score) AS home_goals,
           SUM(away_team_score) AS away_goals
    FROM matches
    WHERE (? IS NULL OR tournament_id = ?)
    GROUP BY tournament_id, tournament_name
    ORDER BY tournament_name;
    """
    return _query(db_path, sql, (tournament_id, tournament_id))


@st.cache_data(show_spinner=False)
def discipline_kpis(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return aggregate discipline KPIs."""
    sql = """
    SELECT
        SUM(yellow_cards) AS total_yellow_cards,
        SUM(red_cards) AS total_red_cards,
        SUM(second_yellow_cards) AS second_yellow_dismissals,
        SUM(sending_offs) AS total_sending_offs,
        SUM(booking_events) AS total_booking_events
    FROM discipline_events;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def discipline_by_tournament(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return discipline totals by tournament year."""
    sql = """
    SELECT t.year, d.tournament_name,
           SUM(d.yellow_cards) AS yellow_cards,
           SUM(d.red_cards) AS red_cards,
           SUM(d.second_yellow_cards) AS second_yellow_cards,
           SUM(d.sending_offs) AS sending_offs,
           SUM(d.booking_events) AS booking_events
    FROM discipline_events d
    INNER JOIN tournaments t ON t.tournament_id = d.tournament_id
    GROUP BY d.tournament_id, d.tournament_name, t.year
    ORDER BY t.year;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def top_disciplined_teams(limit: int = 15, db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return teams with the highest booking totals."""
    sql = """
    SELECT team_id, team_name,
           SUM(yellow_cards) AS yellow_cards,
           SUM(red_cards) AS red_cards,
           SUM(second_yellow_cards) AS second_yellow_cards,
           SUM(booking_events) AS booking_events
    FROM discipline_events
    GROUP BY team_id, team_name
    ORDER BY booking_events DESC, yellow_cards DESC
    LIMIT ?;
    """
    return _query(db_path, sql, (limit,))


@st.cache_data(show_spinner=False)
def top_carded_players(limit: int = 15, db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return players with the highest booking totals."""
    sql = """
    SELECT player_id, given_name, family_name,
           SUM(yellow_cards) AS yellow_cards,
           SUM(red_cards) AS red_cards,
           SUM(second_yellow_cards) AS second_yellow_cards,
           SUM(booking_events) AS booking_events
    FROM discipline_events
    GROUP BY player_id, given_name, family_name
    ORDER BY booking_events DESC, yellow_cards DESC
    LIMIT ?;
    """
    return _query(db_path, sql, (limit,))


@st.cache_data(show_spinner=False)
def discipline_by_decade(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return discipline totals by tournament decade."""
    sql = """
    SELECT (t.year / 10) * 10 AS decade,
           SUM(d.yellow_cards) AS yellow_cards,
           SUM(d.red_cards) AS red_cards,
           SUM(d.booking_events) AS booking_events
    FROM discipline_events d
    INNER JOIN tournaments t ON t.tournament_id = d.tournament_id
    GROUP BY decade
    ORDER BY decade;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def discipline_by_stage(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return an empty result because discipline summary has no stage grain."""
    return pd.DataFrame(columns=["stage_name", "booking_events"])


@st.cache_data(show_spinner=False)
def goal_timeline_kpis(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return aggregate goal-event KPIs."""
    sql = """
    SELECT
        COUNT(*) AS total_goals,
        SUM(CASE WHEN regulation_period = 'first_half' THEN 1 ELSE 0 END) AS first_half_goals,
        SUM(CASE WHEN regulation_period = 'second_half' THEN 1 ELSE 0 END) AS second_half_goals,
        SUM(CASE WHEN regulation_period = 'extra_time' THEN 1 ELSE 0 END) AS extra_time_goals,
        SUM(stoppage_time) AS stoppage_time_goals,
        SUM(opening_goal) AS opening_goals,
        SUM(penalty) AS penalty_goals,
        SUM(own_goal) AS own_goals
    FROM goal_events;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def goals_by_minute(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return goals by normalized event minute."""
    sql = """
    SELECT normalized_event_minute, COUNT(*) AS goals
    FROM goal_events
    WHERE normalized_event_minute IS NOT NULL
    GROUP BY normalized_event_minute
    ORDER BY normalized_event_minute;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def goals_by_period(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return goals by regulation period."""
    sql = """
    SELECT regulation_period, COUNT(*) AS goals
    FROM goal_events
    GROUP BY regulation_period
    ORDER BY goals DESC;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def top_scoring_minutes(limit: int = 15, db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return minutes with most goals."""
    sql = """
    SELECT normalized_event_minute, COUNT(*) AS goals
    FROM goal_events
    WHERE normalized_event_minute IS NOT NULL
    GROUP BY normalized_event_minute
    ORDER BY goals DESC, normalized_event_minute
    LIMIT ?;
    """
    return _query(db_path, sql, (limit,))


@st.cache_data(show_spinner=False)
def penalty_own_goal_trends(db_path: Path = DEFAULT_DB_PATH) -> pd.DataFrame:
    """Return penalty and own-goal trends by tournament."""
    sql = """
    SELECT t.year, g.tournament_name,
           SUM(g.penalty) AS penalty_goals,
           SUM(g.own_goal) AS own_goals
    FROM goal_events g
    INNER JOIN tournaments t ON t.tournament_id = g.tournament_id
    GROUP BY g.tournament_id, g.tournament_name, t.year
    ORDER BY t.year;
    """
    return _query(db_path, sql)


@st.cache_data(show_spinner=False)
def search_all(
    search_term: str,
    limit: int = 100,
    db_path: Path = DEFAULT_DB_PATH,
) -> pd.DataFrame:
    """Search players, teams, tournaments, matches, and available venue fields."""
    term = search_term.strip()
    if not term:
        return pd.DataFrame(columns=["result_type", "id", "name", "detail"])
    pattern = f"%{term}%"
    per_type_limit = max(1, min(limit, 100))
    sql = """
    SELECT * FROM (
        SELECT 'Player' AS result_type, player_id AS id,
               TRIM(
                   COALESCE(NULLIF(given_name, 'not applicable'), '')
                   || ' '
                   || COALESCE(family_name, '')
               ) AS name,
               CAST(goals AS TEXT)
                   || ' goals, '
                   || CAST(appearances AS TEXT)
                   || ' appearances' AS detail
        FROM players
        WHERE given_name LIKE ? OR family_name LIKE ? OR player_id LIKE ?
        LIMIT ?
    )
    UNION ALL
    SELECT * FROM (
        SELECT 'Team' AS result_type, team_id AS id, team_name AS name,
               CAST(wins AS TEXT)
                   || ' wins, '
                   || CAST(matches_played AS TEXT)
                   || ' matches' AS detail
        FROM teams
        WHERE team_name LIKE ? OR team_code LIKE ? OR team_id LIKE ?
        LIMIT ?
    )
    UNION ALL
    SELECT * FROM (
        SELECT 'Tournament' AS result_type, tournament_id AS id, tournament_name AS name,
               CAST(year AS TEXT) || ', winner: ' || COALESCE(winner, 'N/A') AS detail
        FROM tournaments
        WHERE tournament_name LIKE ? OR CAST(year AS TEXT) LIKE ? OR tournament_id LIKE ?
        LIMIT ?
    )
    UNION ALL
    SELECT * FROM (
        SELECT 'Match' AS result_type, match_id AS id, match_name AS name,
               tournament_name || ', ' || COALESCE(match_date, 'date unavailable') AS detail
        FROM matches
        WHERE match_name LIKE ? OR tournament_name LIKE ? OR match_id LIKE ?
        LIMIT ?
    )
    UNION ALL
    SELECT * FROM (
        SELECT 'Venue' AS result_type, 'N/A' AS id, 'Venue data unavailable' AS name,
               'Venue fields are not included in the Phase 6 warehouse.' AS detail
        WHERE ? LIKE '%venue%'
        LIMIT 1
    )
    LIMIT ?;
    """
    params = (
        pattern,
        pattern,
        pattern,
        per_type_limit,
        pattern,
        pattern,
        pattern,
        per_type_limit,
        pattern,
        pattern,
        pattern,
        per_type_limit,
        pattern,
        pattern,
        pattern,
        per_type_limit,
        term.lower(),
        limit,
    )
    return _query(db_path, sql, params)
