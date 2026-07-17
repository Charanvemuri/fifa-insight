"""Recruiter-facing project overview page."""

from __future__ import annotations

import streamlit as st

from dashboard.components import info_card_grid, page_header, section_divider
from dashboard.config import AUTHOR_NAME, GITHUB_REPOSITORY_URL, LIVE_APP_URL

REQUIRED_SECTIONS = (
    "Project Overview",
    "Architecture",
    "Data Pipeline",
    "Technology Stack",
    "Database Design",
    "Engineering Decisions",
    "Key Challenges",
    "Validation and Quality",
    "Known Limitations",
    "Portfolio Links",
)


def render() -> None:
    """Render the About This Project page."""
    page_header(
        "About This Project",
        "A recruiter-facing summary of the product, architecture, engineering choices, "
        "and quality strategy.",
    )

    section_divider("Project Overview")
    st.markdown(
        """
        **Business problem:** World Cup history is rich but scattered across tournament,
        team, player, match, goal, and discipline records.

        **Project objective:** Turn a licensed public dataset into a reproducible analytics
        product with validated data pipelines, a SQLite warehouse, and a polished Streamlit UI.

        **Audience:** Recruiters, hiring managers, data teams, and portfolio reviewers.

        **Value delivered:** A compact analytics platform that demonstrates data engineering,
        SQL modeling, validation, testing, visualization, and product-minded dashboard design.
        """
    )

    section_divider("Architecture")
    st.image("assets/architecture_diagram.png", caption="FIFA Insight architecture")
    st.markdown(
        """
        Raw Data → Validation → Cleaning → Feature Engineering → SQLite Warehouse
        → Query Layer → Streamlit Dashboard.

        Each layer has a narrow responsibility: raw files are preserved, validations make
        data quality visible, cleaned outputs are reproducible, features are generated from
        confirmed source columns, and Streamlit queries the warehouse rather than raw files.
        """
    )

    section_divider("Data Pipeline")
    st.image("assets/data_pipeline.png", caption="FIFA Insight data pipeline")
    st.markdown(
        """
        The pipeline ingests raw source files, validates required columns and relationships,
        cleans values without inventing unknown data, creates analytics-ready tables, loads
        those tables into SQLite, and exposes cached parameterized dashboard queries.
        """
    )

    section_divider("Technology Stack")
    info_card_grid(
        [
            ("Python", "Core language for pipeline, warehouse loading, tests, and app code."),
            ("Pandas", "Data inspection, validation, cleaning, and feature table creation."),
            ("SQLite", "Portable analytics warehouse committed with the dashboard."),
            ("Streamlit", "Interactive recruiter-facing analytics application."),
            ("Plotly", "Responsive charts with readable hover details and labels."),
            ("Pytest", "Automated checks for data, features, database, and dashboard behavior."),
            ("Ruff", "Linting and formatting for consistent Python code quality."),
            ("GitHub Actions", "CI workflow for linting, tests, and app import checks."),
            ("Docker support", "Optional container runtime for local reproducibility."),
        ]
    )

    section_divider("Database Design")
    st.markdown(
        """
        Important warehouse tables include `tournaments`, `teams`, `matches`, `players`,
        `goal_events`, `discipline_events`, `player_tournament_summary`,
        `team_tournament_summary`, `team_all_time_summary`, and `tournament_summary`.

        Discipline analytics use an aggregated discipline-summary grain rather than a raw
        booking-event table, so stage-level card analysis is intentionally limited.
        """
    )

    section_divider("Engineering Decisions")
    st.markdown(
        """
        - **SQLite** was chosen because it is portable, transparent, and easy to deploy
          with Streamlit.
        - The dashboard queries the warehouse instead of CSV files to mimic a
          production analytics layer.
        - Unsupported metrics were excluded because the confirmed schema does not contain them.
        - Parameterized SQL and cached reads reduce injection risk and improve app responsiveness.
        - Validation and reconciliation tests protect joins, row counts, and aggregate consistency.
        """
    )

    section_divider("Key Challenges")
    st.markdown(
        """
        - Some source birth-date values were invalid and had to be logged without
          inventing replacements.
        - Advanced metrics such as assists, xG, shots, passes, tackles, and
          minutes played are unavailable.
        - Discipline data is summarized, not raw booking-event grain.
        - Historical team identities must be preserved rather than merged casually.
        - The dashboard navigation had to remain responsive while supporting a broad page set.
        """
    )

    section_divider("Validation and Quality")
    st.markdown(
        """
        - 43 automated tests.
        - Ruff linting and formatting.
        - Database row-count and foreign-key validation.
        - Feature reconciliation for tournament, team, player, and goal aggregates.
        - CI workflow for repeatable quality checks.
        - All eight analytics pages plus this About page are validated locally before release.
        """
    )

    section_divider("Known Limitations")
    st.markdown(
        """
        This project does not calculate assists, xG, shots, passing statistics, tackles,
        minutes played, per-90 metrics, or player ratings.

        Attendance, referee, and venue coverage may be unavailable in the warehouse.
        Discipline analytics are aggregated and do not represent raw booking events.
        """
    )

    section_divider("Portfolio Links")
    st.markdown(
        f"""
        - GitHub repository: [{GITHUB_REPOSITORY_URL}]({GITHUB_REPOSITORY_URL})
        - Live Streamlit app: [{LIVE_APP_URL}]({LIVE_APP_URL})
        - Author: {AUTHOR_NAME}
        """
    )
