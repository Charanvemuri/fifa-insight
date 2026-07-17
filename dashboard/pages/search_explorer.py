"""Search Explorer page."""

from __future__ import annotations

import streamlit as st

from dashboard import data_access as data
from dashboard.components import dataframe_with_download, page_title


def render() -> None:
    """Render Search Explorer."""
    page_title(
        "Search Explorer",
        "Search across players, teams, tournaments, matches, and warehouse availability notes.",
    )
    st.caption(
        "Search is case-insensitive, partial-match friendly, parameterized, "
        "and limited for responsiveness."
    )

    search_term = st.sidebar.text_input("Search term", value="")
    limit = st.sidebar.slider("Maximum results", min_value=10, max_value=200, value=100, step=10)

    if not search_term.strip():
        st.info("Enter a player, team, tournament, match, year, or venue-related search term.")
        return

    results = data.search_all(search_term, limit=limit)
    if results.empty:
        st.info("No results found.")
        return

    st.markdown(
        "Use the result type as navigation guidance: players go to Player Intelligence, "
        "teams to Team Intelligence, "
        "tournaments and matches to Tournament or Match Intelligence."
    )
    dataframe_with_download(results, "search results", "search_results.csv")
