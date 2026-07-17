"""Reusable Streamlit UI components."""

from __future__ import annotations

from html import escape

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from dashboard.charts import CHART_CONFIG
from dashboard.config import (
    AUTHOR_NAME,
    DATASET_COVERAGE_SHORT,
    DATASET_LICENSE,
    DATASET_NAME,
    GITHUB_REPOSITORY_URL,
)
from dashboard.formatting import format_float, format_int, format_text

__all__ = [
    "app_footer",
    "context_caption",
    "dataframe_with_download",
    "empty_state",
    "footer_text",
    "info_card_grid",
    "inject_global_styles",
    "insight_box",
    "metric_definitions",
    "metric_row",
    "page_header",
    "page_title",
    "product_hero",
    "render_chart",
    "section_divider",
    "team_rankings_display_frame",
    "team_rankings_table",
]


def inject_global_styles() -> None:
    """Inject small app-level CSS refinements."""
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        .fi-hero {
            background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
            border: 1px solid #dbe2ea;
            border-radius: 10px;
            margin-bottom: 1.25rem;
            padding: 1.5rem 1.6rem;
        }
        .fi-hero h1 {
            color: #0f172a;
            font-size: 2.35rem;
            line-height: 1.12;
            margin: 0 0 0.35rem;
        }
        .fi-hero-subtitle {
            color: #1f2937;
            font-size: 1.1rem;
            font-weight: 650;
            margin: 0 0 0.35rem;
        }
        .fi-hero-tech {
            color: #526070;
            font-size: 0.95rem;
            margin-bottom: 0.8rem;
        }
        .fi-hero-description {
            color: #374151;
            font-size: 1rem;
            line-height: 1.55;
            margin: 0;
            max-width: 860px;
        }
        .fi-hero-caption {
            color: #6b7280;
            font-size: 0.82rem;
            margin-top: 0.75rem;
        }
        .fi-page-header {
            border-bottom: 1px solid #e5e7eb;
            margin-bottom: 1.25rem;
            padding-bottom: 0.9rem;
        }
        .fi-page-header h1 {
            font-size: 2rem;
            line-height: 1.2;
            margin-bottom: 0.35rem;
        }
        .fi-page-header p {
            color: #4b5563;
            font-size: 0.98rem;
            margin: 0;
        }
        .fi-context {
            color: #1f2937;
            font-size: 0.9rem;
            margin-top: 0.45rem;
        }
        .fi-kpi-grid {
            display: grid;
            gap: 1rem;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            margin: 0.75rem 0 0.65rem;
        }
        .fi-kpi-card {
            background: #ffffff;
            border: 1px solid #dbe2ea;
            border-radius: 8px;
            min-height: 94px;
            padding: 1.05rem 1.1rem;
        }
        .fi-kpi-label {
            color: #526070;
            font-size: 0.78rem;
            font-weight: 650;
            letter-spacing: 0.02em;
            line-height: 1.2;
            margin-bottom: 0.45rem;
            text-transform: uppercase;
        }
        .fi-kpi-value {
            color: #111827;
            font-size: 1.55rem;
            font-weight: 720;
            line-height: 1.1;
            overflow-wrap: anywhere;
        }
        .fi-section {
            border-top: 1px solid #eef2f6;
            margin-top: 2rem;
            padding-top: 1.25rem;
        }
        .fi-insight {
            background: #f8fafc;
            border-left: 4px solid #2563eb;
            color: #1f2937;
            margin: 0.75rem 0 1.25rem;
            padding: 0.85rem 1rem;
        }
        .fi-card-grid {
            display: grid;
            gap: 1rem;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            margin: 1rem 0;
        }
        .fi-info-card {
            background: #ffffff;
            border: 1px solid #dbe2ea;
            border-radius: 8px;
            min-height: 118px;
            padding: 1rem;
        }
        .fi-info-card h3 {
            color: #0f172a;
            font-size: 1rem;
            margin: 0 0 0.45rem;
        }
        .fi-info-card p {
            color: #4b5563;
            font-size: 0.93rem;
            line-height: 1.45;
            margin: 0;
        }
        .fi-footer {
            border-top: 1px solid #eef2f6;
            color: #6b7280;
            font-size: 0.84rem;
            margin-top: 2rem;
            padding-top: 1rem;
        }
        .fi-footer a {
            color: #2563eb;
            text-decoration: none;
        }
        section[data-testid="stSidebar"] .stMarkdown p {
            color: #6b7280;
            font-size: 0.84rem;
            margin-bottom: 0.2rem;
        }
        section[data-testid="stSidebar"] button {
            border-radius: 8px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, description: str, context: str | None = None) -> None:
    """Render a consistent page header with optional filter context."""
    context_html = f'<div class="fi-context">{context}</div>' if context else ""
    st.markdown(
        f"""
        <div class="fi-page-header">
          <h1>{title}</h1>
          <p>{description}</p>
          {context_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def page_title(title: str, subtitle: str) -> None:
    """Render a consistent page title."""
    page_header(title, subtitle)


def product_hero(
    title: str,
    subtitle: str,
    technology_line: str,
    description: str,
    caption: str | None = None,
) -> None:
    """Render the Executive Overview product hero."""
    caption_html = f'<div class="fi-hero-caption">{escape(caption)}</div>' if caption else ""
    st.markdown(
        f"""
        <div class="fi-hero">
          <h1>{escape(title)}</h1>
          <div class="fi-hero-subtitle">{escape(subtitle)}</div>
          <div class="fi-hero-tech">{escape(technology_line)}</div>
          <p class="fi-hero-description">{escape(description)}</p>
          {caption_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_row(metrics: list[tuple[str, object, str]]) -> None:
    """Render KPI cards in a single row."""
    cards = []
    for label, value, kind in metrics:
        if kind == "text":
            display = format_text(value)
        elif kind == "float":
            display = format_float(value)
        else:
            display = format_int(value)
        cards.append(
            '<div class="fi-kpi-card">'
            f'<div class="fi-kpi-label">{label}</div>'
            f'<div class="fi-kpi-value">{display}</div>'
            "</div>"
        )
    st.markdown(
        f'<div class="fi-kpi-grid">{"".join(cards)}</div>',
        unsafe_allow_html=True,
    )


def context_caption(text: str) -> None:
    """Render subtle context text below a section."""
    st.caption(text)


def render_chart(fig: go.Figure) -> None:
    """Render a Plotly chart with consistent Streamlit options."""
    st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)


def section_divider(title: str | None = None) -> None:
    """Render a light section divider."""
    st.markdown('<div class="fi-section"></div>', unsafe_allow_html=True)
    if title:
        st.subheader(title)


def insight_box(insights: list[str]) -> None:
    """Render deterministic chart insights."""
    visible = [insight for insight in insights if insight]
    if not visible:
        return
    st.markdown(
        '<div class="fi-insight">' + "<br>".join(f"• {insight}" for insight in visible) + "</div>",
        unsafe_allow_html=True,
    )


def info_card_grid(cards: list[tuple[str, str]]) -> None:
    """Render a responsive grid of small informational cards."""
    html = "".join(
        f'<div class="fi-info-card"><h3>{escape(title)}</h3><p>{escape(body)}</p></div>'
        for title, body in cards
    )
    st.markdown(f'<div class="fi-card-grid">{html}</div>', unsafe_allow_html=True)


def empty_state(message: str) -> None:
    """Render a consistent empty-state message."""
    st.info(message)


def dataframe_with_download(df: pd.DataFrame, label: str, filename: str) -> None:
    """Render a dataframe and CSV download button."""
    if df.empty:
        empty_state("No rows match the current filters.")
        return
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.download_button(
        label=f"Download {label}",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=filename,
        mime="text/csv",
    )


def team_rankings_display_frame(df: pd.DataFrame) -> pd.DataFrame:
    """Return recruiter-friendly display columns for all-time team rankings."""
    display_columns = {
        "team_name": "Team",
        "wins": "Wins",
        "draws": "Draws",
        "losses": "Losses",
        "goals_for": "Goals For",
        "goals_against": "Goals Against",
        "goal_difference": "Goal Difference",
        "points": "Points",
        "win_percentage": "Win Percentage",
    }
    available = [column for column in display_columns if column in df.columns]
    display_df = df[available].rename(columns=display_columns).copy()
    if "Wins" in display_df.columns:
        display_df = display_df.sort_values("Wins", ascending=False)
    for column in [
        "Wins",
        "Draws",
        "Losses",
        "Goals For",
        "Goals Against",
        "Goal Difference",
        "Points",
    ]:
        if column in display_df.columns:
            display_df[column] = display_df[column].map(format_int)
    if "Win Percentage" in display_df.columns:
        display_df["Win Percentage"] = display_df["Win Percentage"].map(
            lambda value: "N/A" if format_float(value) == "N/A" else f"{float(value):.2f}%"
        )
    return display_df


def team_rankings_table(df: pd.DataFrame) -> None:
    """Render the all-time team rankings table and download button."""
    display_df = team_rankings_display_frame(df)
    if display_df.empty:
        empty_state("No team rankings are available.")
        return
    st.dataframe(display_df, use_container_width=True, hide_index=True)
    st.download_button(
        label="Download all-time team rankings",
        data=display_df.to_csv(index=False).encode("utf-8"),
        file_name="all_time_team_rankings.csv",
        mime="text/csv",
    )


def footer_text() -> str:
    """Return footer text for tests and rendering."""
    return (
        f"Dataset: {DATASET_NAME} | {DATASET_COVERAGE_SHORT} | "
        f"License: {DATASET_LICENSE} | Built by: {AUTHOR_NAME}"
    )


def app_footer() -> None:
    """Render the shared app footer."""
    st.markdown(
        f"""
        <div class="fi-footer">
          {escape(footer_text())} |
          <a href="{GITHUB_REPOSITORY_URL}" target="_blank" rel="noopener noreferrer">
            GitHub repository
          </a>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_definitions(definitions: dict[str, str]) -> None:
    """Render metric definitions in an expander."""
    with st.expander("Metric definitions"):
        for metric, definition in definitions.items():
            st.markdown(f"**{metric}:** {definition}")
