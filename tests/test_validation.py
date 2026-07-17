from __future__ import annotations

import pandas as pd

from fifa_world_cup_player_analytics.data.validation import (
    count_duplicate_rows,
    detect_malformed_dates,
    validate_primary_key,
    validate_required_columns,
)


def test_required_column_validation_reports_missing_columns() -> None:
    df = pd.DataFrame({"player_id": ["P-1"], "family_name": ["Example"]})

    missing = validate_required_columns(df, ["player_id", "given_name"])

    assert missing == ["given_name"]


def test_duplicate_detection_counts_exact_duplicate_rows() -> None:
    df = pd.DataFrame(
        [
            {"team_id": "T-1", "team_name": "A"},
            {"team_id": "T-1", "team_name": "A"},
            {"team_id": "T-2", "team_name": "B"},
        ]
    )

    assert count_duplicate_rows(df) == 1


def test_primary_key_validation_detects_duplicates() -> None:
    df = pd.DataFrame({"match_id": ["M-1", "M-1"], "score": ["1-0", "1-0"]})

    issues = validate_primary_key(df, ("match_id",))

    assert any("duplicate" in issue for issue in issues)


def test_date_validation_detects_malformed_dates() -> None:
    df = pd.DataFrame({"match_date": ["2022-12-18", "bad-date", None]})

    malformed = detect_malformed_dates(df, ("match_date",))

    assert malformed == {"match_date": 1}
