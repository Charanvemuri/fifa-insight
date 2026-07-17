"""Plotly chart builders for the Streamlit dashboard."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from dashboard.config import COLOR_PALETTE

CHART_HEIGHT = 390
PLOT_TEMPLATE = "plotly_white"
FONT_FAMILY = "Inter, Arial, sans-serif"
CHART_CONFIG = {
    "displayModeBar": False,
    "responsive": True,
}
RESULT_COLORS = {
    "Wins": COLOR_PALETTE["positive"],
    "Draws": COLOR_PALETTE["neutral"],
    "Losses": COLOR_PALETTE["negative"],
}


def apply_chart_layout(fig: go.Figure, title: str, height: int = CHART_HEIGHT) -> go.Figure:
    """Apply consistent visual defaults to all dashboard charts."""
    fig.update_layout(
        template=PLOT_TEMPLATE,
        title={"text": title, "font": {"size": 16}},
        font={"family": FONT_FAMILY, "size": 12},
        height=height,
        margin={"l": 28, "r": 32, "t": 62, "b": 48},
        legend_title_text="",
        hoverlabel={"font_size": 12},
    )
    return fig


def empty_figure(title: str) -> go.Figure:
    """Return an empty figure with a readable title."""
    fig = go.Figure()
    apply_chart_layout(fig, title)
    fig.update_layout(xaxis_title="", yaxis_title="")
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
    fig = px.bar(plot_df, x=x, y=y, color=color, labels=labels, hover_data=plot_df.columns)
    if color is None:
        fig.update_traces(marker_color=COLOR_PALETTE["comparison"])
    fig.update_layout(showlegend=color is not None, xaxis_tickangle=-35)
    fig.update_traces(hovertemplate="%{x}<br>%{y}<extra></extra>")
    return apply_chart_layout(fig, title)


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
    fig = px.line(plot_df, x=x, y=y, color=color, markers=True, labels=labels)
    if color is None:
        fig.update_traces(line_color=COLOR_PALETTE["trend"], marker_color=COLOR_PALETTE["trend"])
    fig.update_traces(hovertemplate="%{x}<br>%{y}<extra></extra>")
    return apply_chart_layout(fig, title)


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
        labels=labels | {"value": "Value", "metric": "Metric"},
    )
    fig.update_layout(xaxis_tickangle=-35)
    return apply_chart_layout(fig, title)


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
    fig = px.scatter(df, x=x, y=y, hover_name=hover_name, labels=labels)
    return apply_chart_layout(fig, title)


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
    fig = px.bar(plot_df, x=x, y=y, labels=labels)
    fig.update_traces(marker_color=COLOR_PALETTE["goals"])
    return apply_chart_layout(fig, title)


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
        labels=labels | {"value": "Value", "metric": "Metric"},
    )
    fig.update_layout(barmode="stack", xaxis_tickangle=-35)
    return apply_chart_layout(fig, title)


def horizontal_bar_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    labels: dict[str, str],
    hover_data: list[str] | None = None,
    text: str | None = None,
) -> go.Figure:
    """Build a horizontal bar chart for long labels."""
    if df.empty or x not in df.columns or y not in df.columns:
        return empty_figure(title)
    plot_df = df.sort_values(x, ascending=True)
    custom_data = hover_data if hover_data else None
    fig = px.bar(
        plot_df,
        x=x,
        y=y,
        orientation="h",
        labels=labels,
        hover_data=hover_data,
        custom_data=custom_data,
        text=text,
    )
    fig.update_traces(marker_color=COLOR_PALETTE["primary"])
    if hover_data and "team_name" in hover_data:
        hovertemplate = (
            f"%{{y}}<br>Team: %{{customdata[0]}}<br>{labels.get(x, x)}: %{{x}}<extra></extra>"
        )
    else:
        hovertemplate = f"%{{y}}<br>{labels.get(x, x)}: %{{x}}<extra></extra>"
    fig.update_traces(
        textposition="outside",
        cliponaxis=False,
        hovertemplate=hovertemplate,
    )
    fig.update_layout(yaxis_title="", xaxis_title=labels.get(x, x), showlegend=False)
    return apply_chart_layout(fig, title)


def horizontal_stacked_bar_chart(
    df: pd.DataFrame,
    y: str,
    x_columns: list[str],
    title: str,
    labels: dict[str, str],
    colors: dict[str, str] | None = None,
) -> go.Figure:
    """Build a horizontal stacked bar chart from several numeric columns."""
    if df.empty or y not in df.columns or not all(col in df.columns for col in x_columns):
        return empty_figure(title)
    label_map = {"wins": "Wins", "draws": "Draws", "losses": "Losses"}
    plot_df = df[[y, *x_columns]].melt(id_vars=y, var_name="result", value_name="matches")
    plot_df["result"] = plot_df["result"].map(label_map).fillna(plot_df["result"])
    fig = px.bar(
        plot_df,
        x="matches",
        y=y,
        color="result",
        orientation="h",
        labels=labels | {"matches": "Matches", "result": "Result"},
        color_discrete_map=colors or RESULT_COLORS,
    )
    fig.update_layout(barmode="stack", yaxis_title="", xaxis_title="Matches")
    fig.update_traces(hovertemplate="%{y}<br>%{fullData.name}: %{x}<extra></extra>")
    return apply_chart_layout(fig, title)
