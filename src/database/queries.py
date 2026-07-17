"""Example SQL queries for the FIFA Insight SQLite warehouse."""

TOP_GOAL_SCORERS = """
SELECT
    player_id,
    given_name,
    family_name,
    goals,
    penalty_goals,
    own_goals
FROM players
ORDER BY goals DESC, family_name ASC, given_name ASC
LIMIT 20;
"""

MOST_SUCCESSFUL_COUNTRIES = """
SELECT
    team_id,
    team_name,
    tournaments_played,
    matches_played,
    wins,
    draws,
    losses,
    points,
    best_finish,
    win_percentage
FROM teams
ORDER BY points DESC, wins DESC, goals_for DESC
LIMIT 20;
"""

TOURNAMENT_WINNERS = """
SELECT
    year,
    tournament_name,
    host_country,
    winner,
    runner_up,
    third_place
FROM tournaments
ORDER BY year;
"""

GOALS_BY_DECADE = """
SELECT
    decade,
    SUM(total_match_goals) AS goals
FROM matches
GROUP BY decade
ORDER BY decade;
"""

MOST_YELLOW_CARDS = """
SELECT
    player_id,
    given_name,
    family_name,
    yellow_cards,
    second_yellow_cards,
    red_cards,
    sending_offs
FROM players
ORDER BY yellow_cards DESC, second_yellow_cards DESC, red_cards DESC
LIMIT 20;
"""

AVERAGE_GOALS_PER_WORLD_CUP = """
SELECT
    year,
    tournament_name,
    total_matches,
    total_goals,
    average_goals_per_match
FROM tournament_summary
ORDER BY year;
"""

EXAMPLE_QUERIES = {
    "Top goal scorers": TOP_GOAL_SCORERS,
    "Most successful countries": MOST_SUCCESSFUL_COUNTRIES,
    "Tournament winners": TOURNAMENT_WINNERS,
    "Goals by decade": GOALS_BY_DECADE,
    "Most yellow cards": MOST_YELLOW_CARDS,
    "Average goals per World Cup": AVERAGE_GOALS_PER_WORLD_CUP,
}
