# Schema Overview

Generated date: 2026-07-17

This inspection used the raw CSV files in `data/raw/worldcup-master/data-csv/`. No data was cleaned, renamed, or feature engineered.

## File Summary

| Filename | Rows | Columns | Belongs to | Duplicate rows | Primary key candidates |
| --- | --- | --- | --- | --- | --- |
| award_winners.csv | 200 | 12 | tournaments | 0 | key_id |
| awards.csv | 8 | 5 | tournaments | 0 | key_id; award_id |
| bookings.csv | 3178 | 26 | events | 0 | key_id; booking_id |
| confederations.csv | 6 | 5 | teams | 0 | key_id; confederation_id |
| goals.csv | 3637 | 27 | events | 0 | key_id; goal_id |
| group_standings.csv | 626 | 19 | standings | 0 | key_id |
| groups.csv | 159 | 7 | tournaments | 0 | key_id |
| host_countries.csv | 31 | 7 | teams | 0 | key_id |
| manager_appearances.csv | 2538 | 17 | officials | 0 | key_id |
| manager_appointments.csv | 637 | 10 | officials | 0 | key_id |
| managers.csv | 475 | 7 | officials | 0 | key_id; manager_id |
| matches.csv | 1248 | 37 | matches | 0 | key_id; match_id |
| penalty_kicks.csv | 396 | 19 | events | 0 | key_id; penalty_kick_id |
| player_appearances.csv | 27432 | 21 | players | 0 | key_id |
| players.csv | 10401 | 13 | players | 0 | key_id; player_id |
| qualified_teams.csv | 625 | 8 | teams | 0 | key_id |
| referee_appearances.csv | 1248 | 15 | officials | 0 | key_id |
| referee_appointments.csv | 668 | 10 | officials | 0 | key_id |
| referees.csv | 493 | 10 | officials | 0 | key_id; referee_id |
| squads.csv | 13843 | 12 | players | 0 | key_id |
| stadiums.csv | 240 | 8 | matches | 0 | key_id; stadium_id |
| substitutions.csv | 10222 | 24 | events | 0 | key_id; substitution_id |
| team_appearances.csv | 2496 | 36 | teams | 0 | key_id |
| teams.csv | 88 | 14 | teams | 0 | key_id; team_id |
| tournament_stages.csv | 155 | 16 | tournaments | 0 | key_id |
| tournament_standings.csv | 120 | 7 | standings | 0 | key_id |
| tournaments.csv | 30 | 18 | tournaments | 0 | key_id; tournament_id |

## ER-Style Relationship Diagram

The diagram below shows the main expected analytical relationships. Codebook-confirmed relationships and inferred shared identifier relationships are listed in the next section for validation during ingestion design.

```mermaid
erDiagram
    tournaments ||--o{ matches : "has"
    tournaments ||--o{ qualified_teams : "has"
    tournaments ||--o{ squads : "has"
    tournaments ||--o{ group_standings : "has"
    tournaments ||--o{ tournament_standings : "has"
    teams ||--o{ qualified_teams : "qualifies"
    matches ||--o{ team_appearances : "has"
    matches ||--o{ player_appearances : "has"
    matches ||--o{ goals : "has"
    matches ||--o{ bookings : "has"
    matches ||--o{ substitutions : "has"
    matches ||--o{ penalty_kicks : "has"
    teams ||--o{ team_appearances : "has"
    teams ||--o{ squads : "has"
    teams ||--o{ player_appearances : "has"
    players ||--o{ squads : "appears in"
    players ||--o{ player_appearances : "has"
    players ||--o{ goals : "scores"
    players ||--o{ bookings : "receives"
    players ||--o{ substitutions : "has"
    stadiums ||--o{ matches : "hosts"
    managers ||--o{ manager_appearances : "has"
    referees ||--o{ referee_appearances : "has"
    awards ||--o{ award_winners : "has"
```

## Detected Relationships

| From file | Column | To file | Column | Basis |
| --- | --- | --- | --- | --- |
| award_winners | award_id | awards | award_id | codebook reference |
| award_winners | player_id | players | player_id | codebook reference |
| award_winners | team_id | teams | team_id | codebook reference |
| award_winners | tournament_id | tournaments | tournament_id | codebook reference |
| bookings | match_id | matches | match_id | codebook reference |
| bookings | player_id | players | player_id | codebook reference |
| bookings | team_id | teams | team_id | codebook reference |
| bookings | tournament_id | tournaments | tournament_id | codebook reference |
| goals | match_id | matches | match_id | codebook reference |
| goals | player_id | players | player_id | codebook reference |
| goals | player_team_id | teams | team_id | codebook reference |
| goals | team_id | teams | team_id | codebook reference |
| goals | tournament_id | tournaments | tournament_id | codebook reference |
| group_standings | team_id | teams | team_id | codebook reference |
| group_standings | tournament_id | tournaments | tournament_id | codebook reference |
| groups | tournament_id | tournaments | tournament_id | codebook reference |
| host_countries | team_id | teams | team_id | codebook reference |
| host_countries | tournament_id | tournaments | tournament_id | codebook reference |
| manager_appearances | manager_id | managers | manager_id | codebook reference |
| manager_appearances | match_id | matches | match_id | codebook reference |
| manager_appearances | team_id | teams | team_id | codebook reference |
| manager_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| manager_appointments | manager_id | managers | manager_id | codebook reference |
| manager_appointments | team_id | teams | team_id | codebook reference |
| manager_appointments | tournament_id | tournaments | tournament_id | codebook reference |
| matches | stadium_id | stadiums | stadium_id | codebook reference |
| matches | away_team_id | teams | team_id | codebook reference |
| matches | home_team_id | teams | team_id | codebook reference |
| matches | tournament_id | tournaments | tournament_id | codebook reference |
| penalty_kicks | match_id | matches | match_id | codebook reference |
| penalty_kicks | player_id | players | player_id | codebook reference |
| penalty_kicks | team_id | teams | team_id | codebook reference |
| penalty_kicks | tournament_id | tournaments | tournament_id | codebook reference |
| player_appearances | match_id | matches | match_id | codebook reference |
| player_appearances | player_id | players | player_id | codebook reference |
| player_appearances | team_id | teams | team_id | codebook reference |
| player_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| qualified_teams | team_id | teams | team_id | codebook reference |
| qualified_teams | tournament_id | tournaments | tournament_id | codebook reference |
| referee_appearances | confederation_id | confederations | confederation_id | codebook reference |
| referee_appearances | match_id | matches | match_id | codebook reference |
| referee_appearances | referee_id | referees | referee_id | codebook reference |
| referee_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| referee_appointments | confederation_id | confederations | confederation_id | codebook reference |
| referee_appointments | referee_id | referees | referee_id | codebook reference |
| referee_appointments | tournament_id | tournaments | tournament_id | codebook reference |
| referees | confederation_id | confederations | confederation_id | codebook reference |
| squads | player_id | players | player_id | codebook reference |
| squads | team_id | teams | team_id | codebook reference |
| squads | tournament_id | tournaments | tournament_id | codebook reference |
| substitutions | match_id | matches | match_id | codebook reference |
| substitutions | player_id | players | player_id | codebook reference |
| substitutions | team_id | teams | team_id | codebook reference |
| substitutions | tournament_id | tournaments | tournament_id | codebook reference |
| team_appearances | match_id | matches | match_id | codebook reference |
| team_appearances | stadium_id | stadiums | stadium_id | codebook reference |
| team_appearances | opponent_id | teams | team_id | codebook reference |
| team_appearances | team_id | teams | team_id | codebook reference |
| team_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| teams | confederation_id | confederations | confederation_id | codebook reference |
| tournament_stages | tournament_id | tournaments | tournament_id | codebook reference |
| tournament_standings | team_id | teams | team_id | codebook reference |
| tournament_standings | tournament_id | tournaments | tournament_id | codebook reference |
| tournaments | host_country | teams | team_id | codebook reference |

## award_winners.csv

| Property | Value |
| --- | --- |
| Filename | award_winners.csv |
| Rows | 200 |
| Columns | 12 |
| Belongs to | tournaments |
| Column names | key_id, tournament_id, tournament_name, award_id, award_name, shared, player_id, family_name, given_name, team_id, team_name, team_code |
| Primary key candidates | key_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; award_id -> awards.award_id; player_id -> players.player_id; team_id -> teams.team_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| award_id | object |
| award_name | object |
| shared | int64 |
| player_id | object |
| family_name | object |
| given_name | object |
| team_id | object |
| team_name | object |
| team_code | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| award_id | 0.00% |
| award_name | 0.00% |
| shared | 0.00% |
| player_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | award_winners | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | award_winners | award_id | awards | award_id | codebook reference |
| from this file | award_winners | player_id | players | player_id | codebook reference |
| from this file | award_winners | team_id | teams | team_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "award_id": "A-4",
    "award_name": "Golden Boot",
    "shared": 0,
    "player_id": "P-56486",
    "family_name": "St\u00e1bile",
    "given_name": "Guillermo",
    "team_id": "T-03",
    "team_name": "Argentina",
    "team_code": "ARG"
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "award_id": "A-5",
    "award_name": "Silver Boot",
    "shared": 0,
    "player_id": "P-18628",
    "family_name": "Cea",
    "given_name": "Pedro",
    "team_id": "T-84",
    "team_name": "Uruguay",
    "team_code": "URY"
  }
]
```

## awards.csv

| Property | Value |
| --- | --- |
| Filename | awards.csv |
| Rows | 8 |
| Columns | 5 |
| Belongs to | tournaments |
| Column names | key_id, award_id, award_name, award_description, year_introduced |
| Primary key candidates | key_id; award_id |
| Composite key candidates | none detected |
| Foreign key candidates | none detected |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| award_id | object |
| award_name | object |
| award_description | object |
| year_introduced | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| award_id | 0.00% |
| award_name | 0.00% |
| award_description | 0.00% |
| year_introduced | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| to this file | award_winners | award_id | awards | award_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "award_id": "A-1",
    "award_name": "Golden Ball",
    "award_description": "best player",
    "year_introduced": 1978
  },
  {
    "key_id": 2,
    "award_id": "A-2",
    "award_name": "Silver Ball",
    "award_description": "second best player",
    "year_introduced": 1978
  }
]
```

## bookings.csv

| Property | Value |
| --- | --- |
| Filename | bookings.csv |
| Rows | 3178 |
| Columns | 26 |
| Belongs to | events |
| Column names | key_id, booking_id, tournament_id, tournament_name, match_id, match_name, match_date, stage_name, group_name, team_id, team_name, team_code, home_team, away_team, player_id, family_name, given_name, shirt_number, minute_label, minute_regulation, minute_stoppage, match_period, yellow_card, red_card, second_yellow_card, sending_off |
| Primary key candidates | key_id; booking_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; match_id -> matches.match_id; team_id -> teams.team_id; player_id -> players.player_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| booking_id | object |
| tournament_id | object |
| tournament_name | object |
| match_id | object |
| match_name | object |
| match_date | object |
| stage_name | object |
| group_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| home_team | int64 |
| away_team | int64 |
| player_id | object |
| family_name | object |
| given_name | object |
| shirt_number | int64 |
| minute_label | object |
| minute_regulation | int64 |
| minute_stoppage | int64 |
| match_period | object |
| yellow_card | int64 |
| red_card | int64 |
| second_yellow_card | int64 |
| sending_off | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| booking_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| match_id | 0.00% |
| match_name | 0.00% |
| match_date | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| home_team | 0.00% |
| away_team | 0.00% |
| player_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| shirt_number | 0.00% |
| minute_label | 0.00% |
| minute_regulation | 0.00% |
| minute_stoppage | 0.00% |
| match_period | 0.00% |
| yellow_card | 0.00% |
| red_card | 0.00% |
| second_yellow_card | 0.00% |
| sending_off | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | bookings | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | bookings | match_id | matches | match_id | codebook reference |
| from this file | bookings | team_id | teams | team_id | codebook reference |
| from this file | bookings | player_id | players | player_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "booking_id": "B-0001",
    "tournament_id": "WC-1970",
    "tournament_name": "1970 FIFA Men's World Cup",
    "match_id": "M-1970-01",
    "match_name": "Mexico vs Soviet Union",
    "match_date": "1970-05-31",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-72",
    "team_name": "Soviet Union",
    "team_code": "SUN",
    "home_team": 0,
    "away_team": 1,
    "player_id": "P-33189",
    "family_name": "Asatiani",
    "given_name": "Kakhi",
    "shirt_number": 11,
    "minute_label": "30'",
    "minute_regulation": 30,
    "minute_stoppage": 0,
    "match_period": "first half",
    "yellow_card": 1,
    "red_card": 0,
    "second_yellow_card": 0,
    "sending_off": 0
  },
  {
    "key_id": 2,
    "booking_id": "B-0002",
    "tournament_id": "WC-1970",
    "tournament_name": "1970 FIFA Men's World Cup",
    "match_id": "M-1970-01",
    "match_name": "Mexico vs Soviet Union",
    "match_date": "1970-05-31",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-72",
    "team_name": "Soviet Union",
    "team_code": "SUN",
    "home_team": 0,
    "away_team": 1,
    "player_id": "P-43733",
    "family_name": "Nodia",
    "given_name": "Givi",
    "shirt_number": 19,
    "minute_label": "31'",
    "minute_regulation": 31,
    "minute_stoppage": 0,
    "match_period": "first half",
    "yellow_card": 1,
    "red_card": 0,
    "second_yellow_card": 0,
    "sending_off": 0
  }
]
```

## confederations.csv

| Property | Value |
| --- | --- |
| Filename | confederations.csv |
| Rows | 6 |
| Columns | 5 |
| Belongs to | teams |
| Column names | key_id, confederation_id, confederation_name, confederation_code, confederation_wikipedia_link |
| Primary key candidates | key_id; confederation_id |
| Composite key candidates | none detected |
| Foreign key candidates | none detected |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| confederation_id | object |
| confederation_name | object |
| confederation_code | object |
| confederation_wikipedia_link | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| confederation_id | 0.00% |
| confederation_name | 0.00% |
| confederation_code | 0.00% |
| confederation_wikipedia_link | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| to this file | teams | confederation_id | confederations | confederation_id | codebook reference |
| to this file | referees | confederation_id | confederations | confederation_id | codebook reference |
| to this file | referee_appointments | confederation_id | confederations | confederation_id | codebook reference |
| to this file | referee_appearances | confederation_id | confederations | confederation_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "confederation_id": "CF-1",
    "confederation_name": "Asian Football Confederation",
    "confederation_code": "AFC",
    "confederation_wikipedia_link": "https://en.wikipedia.org/wiki/Asian_Football_Confederation"
  },
  {
    "key_id": 2,
    "confederation_id": "CF-2",
    "confederation_name": "Confederation of African Football",
    "confederation_code": "CAF",
    "confederation_wikipedia_link": "https://en.wikipedia.org/wiki/Confederation_of_African_Football"
  }
]
```

## goals.csv

| Property | Value |
| --- | --- |
| Filename | goals.csv |
| Rows | 3637 |
| Columns | 27 |
| Belongs to | events |
| Column names | key_id, goal_id, tournament_id, tournament_name, match_id, match_name, match_date, stage_name, group_name, team_id, team_name, team_code, home_team, away_team, player_id, family_name, given_name, shirt_number, player_team_id, player_team_name, player_team_code, minute_label, minute_regulation, minute_stoppage, match_period, own_goal, penalty |
| Primary key candidates | key_id; goal_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; match_id -> matches.match_id; team_id -> teams.team_id; player_id -> players.player_id; player_team_id -> teams.team_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| goal_id | object |
| tournament_id | object |
| tournament_name | object |
| match_id | object |
| match_name | object |
| match_date | object |
| stage_name | object |
| group_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| home_team | int64 |
| away_team | int64 |
| player_id | object |
| family_name | object |
| given_name | object |
| shirt_number | int64 |
| player_team_id | object |
| player_team_name | object |
| player_team_code | object |
| minute_label | object |
| minute_regulation | int64 |
| minute_stoppage | int64 |
| match_period | object |
| own_goal | int64 |
| penalty | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| goal_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| match_id | 0.00% |
| match_name | 0.00% |
| match_date | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| home_team | 0.00% |
| away_team | 0.00% |
| player_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| shirt_number | 0.00% |
| player_team_id | 0.00% |
| player_team_name | 0.00% |
| player_team_code | 0.00% |
| minute_label | 0.00% |
| minute_regulation | 0.00% |
| minute_stoppage | 0.00% |
| match_period | 0.00% |
| own_goal | 0.00% |
| penalty | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | goals | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | goals | match_id | matches | match_id | codebook reference |
| from this file | goals | team_id | teams | team_id | codebook reference |
| from this file | goals | player_id | players | player_id | codebook reference |
| from this file | goals | player_team_id | teams | team_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "goal_id": "G-0001",
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-01",
    "match_name": "France vs Mexico",
    "match_date": "1930-07-13",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-30",
    "team_name": "France",
    "team_code": "FRA",
    "home_team": 1,
    "away_team": 0,
    "player_id": "P-05470",
    "family_name": "Laurent",
    "given_name": "Lucien",
    "shirt_number": 0,
    "player_team_id": "T-30",
    "player_team_name": "France",
    "player_team_code": "FRA",
    "minute_label": "19'",
    "minute_regulation": 19,
    "minute_stoppage": 0,
    "match_period": "first half",
    "own_goal": 0,
    "penalty": 0
  },
  {
    "key_id": 2,
    "goal_id": "G-0002",
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-01",
    "match_name": "France vs Mexico",
    "match_date": "1930-07-13",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-30",
    "team_name": "France",
    "team_code": "FRA",
    "home_team": 1,
    "away_team": 0,
    "player_id": "P-99087",
    "family_name": "Langiller",
    "given_name": "Marcel",
    "shirt_number": 0,
    "player_team_id": "T-30",
    "player_team_name": "France",
    "player_team_code": "FRA",
    "minute_label": "40'",
    "minute_regulation": 40,
    "minute_stoppage": 0,
    "match_period": "first half",
    "own_goal": 0,
    "penalty": 0
  }
]
```

## group_standings.csv

| Property | Value |
| --- | --- |
| Filename | group_standings.csv |
| Rows | 626 |
| Columns | 19 |
| Belongs to | standings |
| Column names | key_id, tournament_id, tournament_name, stage_number, stage_name, group_name, position, team_id, team_name, team_code, played, wins, draws, losses, goals_for, goals_against, goal_difference, points, advanced |
| Primary key candidates | key_id |
| Composite key candidates | tournament_id + stage_name + group_name + team_id |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; team_id -> teams.team_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| stage_number | int64 |
| stage_name | object |
| group_name | object |
| position | int64 |
| team_id | object |
| team_name | object |
| team_code | object |
| played | int64 |
| wins | int64 |
| draws | int64 |
| losses | int64 |
| goals_for | int64 |
| goals_against | int64 |
| goal_difference | int64 |
| points | int64 |
| advanced | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| stage_number | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| position | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| played | 0.00% |
| wins | 0.00% |
| draws | 0.00% |
| losses | 0.00% |
| goals_for | 0.00% |
| goals_against | 0.00% |
| goal_difference | 0.00% |
| points | 0.00% |
| advanced | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | group_standings | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | group_standings | team_id | teams | team_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "stage_number": 1,
    "stage_name": "group stage",
    "group_name": "Group 1",
    "position": 1,
    "team_id": "T-03",
    "team_name": "Argentina",
    "team_code": "ARG",
    "played": 3,
    "wins": 3,
    "draws": 0,
    "losses": 0,
    "goals_for": 10,
    "goals_against": 4,
    "goal_difference": 6,
    "points": 6,
    "advanced": 1
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "stage_number": 1,
    "stage_name": "group stage",
    "group_name": "Group 1",
    "position": 2,
    "team_id": "T-13",
    "team_name": "Chile",
    "team_code": "CHL",
    "played": 3,
    "wins": 2,
    "draws": 0,
    "losses": 1,
    "goals_for": 5,
    "goals_against": 3,
    "goal_difference": 2,
    "points": 4,
    "advanced": 0
  }
]
```

## groups.csv

| Property | Value |
| --- | --- |
| Filename | groups.csv |
| Rows | 159 |
| Columns | 7 |
| Belongs to | tournaments |
| Column names | key_id, tournament_id, tournament_name, stage_number, stage_name, group_name, count_teams |
| Primary key candidates | key_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| stage_number | int64 |
| stage_name | object |
| group_name | object |
| count_teams | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| stage_number | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| count_teams | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | groups | tournament_id | tournaments | tournament_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "stage_number": 1,
    "stage_name": "group stage",
    "group_name": "Group 1",
    "count_teams": 4
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "stage_number": 1,
    "stage_name": "group stage",
    "group_name": "Group 2",
    "count_teams": 3
  }
]
```

## host_countries.csv

| Property | Value |
| --- | --- |
| Filename | host_countries.csv |
| Rows | 31 |
| Columns | 7 |
| Belongs to | teams |
| Column names | key_id, tournament_id, tournament_name, team_id, team_name, team_code, performance |
| Primary key candidates | key_id |
| Composite key candidates | tournament_id + team_id |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; team_id -> teams.team_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| performance | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| performance | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | host_countries | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | host_countries | team_id | teams | team_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "team_id": "T-84",
    "team_name": "Uruguay",
    "team_code": "URY",
    "performance": "champions"
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1934",
    "tournament_name": "1934 FIFA Men's World Cup",
    "team_id": "T-41",
    "team_name": "Italy",
    "team_code": "ITA",
    "performance": "champions"
  }
]
```

## manager_appearances.csv

| Property | Value |
| --- | --- |
| Filename | manager_appearances.csv |
| Rows | 2538 |
| Columns | 17 |
| Belongs to | officials |
| Column names | key_id, tournament_id, tournament_name, match_id, match_name, match_date, stage_name, group_name, team_id, team_name, team_code, home_team, away_team, manager_id, family_name, given_name, country_name |
| Primary key candidates | key_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; match_id -> matches.match_id; team_id -> teams.team_id; manager_id -> managers.manager_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| match_id | object |
| match_name | object |
| match_date | object |
| stage_name | object |
| group_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| home_team | int64 |
| away_team | int64 |
| manager_id | object |
| family_name | object |
| given_name | object |
| country_name | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| match_id | 0.00% |
| match_name | 0.00% |
| match_date | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| home_team | 0.00% |
| away_team | 0.00% |
| manager_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| country_name | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | manager_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | manager_appearances | match_id | matches | match_id | codebook reference |
| from this file | manager_appearances | team_id | teams | team_id | codebook reference |
| from this file | manager_appearances | manager_id | managers | manager_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-01",
    "match_name": "France vs Mexico",
    "match_date": "1930-07-13",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-30",
    "team_name": "France",
    "team_code": "FRA",
    "home_team": 1,
    "away_team": 0,
    "manager_id": "M-075",
    "family_name": "Caudron",
    "given_name": "Raoul",
    "country_name": "France"
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-01",
    "match_name": "France vs Mexico",
    "match_date": "1930-07-13",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-46",
    "team_name": "Mexico",
    "team_code": "MEX",
    "home_team": 0,
    "away_team": 1,
    "manager_id": "M-235",
    "family_name": "Luque de Serrallonga",
    "given_name": "Juan",
    "country_name": "Mexico"
  }
]
```

## manager_appointments.csv

| Property | Value |
| --- | --- |
| Filename | manager_appointments.csv |
| Rows | 637 |
| Columns | 10 |
| Belongs to | officials |
| Column names | key_id, tournament_id, tournament_name, team_id, team_name, team_code, manager_id, family_name, given_name, country_name |
| Primary key candidates | key_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; team_id -> teams.team_id; manager_id -> managers.manager_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| manager_id | object |
| family_name | object |
| given_name | object |
| country_name | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| manager_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| country_name | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | manager_appointments | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | manager_appointments | team_id | teams | team_id | codebook reference |
| from this file | manager_appointments | manager_id | managers | manager_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "team_id": "T-56",
    "team_name": "Peru",
    "team_code": "PER",
    "manager_id": "M-061",
    "family_name": "Bru",
    "given_name": "Francisco",
    "country_name": "Spain"
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "team_id": "T-30",
    "team_name": "France",
    "team_code": "FRA",
    "manager_id": "M-075",
    "family_name": "Caudron",
    "given_name": "Raoul",
    "country_name": "France"
  }
]
```

## managers.csv

| Property | Value |
| --- | --- |
| Filename | managers.csv |
| Rows | 475 |
| Columns | 7 |
| Belongs to | officials |
| Column names | key_id, manager_id, family_name, given_name, female, country_name, manager_wikipedia_link |
| Primary key candidates | key_id; manager_id |
| Composite key candidates | none detected |
| Foreign key candidates | none detected |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| manager_id | object |
| family_name | object |
| given_name | object |
| female | int64 |
| country_name | object |
| manager_wikipedia_link | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| manager_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| female | 0.00% |
| country_name | 0.00% |
| manager_wikipedia_link | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| to this file | manager_appointments | manager_id | managers | manager_id | codebook reference |
| to this file | manager_appearances | manager_id | managers | manager_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "manager_id": "M-001",
    "family_name": "Acosta",
    "given_name": "Nelson",
    "female": 0,
    "country_name": "Uruguay",
    "manager_wikipedia_link": "https://en.wikipedia.org/wiki/Nelson_Acosta"
  },
  {
    "key_id": 2,
    "manager_id": "M-002",
    "family_name": "Addo",
    "given_name": "Otto",
    "female": 0,
    "country_name": "Ghana",
    "manager_wikipedia_link": "https://en.wikipedia.org/wiki/Otto_Addo"
  }
]
```

## matches.csv

| Property | Value |
| --- | --- |
| Filename | matches.csv |
| Rows | 1248 |
| Columns | 37 |
| Belongs to | matches |
| Column names | key_id, tournament_id, tournament_name, match_id, match_name, stage_name, group_name, group_stage, knockout_stage, replayed, replay, match_date, match_time, stadium_id, stadium_name, city_name, country_name, home_team_id, home_team_name, home_team_code, away_team_id, away_team_name, away_team_code, score, home_team_score, away_team_score, home_team_score_margin, away_team_score_margin, extra_time, penalty_shootout, score_penalties, home_team_score_penalties, away_team_score_penalties, result, home_team_win, away_team_win, draw |
| Primary key candidates | key_id; match_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; stadium_id -> stadiums.stadium_id; home_team_id -> teams.team_id; away_team_id -> teams.team_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| match_id | object |
| match_name | object |
| stage_name | object |
| group_name | object |
| group_stage | int64 |
| knockout_stage | int64 |
| replayed | int64 |
| replay | int64 |
| match_date | object |
| match_time | object |
| stadium_id | object |
| stadium_name | object |
| city_name | object |
| country_name | object |
| home_team_id | object |
| home_team_name | object |
| home_team_code | object |
| away_team_id | object |
| away_team_name | object |
| away_team_code | object |
| score | object |
| home_team_score | int64 |
| away_team_score | int64 |
| home_team_score_margin | int64 |
| away_team_score_margin | int64 |
| extra_time | int64 |
| penalty_shootout | int64 |
| score_penalties | object |
| home_team_score_penalties | int64 |
| away_team_score_penalties | int64 |
| result | object |
| home_team_win | int64 |
| away_team_win | int64 |
| draw | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| match_id | 0.00% |
| match_name | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| group_stage | 0.00% |
| knockout_stage | 0.00% |
| replayed | 0.00% |
| replay | 0.00% |
| match_date | 0.00% |
| match_time | 0.00% |
| stadium_id | 0.00% |
| stadium_name | 0.00% |
| city_name | 0.00% |
| country_name | 0.00% |
| home_team_id | 0.00% |
| home_team_name | 0.00% |
| home_team_code | 0.00% |
| away_team_id | 0.00% |
| away_team_name | 0.00% |
| away_team_code | 0.00% |
| score | 0.00% |
| home_team_score | 0.00% |
| away_team_score | 0.00% |
| home_team_score_margin | 0.00% |
| away_team_score_margin | 0.00% |
| extra_time | 0.00% |
| penalty_shootout | 0.00% |
| score_penalties | 0.00% |
| home_team_score_penalties | 0.00% |
| away_team_score_penalties | 0.00% |
| result | 0.00% |
| home_team_win | 0.00% |
| away_team_win | 0.00% |
| draw | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | matches | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | matches | stadium_id | stadiums | stadium_id | codebook reference |
| from this file | matches | home_team_id | teams | team_id | codebook reference |
| from this file | matches | away_team_id | teams | team_id | codebook reference |
| to this file | team_appearances | match_id | matches | match_id | codebook reference |
| to this file | player_appearances | match_id | matches | match_id | codebook reference |
| to this file | manager_appearances | match_id | matches | match_id | codebook reference |
| to this file | referee_appearances | match_id | matches | match_id | codebook reference |
| to this file | goals | match_id | matches | match_id | codebook reference |
| to this file | penalty_kicks | match_id | matches | match_id | codebook reference |
| to this file | bookings | match_id | matches | match_id | codebook reference |
| to this file | substitutions | match_id | matches | match_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-01",
    "match_name": "France vs Mexico",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "group_stage": 1,
    "knockout_stage": 0,
    "replayed": 0,
    "replay": 0,
    "match_date": "1930-07-13",
    "match_time": "15:00",
    "stadium_id": "S-240",
    "stadium_name": "Estadio Pocitos",
    "city_name": "Montevideo",
    "country_name": "Uruguay",
    "home_team_id": "T-30",
    "home_team_name": "France",
    "home_team_code": "FRA",
    "away_team_id": "T-46",
    "away_team_name": "Mexico",
    "away_team_code": "MEX",
    "score": "4\u20131",
    "home_team_score": 4,
    "away_team_score": 1,
    "home_team_score_margin": 3,
    "away_team_score_margin": -3,
    "extra_time": 0,
    "penalty_shootout": 0,
    "score_penalties": "0-0",
    "home_team_score_penalties": 0,
    "away_team_score_penalties": 0,
    "result": "home team win",
    "home_team_win": 1,
    "away_team_win": 0,
    "draw": 0
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-02",
    "match_name": "United States vs Belgium",
    "stage_name": "group stage",
    "group_name": "Group 4",
    "group_stage": 1,
    "knockout_stage": 0,
    "replayed": 0,
    "replay": 0,
    "match_date": "1930-07-13",
    "match_time": "15:00",
    "stadium_id": "S-239",
    "stadium_name": "Estadio Gran Parque Central",
    "city_name": "Montevideo",
    "country_name": "Uruguay",
    "home_team_id": "T-83",
    "home_team_name": "United States",
    "home_team_code": "USA",
    "away_team_id": "T-06",
    "away_team_name": "Belgium",
    "away_team_code": "BEL",
    "score": "3\u20130",
    "home_team_score": 3,
    "away_team_score": 0,
    "home_team_score_margin": 3,
    "away_team_score_margin": -3,
    "extra_time": 0,
    "penalty_shootout": 0,
    "score_penalties": "0-0",
    "home_team_score_penalties": 0,
    "away_team_score_penalties": 0,
    "result": "home team win",
    "home_team_win": 1,
    "away_team_win": 0,
    "draw": 0
  }
]
```

## penalty_kicks.csv

| Property | Value |
| --- | --- |
| Filename | penalty_kicks.csv |
| Rows | 396 |
| Columns | 19 |
| Belongs to | events |
| Column names | key_id, penalty_kick_id, tournament_id, tournament_name, match_id, match_name, match_date, stage_name, group_name, team_id, team_name, team_code, home_team, away_team, player_id, family_name, given_name, shirt_number, converted |
| Primary key candidates | key_id; penalty_kick_id |
| Composite key candidates | tournament_id + match_id + player_id; match_id + team_id + player_id |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; match_id -> matches.match_id; team_id -> teams.team_id; player_id -> players.player_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| penalty_kick_id | object |
| tournament_id | object |
| tournament_name | object |
| match_id | object |
| match_name | object |
| match_date | object |
| stage_name | object |
| group_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| home_team | int64 |
| away_team | int64 |
| player_id | object |
| family_name | object |
| given_name | object |
| shirt_number | int64 |
| converted | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| penalty_kick_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| match_id | 0.00% |
| match_name | 0.00% |
| match_date | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| home_team | 0.00% |
| away_team | 0.00% |
| player_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| shirt_number | 0.00% |
| converted | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | penalty_kicks | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | penalty_kicks | match_id | matches | match_id | codebook reference |
| from this file | penalty_kicks | team_id | teams | team_id | codebook reference |
| from this file | penalty_kicks | player_id | players | player_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "penalty_kick_id": "PK-001",
    "tournament_id": "WC-1982",
    "tournament_name": "1982 FIFA Men's World Cup",
    "match_id": "M-1982-50",
    "match_name": "West Germany vs France",
    "match_date": "1982-07-08",
    "stage_name": "semi-finals",
    "group_name": "not applicable",
    "team_id": "T-86",
    "team_name": "West Germany",
    "team_code": "DEU",
    "home_team": 1,
    "away_team": 0,
    "player_id": "P-68969",
    "family_name": "Kaltz",
    "given_name": "Manfred",
    "shirt_number": 20,
    "converted": 1
  },
  {
    "key_id": 2,
    "penalty_kick_id": "PK-002",
    "tournament_id": "WC-1982",
    "tournament_name": "1982 FIFA Men's World Cup",
    "match_id": "M-1982-50",
    "match_name": "West Germany vs France",
    "match_date": "1982-07-08",
    "stage_name": "semi-finals",
    "group_name": "not applicable",
    "team_id": "T-86",
    "team_name": "West Germany",
    "team_code": "DEU",
    "home_team": 1,
    "away_team": 0,
    "player_id": "P-48686",
    "family_name": "Breitner",
    "given_name": "Paul",
    "shirt_number": 3,
    "converted": 1
  }
]
```

## player_appearances.csv

| Property | Value |
| --- | --- |
| Filename | player_appearances.csv |
| Rows | 27432 |
| Columns | 21 |
| Belongs to | players |
| Column names | key_id, tournament_id, tournament_name, match_id, match_name, match_date, stage_name, group_name, team_id, team_name, team_code, home_team, away_team, player_id, family_name, given_name, shirt_number, position_name, position_code, starter, substitute |
| Primary key candidates | key_id |
| Composite key candidates | tournament_id + match_id + player_id; match_id + team_id + player_id |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; match_id -> matches.match_id; team_id -> teams.team_id; player_id -> players.player_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| match_id | object |
| match_name | object |
| match_date | object |
| stage_name | object |
| group_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| home_team | int64 |
| away_team | int64 |
| player_id | object |
| family_name | object |
| given_name | object |
| shirt_number | int64 |
| position_name | object |
| position_code | object |
| starter | int64 |
| substitute | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| match_id | 0.00% |
| match_name | 0.00% |
| match_date | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| home_team | 0.00% |
| away_team | 0.00% |
| player_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| shirt_number | 0.00% |
| position_name | 0.00% |
| position_code | 0.00% |
| starter | 0.00% |
| substitute | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | player_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | player_appearances | match_id | matches | match_id | codebook reference |
| from this file | player_appearances | team_id | teams | team_id | codebook reference |
| from this file | player_appearances | player_id | players | player_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1970",
    "tournament_name": "1970 FIFA Men's World Cup",
    "match_id": "M-1970-01",
    "match_name": "Mexico vs Soviet Union",
    "match_date": "1970-05-31",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-46",
    "team_name": "Mexico",
    "team_code": "MEX",
    "home_team": 1,
    "away_team": 0,
    "player_id": "P-66980",
    "family_name": "Calder\u00f3n",
    "given_name": "Ignacio",
    "shirt_number": 1,
    "position_name": "goal keeper",
    "position_code": "GK",
    "starter": 1,
    "substitute": 0
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1970",
    "tournament_name": "1970 FIFA Men's World Cup",
    "match_id": "M-1970-01",
    "match_name": "Mexico vs Soviet Union",
    "match_date": "1970-05-31",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-46",
    "team_name": "Mexico",
    "team_code": "MEX",
    "home_team": 1,
    "away_team": 0,
    "player_id": "P-64553",
    "family_name": "Pe\u00f1a",
    "given_name": "Gustavo",
    "shirt_number": 3,
    "position_name": "defender",
    "position_code": "DF",
    "starter": 1,
    "substitute": 0
  }
]
```

## players.csv

| Property | Value |
| --- | --- |
| Filename | players.csv |
| Rows | 10401 |
| Columns | 13 |
| Belongs to | players |
| Column names | key_id, player_id, family_name, given_name, birth_date, female, goal_keeper, defender, midfielder, forward, count_tournaments, list_tournaments, player_wikipedia_link |
| Primary key candidates | key_id; player_id |
| Composite key candidates | none detected |
| Foreign key candidates | none detected |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| player_id | object |
| family_name | object |
| given_name | object |
| birth_date | object |
| female | int64 |
| goal_keeper | int64 |
| defender | int64 |
| midfielder | int64 |
| forward | int64 |
| count_tournaments | int64 |
| list_tournaments | object |
| player_wikipedia_link | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| player_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| birth_date | 0.01% |
| female | 0.00% |
| goal_keeper | 0.00% |
| defender | 0.00% |
| midfielder | 0.00% |
| forward | 0.00% |
| count_tournaments | 0.00% |
| list_tournaments | 0.00% |
| player_wikipedia_link | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| to this file | squads | player_id | players | player_id | codebook reference |
| to this file | player_appearances | player_id | players | player_id | codebook reference |
| to this file | goals | player_id | players | player_id | codebook reference |
| to this file | penalty_kicks | player_id | players | player_id | codebook reference |
| to this file | bookings | player_id | players | player_id | codebook reference |
| to this file | substitutions | player_id | players | player_id | codebook reference |
| to this file | award_winners | player_id | players | player_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "player_id": "P-35894",
    "family_name": "A'Court",
    "given_name": "Alan",
    "birth_date": "1934-09-30",
    "female": 0,
    "goal_keeper": 0,
    "defender": 0,
    "midfielder": 0,
    "forward": 1,
    "count_tournaments": 1,
    "list_tournaments": "1958",
    "player_wikipedia_link": "https://en.wikipedia.org/wiki/Alan_A%27Court"
  },
  {
    "key_id": 2,
    "player_id": "P-29915",
    "family_name": "Aar\u00f8nes",
    "given_name": "Ann Kristin",
    "birth_date": "1973-01-19",
    "female": 1,
    "goal_keeper": 0,
    "defender": 0,
    "midfielder": 1,
    "forward": 1,
    "count_tournaments": 2,
    "list_tournaments": "1995, 1999",
    "player_wikipedia_link": "https://en.wikipedia.org/wiki/Ann_Kristin_Aar%C3%B8nes"
  }
]
```

## qualified_teams.csv

| Property | Value |
| --- | --- |
| Filename | qualified_teams.csv |
| Rows | 625 |
| Columns | 8 |
| Belongs to | teams |
| Column names | key_id, tournament_id, tournament_name, team_id, team_name, team_code, count_matches, performance |
| Primary key candidates | key_id |
| Composite key candidates | tournament_id + team_id |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; team_id -> teams.team_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| count_matches | int64 |
| performance | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| count_matches | 0.00% |
| performance | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | qualified_teams | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | qualified_teams | team_id | teams | team_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "team_id": "T-03",
    "team_name": "Argentina",
    "team_code": "ARG",
    "count_matches": 5,
    "performance": "final"
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "team_id": "T-06",
    "team_name": "Belgium",
    "team_code": "BEL",
    "count_matches": 2,
    "performance": "group stage"
  }
]
```

## referee_appearances.csv

| Property | Value |
| --- | --- |
| Filename | referee_appearances.csv |
| Rows | 1248 |
| Columns | 15 |
| Belongs to | officials |
| Column names | key_id, tournament_id, tournament_name, match_id, match_name, match_date, stage_name, group_name, referee_id, family_name, given_name, country_name, confederation_id, confederation_name, confederation_code |
| Primary key candidates | key_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; match_id -> matches.match_id; referee_id -> referees.referee_id; confederation_id -> confederations.confederation_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| match_id | object |
| match_name | object |
| match_date | object |
| stage_name | object |
| group_name | object |
| referee_id | object |
| family_name | object |
| given_name | object |
| country_name | object |
| confederation_id | object |
| confederation_name | object |
| confederation_code | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| match_id | 0.00% |
| match_name | 0.00% |
| match_date | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| referee_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| country_name | 0.00% |
| confederation_id | 0.00% |
| confederation_name | 0.00% |
| confederation_code | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | referee_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | referee_appearances | match_id | matches | match_id | codebook reference |
| from this file | referee_appearances | referee_id | referees | referee_id | codebook reference |
| from this file | referee_appearances | confederation_id | confederations | confederation_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-01",
    "match_name": "France vs Mexico",
    "match_date": "1930-07-13",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "referee_id": "R-251",
    "family_name": "Lombardi",
    "given_name": "Domingo",
    "country_name": "Uruguay",
    "confederation_id": "CF-4",
    "confederation_name": "South American Football Confederation",
    "confederation_code": "CONMEBOL"
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-02",
    "match_name": "United States vs Belgium",
    "match_date": "1930-07-13",
    "stage_name": "group stage",
    "group_name": "Group 4",
    "referee_id": "R-260",
    "family_name": "Mac\u00edas",
    "given_name": "Jos\u00e9",
    "country_name": "Argentina",
    "confederation_id": "CF-4",
    "confederation_name": "South American Football Confederation",
    "confederation_code": "CONMEBOL"
  }
]
```

## referee_appointments.csv

| Property | Value |
| --- | --- |
| Filename | referee_appointments.csv |
| Rows | 668 |
| Columns | 10 |
| Belongs to | officials |
| Column names | key_id, tournament_id, tournament_name, referee_id, family_name, given_name, country_name, confederation_id, confederation_name, confederation_code |
| Primary key candidates | key_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; referee_id -> referees.referee_id; confederation_id -> confederations.confederation_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| referee_id | object |
| family_name | object |
| given_name | object |
| country_name | object |
| confederation_id | object |
| confederation_name | object |
| confederation_code | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| referee_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| country_name | 0.00% |
| confederation_id | 0.00% |
| confederation_name | 0.00% |
| confederation_code | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | referee_appointments | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | referee_appointments | referee_id | referees | referee_id | codebook reference |
| from this file | referee_appointments | confederation_id | confederations | confederation_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "referee_id": "R-039",
    "family_name": "Balvay",
    "given_name": "Thomas",
    "country_name": "France",
    "confederation_id": "CF-6",
    "confederation_name": "Union of European Football Associations",
    "confederation_code": "UEFA"
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "referee_id": "R-091",
    "family_name": "Christophe",
    "given_name": "Henri",
    "country_name": "Belgium",
    "confederation_id": "CF-6",
    "confederation_name": "Union of European Football Associations",
    "confederation_code": "UEFA"
  }
]
```

## referees.csv

| Property | Value |
| --- | --- |
| Filename | referees.csv |
| Rows | 493 |
| Columns | 10 |
| Belongs to | officials |
| Column names | key_id, referee_id, family_name, given_name, female, country_name, confederation_id, confederation_name, confederation_code, referee_wikipedia_link |
| Primary key candidates | key_id; referee_id |
| Composite key candidates | none detected |
| Foreign key candidates | confederation_id -> confederations.confederation_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| referee_id | object |
| family_name | object |
| given_name | object |
| female | int64 |
| country_name | object |
| confederation_id | object |
| confederation_name | object |
| confederation_code | object |
| referee_wikipedia_link | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| referee_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| female | 0.00% |
| country_name | 0.00% |
| confederation_id | 0.00% |
| confederation_name | 0.00% |
| confederation_code | 0.00% |
| referee_wikipedia_link | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | referees | confederation_id | confederations | confederation_id | codebook reference |
| to this file | referee_appointments | referee_id | referees | referee_id | codebook reference |
| to this file | referee_appearances | referee_id | referees | referee_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "referee_id": "R-001",
    "family_name": "Abdel-Fatah",
    "given_name": "Essam",
    "female": 0,
    "country_name": "Egypt",
    "confederation_id": "CF-2",
    "confederation_name": "Confederation of African Football",
    "confederation_code": "CAF",
    "referee_wikipedia_link": "https://en.wikipedia.org/wiki/Essam_Abd_El_Fatah"
  },
  {
    "key_id": 2,
    "referee_id": "R-002",
    "family_name": "Abidoye",
    "given_name": "Bola Elizabeth",
    "female": 1,
    "country_name": "Nigeria",
    "confederation_id": "CF-2",
    "confederation_name": "Confederation of African Football",
    "confederation_code": "CAF",
    "referee_wikipedia_link": "not available"
  }
]
```

## squads.csv

| Property | Value |
| --- | --- |
| Filename | squads.csv |
| Rows | 13843 |
| Columns | 12 |
| Belongs to | players |
| Column names | key_id, tournament_id, tournament_name, team_id, team_name, team_code, player_id, family_name, given_name, shirt_number, position_name, position_code |
| Primary key candidates | key_id |
| Composite key candidates | tournament_id + team_id + player_id |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; team_id -> teams.team_id; player_id -> players.player_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| player_id | object |
| family_name | object |
| given_name | object |
| shirt_number | int64 |
| position_name | object |
| position_code | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| player_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| shirt_number | 0.00% |
| position_name | 0.00% |
| position_code | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | squads | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | squads | team_id | teams | team_id | codebook reference |
| from this file | squads | player_id | players | player_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "team_id": "T-03",
    "team_name": "Argentina",
    "team_code": "ARG",
    "player_id": "P-69244",
    "family_name": "Bossio",
    "given_name": "\u00c1ngel",
    "shirt_number": 0,
    "position_name": "goal keeper",
    "position_code": "GK"
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "team_id": "T-03",
    "team_name": "Argentina",
    "team_code": "ARG",
    "player_id": "P-23160",
    "family_name": "Botasso",
    "given_name": "Juan",
    "shirt_number": 0,
    "position_name": "goal keeper",
    "position_code": "GK"
  }
]
```

## stadiums.csv

| Property | Value |
| --- | --- |
| Filename | stadiums.csv |
| Rows | 240 |
| Columns | 8 |
| Belongs to | matches |
| Column names | key_id, stadium_id, stadium_name, city_name, country_name, stadium_capacity, stadium_wikipedia_link, city_wikipedia_link |
| Primary key candidates | key_id; stadium_id |
| Composite key candidates | none detected |
| Foreign key candidates | none detected |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| stadium_id | object |
| stadium_name | object |
| city_name | object |
| country_name | object |
| stadium_capacity | int64 |
| stadium_wikipedia_link | object |
| city_wikipedia_link | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| stadium_id | 0.00% |
| stadium_name | 0.00% |
| city_name | 0.00% |
| country_name | 0.00% |
| stadium_capacity | 0.00% |
| stadium_wikipedia_link | 0.00% |
| city_wikipedia_link | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| to this file | matches | stadium_id | stadiums | stadium_id | codebook reference |
| to this file | team_appearances | stadium_id | stadiums | stadium_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "stadium_id": "S-001",
    "stadium_name": "Estadio Jos\u00e9 Amalfitani",
    "city_name": "Buenos Aires",
    "country_name": "Argentina",
    "stadium_capacity": 49000,
    "stadium_wikipedia_link": "https://en.wikipedia.org/wiki/Jos\u00e9_Amalfitani_Stadium",
    "city_wikipedia_link": "https://en.wikipedia.org/wiki/Buenos_Aires"
  },
  {
    "key_id": 2,
    "stadium_id": "S-002",
    "stadium_name": "Estadio Monumental",
    "city_name": "Buenos Aires",
    "country_name": "Argentina",
    "stadium_capacity": 75000,
    "stadium_wikipedia_link": "https://en.wikipedia.org/wiki/Estadio_Monumental_Antonio_Vespucio_Liberti",
    "city_wikipedia_link": "https://en.wikipedia.org/wiki/Buenos_Aires"
  }
]
```

## substitutions.csv

| Property | Value |
| --- | --- |
| Filename | substitutions.csv |
| Rows | 10222 |
| Columns | 24 |
| Belongs to | events |
| Column names | key_id, substitution_id, tournament_id, tournament_name, match_id, match_name, match_date, stage_name, group_name, team_id, team_name, team_code, home_team, away_team, player_id, family_name, given_name, shirt_number, minute_label, minute_regulation, minute_stoppage, match_period, going_off, coming_on |
| Primary key candidates | key_id; substitution_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; match_id -> matches.match_id; team_id -> teams.team_id; player_id -> players.player_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| substitution_id | object |
| tournament_id | object |
| tournament_name | object |
| match_id | object |
| match_name | object |
| match_date | object |
| stage_name | object |
| group_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| home_team | int64 |
| away_team | int64 |
| player_id | object |
| family_name | object |
| given_name | object |
| shirt_number | int64 |
| minute_label | object |
| minute_regulation | int64 |
| minute_stoppage | int64 |
| match_period | object |
| going_off | int64 |
| coming_on | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| substitution_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| match_id | 0.00% |
| match_name | 0.00% |
| match_date | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| home_team | 0.00% |
| away_team | 0.00% |
| player_id | 0.00% |
| family_name | 0.00% |
| given_name | 0.00% |
| shirt_number | 0.00% |
| minute_label | 0.00% |
| minute_regulation | 0.00% |
| minute_stoppage | 0.00% |
| match_period | 0.00% |
| going_off | 0.00% |
| coming_on | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | substitutions | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | substitutions | match_id | matches | match_id | codebook reference |
| from this file | substitutions | team_id | teams | team_id | codebook reference |
| from this file | substitutions | player_id | players | player_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "substitution_id": "S-0001",
    "tournament_id": "WC-1970",
    "tournament_name": "1970 FIFA Men's World Cup",
    "match_id": "M-1970-01",
    "match_name": "Mexico vs Soviet Union",
    "match_date": "1970-05-31",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-72",
    "team_name": "Soviet Union",
    "team_code": "SUN",
    "home_team": 0,
    "away_team": 1,
    "player_id": "P-60181",
    "family_name": "Serebryanikov",
    "given_name": "Viktor",
    "shirt_number": 15,
    "minute_label": "46'",
    "minute_regulation": 46,
    "minute_stoppage": 0,
    "match_period": "second half",
    "going_off": 1,
    "coming_on": 0
  },
  {
    "key_id": 2,
    "substitution_id": "S-0002",
    "tournament_id": "WC-1970",
    "tournament_name": "1970 FIFA Men's World Cup",
    "match_id": "M-1970-01",
    "match_name": "Mexico vs Soviet Union",
    "match_date": "1970-05-31",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "team_id": "T-72",
    "team_name": "Soviet Union",
    "team_code": "SUN",
    "home_team": 0,
    "away_team": 1,
    "player_id": "P-59828",
    "family_name": "Puzach",
    "given_name": "Anatoliy",
    "shirt_number": 20,
    "minute_label": "46'",
    "minute_regulation": 46,
    "minute_stoppage": 0,
    "match_period": "second half",
    "going_off": 0,
    "coming_on": 1
  }
]
```

## team_appearances.csv

| Property | Value |
| --- | --- |
| Filename | team_appearances.csv |
| Rows | 2496 |
| Columns | 36 |
| Belongs to | teams |
| Column names | key_id, tournament_id, tournament_name, match_id, match_name, stage_name, group_name, group_stage, knockout_stage, replayed, replay, match_date, match_time, stadium_id, stadium_name, city_name, country_name, team_id, team_name, team_code, opponent_id, opponent_name, opponent_code, home_team, away_team, goals_for, goals_against, goal_differential, extra_time, penalty_shootout, penalties_for, penalties_against, result, win, lose, draw |
| Primary key candidates | key_id |
| Composite key candidates | tournament_id + match_id + team_id |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; match_id -> matches.match_id; stadium_id -> stadiums.stadium_id; team_id -> teams.team_id; opponent_id -> teams.team_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| match_id | object |
| match_name | object |
| stage_name | object |
| group_name | object |
| group_stage | int64 |
| knockout_stage | int64 |
| replayed | int64 |
| replay | int64 |
| match_date | object |
| match_time | object |
| stadium_id | object |
| stadium_name | object |
| city_name | object |
| country_name | object |
| team_id | object |
| team_name | object |
| team_code | object |
| opponent_id | object |
| opponent_name | object |
| opponent_code | object |
| home_team | int64 |
| away_team | int64 |
| goals_for | int64 |
| goals_against | int64 |
| goal_differential | int64 |
| extra_time | int64 |
| penalty_shootout | int64 |
| penalties_for | int64 |
| penalties_against | int64 |
| result | object |
| win | int64 |
| lose | int64 |
| draw | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| match_id | 0.00% |
| match_name | 0.00% |
| stage_name | 0.00% |
| group_name | 0.00% |
| group_stage | 0.00% |
| knockout_stage | 0.00% |
| replayed | 0.00% |
| replay | 0.00% |
| match_date | 0.00% |
| match_time | 0.00% |
| stadium_id | 0.00% |
| stadium_name | 0.00% |
| city_name | 0.00% |
| country_name | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| opponent_id | 0.00% |
| opponent_name | 0.00% |
| opponent_code | 0.00% |
| home_team | 0.00% |
| away_team | 0.00% |
| goals_for | 0.00% |
| goals_against | 0.00% |
| goal_differential | 0.00% |
| extra_time | 0.00% |
| penalty_shootout | 0.00% |
| penalties_for | 0.00% |
| penalties_against | 0.00% |
| result | 0.00% |
| win | 0.00% |
| lose | 0.00% |
| draw | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | team_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | team_appearances | match_id | matches | match_id | codebook reference |
| from this file | team_appearances | stadium_id | stadiums | stadium_id | codebook reference |
| from this file | team_appearances | team_id | teams | team_id | codebook reference |
| from this file | team_appearances | opponent_id | teams | team_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-01",
    "match_name": "France vs Mexico",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "group_stage": 1,
    "knockout_stage": 0,
    "replayed": 0,
    "replay": 0,
    "match_date": "1930-07-13",
    "match_time": "15:00",
    "stadium_id": "S-240",
    "stadium_name": "Estadio Pocitos",
    "city_name": "Montevideo",
    "country_name": "Uruguay",
    "team_id": "T-30",
    "team_name": "France",
    "team_code": "FRA",
    "opponent_id": "T-46",
    "opponent_name": "Mexico",
    "opponent_code": "MEX",
    "home_team": 1,
    "away_team": 0,
    "goals_for": 4,
    "goals_against": 1,
    "goal_differential": 3,
    "extra_time": 0,
    "penalty_shootout": 0,
    "penalties_for": 0,
    "penalties_against": 0,
    "result": "win",
    "win": 1,
    "lose": 0,
    "draw": 0
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "match_id": "M-1930-01",
    "match_name": "France vs Mexico",
    "stage_name": "group stage",
    "group_name": "Group 1",
    "group_stage": 1,
    "knockout_stage": 0,
    "replayed": 0,
    "replay": 0,
    "match_date": "1930-07-13",
    "match_time": "15:00",
    "stadium_id": "S-240",
    "stadium_name": "Estadio Pocitos",
    "city_name": "Montevideo",
    "country_name": "Uruguay",
    "team_id": "T-46",
    "team_name": "Mexico",
    "team_code": "MEX",
    "opponent_id": "T-30",
    "opponent_name": "France",
    "opponent_code": "FRA",
    "home_team": 0,
    "away_team": 1,
    "goals_for": 1,
    "goals_against": 4,
    "goal_differential": -3,
    "extra_time": 0,
    "penalty_shootout": 0,
    "penalties_for": 0,
    "penalties_against": 0,
    "result": "lose",
    "win": 0,
    "lose": 1,
    "draw": 0
  }
]
```

## teams.csv

| Property | Value |
| --- | --- |
| Filename | teams.csv |
| Rows | 88 |
| Columns | 14 |
| Belongs to | teams |
| Column names | key_id, team_id, team_name, team_code, mens_team, womens_team, federation_name, region_name, confederation_id, confederation_name, confederation_code, mens_team_wikipedia_link, womens_team_wikipedia_link, federation_wikipedia_link |
| Primary key candidates | key_id; team_id |
| Composite key candidates | none detected |
| Foreign key candidates | confederation_id -> confederations.confederation_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| team_id | object |
| team_name | object |
| team_code | object |
| mens_team | int64 |
| womens_team | int64 |
| federation_name | object |
| region_name | object |
| confederation_id | object |
| confederation_name | object |
| confederation_code | object |
| mens_team_wikipedia_link | object |
| womens_team_wikipedia_link | object |
| federation_wikipedia_link | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |
| mens_team | 0.00% |
| womens_team | 0.00% |
| federation_name | 0.00% |
| region_name | 0.00% |
| confederation_id | 0.00% |
| confederation_name | 0.00% |
| confederation_code | 0.00% |
| mens_team_wikipedia_link | 0.00% |
| womens_team_wikipedia_link | 0.00% |
| federation_wikipedia_link | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| to this file | tournaments | host_country | teams | team_id | codebook reference |
| from this file | teams | confederation_id | confederations | confederation_id | codebook reference |
| to this file | matches | home_team_id | teams | team_id | codebook reference |
| to this file | matches | away_team_id | teams | team_id | codebook reference |
| to this file | qualified_teams | team_id | teams | team_id | codebook reference |
| to this file | squads | team_id | teams | team_id | codebook reference |
| to this file | manager_appointments | team_id | teams | team_id | codebook reference |
| to this file | team_appearances | team_id | teams | team_id | codebook reference |
| to this file | team_appearances | opponent_id | teams | team_id | codebook reference |
| to this file | player_appearances | team_id | teams | team_id | codebook reference |
| to this file | manager_appearances | team_id | teams | team_id | codebook reference |
| to this file | goals | team_id | teams | team_id | codebook reference |
| to this file | goals | player_team_id | teams | team_id | codebook reference |
| to this file | penalty_kicks | team_id | teams | team_id | codebook reference |
| to this file | bookings | team_id | teams | team_id | codebook reference |
| to this file | substitutions | team_id | teams | team_id | codebook reference |
| to this file | host_countries | team_id | teams | team_id | codebook reference |
| to this file | group_standings | team_id | teams | team_id | codebook reference |
| to this file | tournament_standings | team_id | teams | team_id | codebook reference |
| to this file | award_winners | team_id | teams | team_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "team_id": "T-01",
    "team_name": "Algeria",
    "team_code": "DZA",
    "mens_team": 1,
    "womens_team": 0,
    "federation_name": "Algerian Football Federation",
    "region_name": "Africa",
    "confederation_id": "CF-2",
    "confederation_name": "Confederation of African Football",
    "confederation_code": "CAF",
    "mens_team_wikipedia_link": "https://en.wikipedia.org/wiki/Algeria_national_football_team",
    "womens_team_wikipedia_link": "not applicable",
    "federation_wikipedia_link": "https://en.wikipedia.org/wiki/Algerian_Football_Federation"
  },
  {
    "key_id": 2,
    "team_id": "T-02",
    "team_name": "Angola",
    "team_code": "AGO",
    "mens_team": 1,
    "womens_team": 0,
    "federation_name": "Angolan Football Federation",
    "region_name": "Africa",
    "confederation_id": "CF-2",
    "confederation_name": "Confederation of African Football",
    "confederation_code": "CAF",
    "mens_team_wikipedia_link": "https://en.wikipedia.org/wiki/Angola_national_football_team",
    "womens_team_wikipedia_link": "not applicable",
    "federation_wikipedia_link": "https://en.wikipedia.org/wiki/Angolan_Football_Federation"
  }
]
```

## tournament_stages.csv

| Property | Value |
| --- | --- |
| Filename | tournament_stages.csv |
| Rows | 155 |
| Columns | 16 |
| Belongs to | tournaments |
| Column names | key_id, tournament_id, tournament_name, stage_number, stage_name, group_stage, knockout_stage, unbalanced_groups, start_date, end_date, count_matches, count_teams, count_scheduled, count_replays, count_playoffs, count_walkovers |
| Primary key candidates | key_id |
| Composite key candidates | none detected |
| Foreign key candidates | tournament_id -> tournaments.tournament_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| stage_number | int64 |
| stage_name | object |
| group_stage | int64 |
| knockout_stage | int64 |
| unbalanced_groups | int64 |
| start_date | object |
| end_date | object |
| count_matches | int64 |
| count_teams | int64 |
| count_scheduled | int64 |
| count_replays | int64 |
| count_playoffs | int64 |
| count_walkovers | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| stage_number | 0.00% |
| stage_name | 0.00% |
| group_stage | 0.00% |
| knockout_stage | 0.00% |
| unbalanced_groups | 0.00% |
| start_date | 0.00% |
| end_date | 0.00% |
| count_matches | 0.00% |
| count_teams | 0.00% |
| count_scheduled | 0.00% |
| count_replays | 0.00% |
| count_playoffs | 0.00% |
| count_walkovers | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | tournament_stages | tournament_id | tournaments | tournament_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "stage_number": 1,
    "stage_name": "group stage",
    "group_stage": 1,
    "knockout_stage": 0,
    "unbalanced_groups": 1,
    "start_date": "1930-07-13",
    "end_date": "1930-07-22",
    "count_matches": 15,
    "count_teams": 13,
    "count_scheduled": 15,
    "count_replays": 0,
    "count_playoffs": 0,
    "count_walkovers": 0
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "stage_number": 2,
    "stage_name": "semi-finals",
    "group_stage": 0,
    "knockout_stage": 1,
    "unbalanced_groups": 0,
    "start_date": "1930-07-26",
    "end_date": "1930-07-27",
    "count_matches": 2,
    "count_teams": 4,
    "count_scheduled": 2,
    "count_replays": 0,
    "count_playoffs": 0,
    "count_walkovers": 0
  }
]
```

## tournament_standings.csv

| Property | Value |
| --- | --- |
| Filename | tournament_standings.csv |
| Rows | 120 |
| Columns | 7 |
| Belongs to | standings |
| Column names | key_id, tournament_id, tournament_name, position, team_id, team_name, team_code |
| Primary key candidates | key_id |
| Composite key candidates | tournament_id + team_id |
| Foreign key candidates | tournament_id -> tournaments.tournament_id; team_id -> teams.team_id |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| position | int64 |
| team_id | object |
| team_name | object |
| team_code | object |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| position | 0.00% |
| team_id | 0.00% |
| team_name | 0.00% |
| team_code | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | tournament_standings | tournament_id | tournaments | tournament_id | codebook reference |
| from this file | tournament_standings | team_id | teams | team_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "position": 1,
    "team_id": "T-84",
    "team_name": "Uruguay",
    "team_code": "URY"
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "position": 2,
    "team_id": "T-03",
    "team_name": "Argentina",
    "team_code": "ARG"
  }
]
```

## tournaments.csv

| Property | Value |
| --- | --- |
| Filename | tournaments.csv |
| Rows | 30 |
| Columns | 18 |
| Belongs to | tournaments |
| Column names | key_id, tournament_id, tournament_name, year, start_date, end_date, host_country, winner, host_won, count_teams, group_stage, second_group_stage, final_round, round_of_16, quarter_finals, semi_finals, third_place_match, final |
| Primary key candidates | key_id; tournament_id |
| Composite key candidates | none detected |
| Foreign key candidates | none detected |
| Duplicate count | 0 |

### Data Types

| Column | Inferred dtype |
| --- | --- |
| key_id | int64 |
| tournament_id | object |
| tournament_name | object |
| year | int64 |
| start_date | object |
| end_date | object |
| host_country | object |
| winner | object |
| host_won | int64 |
| count_teams | int64 |
| group_stage | int64 |
| second_group_stage | int64 |
| final_round | int64 |
| round_of_16 | int64 |
| quarter_finals | int64 |
| semi_finals | int64 |
| third_place_match | int64 |
| final | int64 |

### Missing-Value Percentages

| Column | Missing % |
| --- | --- |
| key_id | 0.00% |
| tournament_id | 0.00% |
| tournament_name | 0.00% |
| year | 0.00% |
| start_date | 0.00% |
| end_date | 0.00% |
| host_country | 0.00% |
| winner | 0.00% |
| host_won | 0.00% |
| count_teams | 0.00% |
| group_stage | 0.00% |
| second_group_stage | 0.00% |
| final_round | 0.00% |
| round_of_16 | 0.00% |
| quarter_finals | 0.00% |
| semi_finals | 0.00% |
| third_place_match | 0.00% |
| final | 0.00% |

### Relationships Between Files

| Direction | From file | From column | To file | To column | Basis |
| --- | --- | --- | --- | --- | --- |
| from this file | tournaments | host_country | teams | team_id | codebook reference |
| to this file | matches | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | qualified_teams | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | squads | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | manager_appointments | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | referee_appointments | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | team_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | player_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | manager_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | referee_appearances | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | goals | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | penalty_kicks | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | bookings | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | substitutions | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | host_countries | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | tournament_stages | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | groups | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | group_standings | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | tournament_standings | tournament_id | tournaments | tournament_id | codebook reference |
| to this file | award_winners | tournament_id | tournaments | tournament_id | codebook reference |

### Example Records

```json
[
  {
    "key_id": 1,
    "tournament_id": "WC-1930",
    "tournament_name": "1930 FIFA Men's World Cup",
    "year": 1930,
    "start_date": "1930-07-13",
    "end_date": "1930-07-30",
    "host_country": "Uruguay",
    "winner": "Uruguay",
    "host_won": 1,
    "count_teams": 13,
    "group_stage": 1,
    "second_group_stage": 0,
    "final_round": 0,
    "round_of_16": 0,
    "quarter_finals": 0,
    "semi_finals": 1,
    "third_place_match": 0,
    "final": 1
  },
  {
    "key_id": 2,
    "tournament_id": "WC-1934",
    "tournament_name": "1934 FIFA Men's World Cup",
    "year": 1934,
    "start_date": "1934-05-27",
    "end_date": "1934-06-10",
    "host_country": "Italy",
    "winner": "Italy",
    "host_won": 1,
    "count_teams": 16,
    "group_stage": 0,
    "second_group_stage": 0,
    "final_round": 0,
    "round_of_16": 1,
    "quarter_finals": 1,
    "semi_finals": 1,
    "third_place_match": 1,
    "final": 1
  }
]
```

## Version 1 Recommendation

Use these files for Version 1 because they support the platform MVP across tournaments, matches, teams, players, and player events without requiring advanced metrics that are not confirmed.

| Use in V1 | Reason |
| --- | --- |
| bookings.csv | Core platform entity or event fact table |
| goals.csv | Core platform entity or event fact table |
| group_standings.csv | Core platform entity or event fact table |
| matches.csv | Core platform entity or event fact table |
| player_appearances.csv | Core platform entity or event fact table |
| players.csv | Core platform entity or event fact table |
| squads.csv | Core platform entity or event fact table |
| substitutions.csv | Core platform entity or event fact table |
| team_appearances.csv | Core platform entity or event fact table |
| teams.csv | Core platform entity or event fact table |
| tournament_standings.csv | Core platform entity or event fact table |
| tournaments.csv | Core platform entity or event fact table |

## Postpone

Postpone these files until the core platform is stable. They are useful for enrichment, officials analysis, award analysis, validation, or additional context, but are not required for the MVP.

| Postpone | Reason |
| --- | --- |
| award_winners.csv | Useful enrichment or supporting/reference table outside MVP scope |
| awards.csv | Useful enrichment or supporting/reference table outside MVP scope |
| confederations.csv | Useful enrichment or supporting/reference table outside MVP scope |
| groups.csv | Useful enrichment or supporting/reference table outside MVP scope |
| host_countries.csv | Useful enrichment or supporting/reference table outside MVP scope |
| manager_appearances.csv | Useful enrichment or supporting/reference table outside MVP scope |
| manager_appointments.csv | Useful enrichment or supporting/reference table outside MVP scope |
| managers.csv | Useful enrichment or supporting/reference table outside MVP scope |
| penalty_kicks.csv | Useful enrichment or supporting/reference table outside MVP scope |
| qualified_teams.csv | Useful enrichment or supporting/reference table outside MVP scope |
| referee_appearances.csv | Useful enrichment or supporting/reference table outside MVP scope |
| referee_appointments.csv | Useful enrichment or supporting/reference table outside MVP scope |
| referees.csv | Useful enrichment or supporting/reference table outside MVP scope |
| stadiums.csv | Useful enrichment or supporting/reference table outside MVP scope |
| tournament_stages.csv | Useful enrichment or supporting/reference table outside MVP scope |

## Join Risks

- Some identifiers are source-specific and must be joined only through documented keys or validated shared columns.
- `key_id` is a row identifier within each file and should not be used to join across files.
- `player_id`, `team_id`, and `match_id` appear broadly, but composite grain still matters; joining player events directly to player appearances may duplicate rows if match/team/player grain is not respected.
- Earlier tournaments have structural missingness for appearances, bookings, and substitutions, so cross-era player comparisons can be biased.
- Some fields contain high missingness because they only apply to knockout stages, penalties, own goals, stoppage time, or gender/tournament-specific cases.
- Names should not be used as join keys because player/team names can repeat or vary.
- License obligations from CC-BY-SA 4.0 apply to redistributed raw or derived data.
