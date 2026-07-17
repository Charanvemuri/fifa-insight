"""Formatting helpers for dashboard display."""

from __future__ import annotations

import math
from typing import Any


def format_int(value: Any) -> str:
    """Format an integer-like value for display."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "N/A"
    return f"{int(value):,}"


def format_float(value: Any, decimals: int = 2) -> str:
    """Format a float-like value for display."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "N/A"
    return f"{float(value):,.{decimals}f}"


def format_percent(value: Any, decimals: int = 1) -> str:
    """Format a percentage value for display."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "N/A"
    return f"{float(value):,.{decimals}f}%"


def player_display_name(given_name: Any, family_name: Any) -> str:
    """Create a readable player name while handling missing/not-applicable values."""
    given = "" if given_name is None else str(given_name)
    family = "" if family_name is None else str(family_name)
    if given.lower() == "not applicable":
        given = ""
    return " ".join(part for part in [given, family] if part).strip() or "Unknown player"
