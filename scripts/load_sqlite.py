"""Build the FIFA Insight SQLite analytics warehouse."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from database.load_database import build_database  # noqa: E402


def main() -> int:
    """Build the SQLite database and fail if validation finds issues."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    issues = build_database(
        PROJECT_ROOT / "database/fifa_world_cup.db", PROJECT_ROOT / "data/processed/analytics"
    )
    if issues:
        for issue in issues:
            logging.error(issue)
        return 1
    logging.info("SQLite warehouse built and validated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
