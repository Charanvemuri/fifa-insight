# Database Queries

Example SQL queries for `database/fifa_world_cup.db`.

## Top Goal Scorers

```sql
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
```

## Most Successful Countries

```sql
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
```

## Tournament Winners

```sql
SELECT
    year,
    tournament_name,
    host_country,
    winner,
    runner_up,
    third_place
FROM tournaments
ORDER BY year;
```

## Goals By Decade

```sql
SELECT
    decade,
    SUM(total_match_goals) AS goals
FROM matches
GROUP BY decade
ORDER BY decade;
```

## Most Yellow Cards

```sql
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
```

## Average Goals Per World Cup

```sql
SELECT
    year,
    tournament_name,
    total_matches,
    total_goals,
    average_goals_per_match
FROM tournament_summary
ORDER BY year;
```
