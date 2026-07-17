"""Plotly chart builders for the Streamlit dashboard."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def empty_figure(title: str) -> go.Figure:
    """Return an empty figure with a readable title."""
    fig = go.Figure()
    fig.update_layout(title=title, xaxis_title="", yaxis_title="")
    fig.add_annotation(text="No data available", showarrow=False, x=0.5, y=0.5)
    return fig


def bar_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    labels: dict[str, str],
    color: str | None = None,
) -> go.Figure:
    """Build a sorted bar chart with safe empty handling."""
    if df.empty or x not in df.columns or y not in df.columns:
        return empty_figure(title)
    plot_df = df.sort_values(y, ascending=False)
    fig = px.bar(
        plot_df, x=x, y=y, color=color, title=title, labels=labels, hover_data=plot_df.columns
    )
    fig.update_layout(showlegend=color is not None, xaxis_tickangle=-35)
    return fig


def line_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    labels: dict[str, str],
    color: str | None = None,
) -> go.Figure:
    """Build a line chart with safe empty handling."""
    if df.empty or x not in df.columns or y not in df.columns:
        return empty_figure(title)
    plot_df = df.sort_values(x)
    return px.line(plot_df, x=x, y=y, color=color, markers=True, title=title, labels=labels)


def grouped_bar_chart(
    df: pd.DataFrame,
    x: str,
    y_columns: list[str],
    title: str,
    labels: dict[str, str],
) -> go.Figure:
    """Build a grouped bar chart from multiple numeric columns."""
    if df.empty or x not in df.columns or not all(col in df.columns for col in y_columns):
        return empty_figure(title)
    plot_df = df[[x, *y_columns]].melt(id_vars=x, var_name="metric", value_name="value")
    fig = px.bar(
        plot_df,
        x=x,
        y="value",
        color="metric",
        barmode="group",
        title=title,
        labels=labels | {"value": "Value", "metric": "Metric"},
    )
    fig.update_layout(xaxis_tickangle=-35)
    return fig


def scatter_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    labels: dict[str, str],
    hover_name: str | None = None,
) -> go.Figure:
    """Build a scatter chart with safe empty handling."""
    if df.empty or x not in df.columns or y not in df.columns:
        return empty_figure(title)
    return px.scatter(df, x=x, y=y, hover_name=hover_name, title=title, labels=labels)


def histogram_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    labels: dict[str, str],
) -> go.Figure:
    """Build a bar-style histogram from pre-aggregated values."""
    if df.empty or x not in df.columns or y not in df.columns:
        return empty_figure(title)
    plot_df = df.sort_values(x)
    return px.bar(plot_df, x=x, y=y, title=title, labels=labels)


def stacked_bar_chart(
    df: pd.DataFrame,
    x: str,
    y_columns: list[str],
    title: str,
    labels: dict[str, str],
) -> go.Figure:
    """Build a stacked bar chart from several numeric columns."""
    if df.empty or x not in df.columns or not all(col in df.columns for col in y_columns):
        return empty_figure(title)
    plot_df = df[[x, *y_columns]].melt(id_vars=x, var_name="metric", value_name="value")
    fig = px.bar(
        plot_df,
        x=x,
        y="value",
        color="metric",
        title=title,
        labels=labels | {"value": "Value", "metric": "Metric"},
    )
    fig.update_layout(barmode="stack", xaxis_tickangle=-35)
    return fig
