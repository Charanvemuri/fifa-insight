"""Reusable Streamlit UI components."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard.formatting import format_float, format_int


def page_title(title: str, subtitle: str) -> None:
    """Render a consistent page title."""
    st.header(title)
    st.caption(subtitle)


def metric_row(metrics: list[tuple[str, object, str]]) -> None:
    """Render KPI cards in a single row."""
    columns = st.columns(len(metrics))
    for column, (label, value, kind) in zip(columns, metrics, strict=True):
        if kind == "text":
            display = "N/A" if value is None else str(value)
        elif kind == "float":
            display = format_float(value)
        else:
            display = format_int(value)
        column.metric(label, display)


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


def metric_definitions(definitions: dict[str, str]) -> None:
    """Render metric definitions in an expander."""
    with st.expander("Metric definitions"):
        for metric, definition in definitions.items():
            st.markdown(f"**{metric}:** {definition}")
