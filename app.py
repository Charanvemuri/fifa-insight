"""Streamlit entry point for the FIFA Insight MVP."""

from __future__ import annotations

import streamlit as st

from dashboard.config import APP_NAME, APP_VERSION
from dashboard.data_access import DashboardDataError
from dashboard.pages import (
    discipline_analytics,
    goal_timeline,
    home,
    match_intelligence,
    player_intelligence,
    search_explorer,
    team_intelligence,
    tournament_intelligence,
)

PAGES = {
    "Home / Executive Overview": home.render,
    "Tournament Intelligence": tournament_intelligence.render,
    "Player Intelligence": player_intelligence.render,
    "Team Intelligence": team_intelligence.render,
    "Match Intelligence": match_intelligence.render,
    "Discipline Analytics": discipline_analytics.render,
    "Goal Timeline Analytics": goal_timeline.render,
    "Search Explorer": search_explorer.render,
}


def main() -> None:
    """Render the selected dashboard page."""
    st.set_page_config(page_title=APP_NAME, page_icon="⚽", layout="wide")
    st.sidebar.title(APP_NAME)
    st.sidebar.caption("Historical World Cup analytics")
    st.sidebar.caption(f"Version {APP_VERSION}")
    st.sidebar.markdown("---")
    page_name = st.sidebar.radio("Navigation", list(PAGES.keys()))
    try:
        PAGES[page_name]()
    except DashboardDataError as exc:
        st.error(str(exc))


if __name__ == "__main__":
    main()
