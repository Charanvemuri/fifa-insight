"""Streamlit entry point for the FIFA Insight MVP."""

from __future__ import annotations

import streamlit as st

from dashboard.components import app_footer, inject_global_styles
from dashboard.config import APP_NAME, APP_VERSION
from dashboard.data_access import DashboardDataError
from dashboard.pages import (
    about_project,
    discipline_analytics,
    goal_timeline,
    home,
    match_intelligence,
    player_intelligence,
    search_explorer,
    team_intelligence,
    tournament_intelligence,
)

PAGE_GROUPS = {
    "Overview": {
        "🏠 Executive Overview": home.render,
    },
    "Core Analytics": {
        "🏆 Tournament Intelligence": tournament_intelligence.render,
        "⚽ Player Intelligence": player_intelligence.render,
        "🌍 Team Intelligence": team_intelligence.render,
        "📈 Match Intelligence": match_intelligence.render,
    },
    "Specialized Analytics": {
        "🟨 Discipline Analytics": discipline_analytics.render,
        "🕒 Goal Timeline": goal_timeline.render,
        "🔍 Search Explorer": search_explorer.render,
    },
    "Project": {
        "ℹ️ About This Project": about_project.render,
    },
}

PAGES = {label: render for pages in PAGE_GROUPS.values() for label, render in pages.items()}


def main() -> None:
    """Render the selected dashboard page."""
    st.set_page_config(page_title=APP_NAME, page_icon="⚽", layout="wide")
    inject_global_styles()
    st.sidebar.title(APP_NAME)
    st.sidebar.caption("Historical World Cup analytics")
    st.sidebar.caption(f"Version {APP_VERSION}")
    st.sidebar.markdown("---")
    if "selected_page" not in st.session_state:
        st.session_state.selected_page = next(iter(PAGES))

    st.sidebar.caption("Navigation")
    for group, pages in PAGE_GROUPS.items():
        st.sidebar.caption(group)
        for label in pages:
            button_type = "primary" if st.session_state.selected_page == label else "secondary"
            if st.sidebar.button(
                label, key=f"nav_{label}", use_container_width=True, type=button_type
            ):
                st.session_state.selected_page = label

    page_name = st.session_state.selected_page
    try:
        PAGES[page_name]()
    except DashboardDataError as exc:
        st.error(str(exc))
    app_footer()


if __name__ == "__main__":
    main()
