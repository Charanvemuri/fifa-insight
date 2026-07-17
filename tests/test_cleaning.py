from __future__ import annotations

from pathlib import Path

import pandas as pd

from fifa_world_cup_player_analytics.data.cleaning import (
    convert_dates,
    convert_numeric,
    hash_files,
    normalize_booleans,
    strip_whitespace,
)


def test_date_parsing_preserves_missing_and_logs_malformed() -> None:
    df = pd.DataFrame({"match_date": ["2022-12-18", "not-a-date", None]})

    cleaned, malformed = convert_dates(df, ("match_date",))

    assert cleaned.loc[0, "match_date"] == "2022-12-18"
    assert pd.isna(cleaned.loc[1, "match_date"])
    assert pd.isna(cleaned.loc[2, "match_date"])
    assert malformed == {"match_date": 1}


def test_numeric_conversion_coerces_invalid_values_without_zero_fill() -> None:
    df = pd.DataFrame({"goals_for": ["2", "bad", None]})

    cleaned, invalid = convert_numeric(df, ("goals_for",))

    assert int(cleaned.loc[0, "goals_for"]) == 2
    assert pd.isna(cleaned.loc[1, "goals_for"])
    assert pd.isna(cleaned.loc[2, "goals_for"])
    assert invalid == {"goals_for": 1}


def test_whitespace_cleanup_strips_edges_only() -> None:
    df = pd.DataFrame({"team_name": [" Brazil ", "South Korea"]})

    cleaned, changed = strip_whitespace(df)

    assert cleaned["team_name"].tolist() == ["Brazil", "South Korea"]
    assert changed == 1


def test_boolean_normalization_uses_nullable_boolean() -> None:
    df = pd.DataFrame({"home_team": [1, 0, None, "bad"]})

    cleaned, invalid = normalize_booleans(df, ("home_team",))

    assert cleaned["home_team"].tolist()[:3] == [True, False, pd.NA]
    assert pd.isna(cleaned.loc[3, "home_team"])
    assert invalid == {"home_team": 1}


def test_missing_values_are_preserved_during_numeric_conversion() -> None:
    df = pd.DataFrame({"shirt_number": [None]})

    cleaned, invalid = convert_numeric(df, ("shirt_number",))

    assert pd.isna(cleaned.loc[0, "shirt_number"])
    assert invalid == {}


def test_raw_file_hash_is_unchanged_when_only_read(tmp_path: Path) -> None:
    raw_file = tmp_path / "raw.csv"
    raw_file.write_text("team_id,team_name\nT-1,Brazil\n", encoding="utf-8")
    before = hash_files([raw_file])

    _ = pd.read_csv(raw_file)

    after = hash_files([raw_file])
    assert before == after
