"""Player Intelligence page."""

from __future__ import annotations

import streamlit as st

from dashboard import data_access as data
from dashboard.charts import bar_chart, grouped_bar_chart
from dashboard.components import dataframe_with_download, metric_definitions, metric_row, page_title
from dashboard.formatting import player_display_name

SUPPORTED_PLAYER_METRICS = (
    "appearances",
    "starts",
    "substitute_appearances",
    "goals",
    "penalty_goals",
    "own_goals",
    "yellow_cards",
    "red_cards",
)


def render() -> None:
    """Render player intelligence."""
    page_title(
        "Player Intelligence",
        "Search players and inspect supported appearance, scoring, and card metrics.",
    )

    tournaments = data.tournament_list()
    tournament_options = ["All tournaments", *tournaments["tournament_name"].tolist()]
    selected_tournament = st.sidebar.selectbox("Tournament filter", tournament_options)
    tournament_id = None
    if selected_tournament != "All tournaments":
        tournament_id = tournaments.loc[
            tournaments["tournament_name"] == selected_tournament, "tournament_id"
        ].iloc[0]

    search_term = st.sidebar.text_input("Search player", value="")
    search_results = data.player_search(
        search_term=search_term, tournament_id=tournament_id, limit=100
    )
    if search_results.empty:
        st.info("No players match the current search and tournament filter.")
        return
    search_results = search_results.assign(
        player_name=search_results.apply(
            lambda row: player_display_name(row["given_name"], row["family_name"]), axis=1
        )
    )
    selected_player_name = st.sidebar.selectbox("Player", search_results["player_name"].tolist())
    player_id = search_results.loc[
        search_results["player_name"] == selected_player_name, "player_id"
    ].iloc[0]

    summary = data.player_summary(player_id=player_id, tournament_id=tournament_id)
    if summary.empty:
        st.info("No player summary is available for the selected filters.")
        return
    card = summary.iloc[0]
    metric_row(
        [
            ("Appearances", card["appearances"], "int"),
            ("Starts", card["starts"], "int"),
            ("Substitute apps", card["substitute_appearances"], "int"),
            ("Goals", card["goals"], "int"),
            ("Penalty goals", card["penalty_goals"], "int"),
            ("Own goals", card["own_goals"], "int"),
            ("Yellow cards", card["yellow_cards"], "int"),
            ("Red cards", card["red_cards"], "int"),
        ]
    )
    metric_definitions(
        {
            "Appearances": "Distinct match appearances in the source appearance table.",
            "Goals": "Non-own goal records credited to the player.",
            "Own goals": "Own-goal records tracked separately from player goals.",
            "Cards": "Aggregated booking fields from the source data.",
        }
    )

    top_scorers = data.top_goal_scorers(limit=15, tournament_id=tournament_id)
    top_scorers = top_scorers.assign(
        player_name=top_scorers.apply(
            lambda row: player_display_name(row["given_name"], row["family_name"]), axis=1
        )
    )
    goals_by_tournament = data.player_goals_by_tournament(player_id)
    goal_minutes = data.player_goal_minutes(player_id)

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            bar_chart(
                goals_by_tournament,
                "tournament_name",
                "goals",
                "Player goals by tournament",
                {"tournament_name": "Tournament", "goals": "Goals"},
            ),
            use_container_width=True,
        )
    with col2:
        st.plotly_chart(
            bar_chart(
                top_scorers,
                "player_name",
                "goals",
                "Top scorers",
                {"player_name": "Player", "goals": "Goals"},
            ),
            use_container_width=True,
        )

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(
            grouped_bar_chart(
                summary.assign(player_name=selected_player_name),
                "player_name",
                ["starts", "substitute_appearances"],
                "Starts versus substitute appearances",
                {"player_name": "Player"},
            ),
            use_container_width=True,
        )
    with col4:
        st.plotly_chart(
            bar_chart(
                goal_minutes,
                "regulation_period",
                "goals",
                "Goals by event period",
                {"regulation_period": "Event period", "goals": "Goals"},
            ),
            use_container_width=True,
        )

    st.subheader("Top scorers table")
    dataframe_with_download(top_scorers, "top scorers", "top_scorers.csv")

    with st.expander("Unsupported metrics"):
        st.write(
            "This page intentionally omits metrics that are not present in the confirmed schema."
        )
