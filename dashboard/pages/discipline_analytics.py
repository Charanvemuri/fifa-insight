"""Discipline Analytics page."""

from __future__ import annotations

import streamlit as st

from dashboard import data_access as data
from dashboard.charts import bar_chart, line_chart, stacked_bar_chart
from dashboard.components import dataframe_with_download, metric_definitions, metric_row, page_title
from dashboard.formatting import player_display_name


def render() -> None:
    """Render Discipline Analytics."""
    page_title(
        "Discipline Analytics", "Aggregated yellow-card, red-card, and sending-off analysis."
    )
    st.caption(
        "This page uses discipline-summary grain: one player/team/tournament record, "
        "not raw booking events."
    )

    kpis = data.discipline_kpis().iloc[0]
    metric_row(
        [
            ("Yellow cards", kpis["total_yellow_cards"], "int"),
            ("Red cards", kpis["total_red_cards"], "int"),
            ("Second yellows", kpis["second_yellow_dismissals"], "int"),
            ("Sending-offs", kpis["total_sending_offs"], "int"),
            ("Booking events", kpis["total_booking_events"], "int"),
        ]
    )
    metric_definitions(
        {
            "Booking events": "Aggregated source booking count in the discipline summary.",
            "Second yellows": "Second-yellow card totals from the source booking fields.",
        }
    )

    by_tournament = data.discipline_by_tournament()
    teams = data.top_disciplined_teams()
    players = data.top_carded_players().assign(
        player_name=lambda df: df.apply(
            lambda row: player_display_name(row["given_name"], row["family_name"]), axis=1
        )
    )
    by_decade = data.discipline_by_decade()

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            stacked_bar_chart(
                by_tournament,
                "tournament_name",
                ["yellow_cards", "red_cards"],
                "Cards by tournament",
                {"tournament_name": "Tournament"},
            ),
            use_container_width=True,
        )
    with col2:
        st.plotly_chart(
            bar_chart(
                teams,
                "team_name",
                "booking_events",
                "Top disciplined teams",
                {"team_name": "Team", "booking_events": "Booking events"},
            ),
            use_container_width=True,
        )

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(
            bar_chart(
                players,
                "player_name",
                "booking_events",
                "Top carded players",
                {"player_name": "Player", "booking_events": "Booking events"},
            ),
            use_container_width=True,
        )
    with col4:
        st.plotly_chart(
            stacked_bar_chart(
                by_tournament,
                "tournament_name",
                ["yellow_cards", "red_cards", "second_yellow_cards"],
                "Yellow versus red cards",
                {"tournament_name": "Tournament"},
            ),
            use_container_width=True,
        )

    col5, col6 = st.columns(2)
    with col5:
        st.plotly_chart(
            line_chart(
                by_decade,
                "decade",
                "booking_events",
                "Discipline trend by decade",
                {"decade": "Decade", "booking_events": "Booking events"},
            ),
            use_container_width=True,
        )
    with col6:
        st.info(
            "Cards by stage are not available because the discipline summary table "
            "does not include stage-level grain."
        )

    st.subheader("Top carded players")
    dataframe_with_download(players, "top carded players", "top_carded_players.csv")
