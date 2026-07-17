# Project Blueprint

Project: FIFA Insight

GitHub repository name: `fifa-insight`

Blueprint date: 2026-07-17

Status: Architecture design only. No implementation, cleaning, feature engineering, or visualization creation has been performed.

## 1. Overall Project Architecture

The platform should be built as a reproducible analytics system with clear boundaries between data handling, storage, analytics logic, and the Streamlit user interface.

```text
Raw Data
    ↓
Data Validation
    ↓
Data Cleaning
    ↓
Feature Engineering
    ↓
SQLite Database
    ↓
Analytics Layer
    ↓
Visualization Layer
    ↓
Streamlit Dashboard
```

### Architecture Diagram

```mermaid
flowchart TD
    raw["Raw Data"]
    validation["Validation"]
    cleaning["Cleaning"]
    features["Feature Engineering"]
    sqlite["SQLite Database"]
    analytics["Analytics Layer"]
    visualization["Visualization Layer"]
    streamlit["Streamlit Dashboard"]

    raw --> validation
    validation --> cleaning
    cleaning --> features
    features --> sqlite
    sqlite --> analytics
    analytics --> visualization
    visualization --> streamlit
```

### Layer Responsibilities

| Layer | Responsibility | Main artifact |
| --- | --- | --- |
| Raw Data | Preserve original Fjelstul files without modification. | `data/raw/worldcup-master/` |
| Data Validation | Confirm schema, required columns, duplicate rules, missingness, key integrity, and supported metrics. | Validation reports and tests |
| Data Cleaning | Produce reproducible cleaned tables while preserving original column meaning. | `data/processed/` |
| Feature Engineering | Create only source-supported analytical fields and aggregate tables. | Feature tables or database views |
| SQLite Database | Store query-ready tables with documented primary/foreign keys. | `database/fifa_world_cup.db` |
| Analytics Layer | Encapsulate business logic, SQL queries, KPIs, and filters. | `dashboard/data_access.py` and `src/database/` |
| Visualization Layer | Convert analytics outputs into chart/table-ready objects. | `dashboard/charts.py` |
| Streamlit Dashboard | Provide the interactive recruiter-facing product. | `app.py` and `dashboard/pages/` |

## 2. Dashboard Page Hierarchy

The dashboard should feel like an analytics product, not a single report.

```text
🏠 Executive Dashboard
├── 🏆 Tournament Intelligence
├── ⚽ Player Intelligence
├── 🌍 Team Intelligence
├── 📈 Match Intelligence
├── 🟨 Discipline Analytics
├── 🕒 Goal Timeline Analytics
└── 🔍 Search Explorer
```

### Page Purpose

| Page | Purpose | Primary tables |
| --- | --- | --- |
| 🏠 Executive Dashboard | High-level KPIs, headline trends, and guided entry points into the product. | `tournaments`, `matches`, `team_appearances`, `goals`, `bookings`, `player_appearances` |
| 🏆 Tournament Intelligence | Compare tournaments by year, host, match volume, scoring, stages, winners, and standings. | `tournaments`, `matches`, `tournament_standings`, `group_standings` |
| ⚽ Player Intelligence | Analyze player appearances, starts, substitute appearances, goals, cards, and substitution events. | `players`, `squads`, `player_appearances`, `goals`, `bookings`, `substitutions` |
| 🌍 Team Intelligence | Analyze team records, goals for/against, knockout/group outcomes, and standings. | `teams`, `team_appearances`, `matches`, `group_standings`, `tournament_standings` |
| 📈 Match Intelligence | Inspect one match at a time with teams, score, stage, events, cards, and substitutions. | `matches`, `team_appearances`, `goals`, `bookings`, `substitutions`, `player_appearances` |
| 🟨 Discipline Analytics | Explore yellow cards, red cards, second yellows, sending-offs, and card timing. | `bookings`, `players`, `teams`, `matches`, `tournaments` |
| 🕒 Goal Timeline Analytics | Explore goal timing by tournament, team, match, player, period, regulation minute, stoppage time, penalty, and own goal. | `goals`, `players`, `teams`, `matches`, `tournaments` |
| 🔍 Search Explorer | Search and inspect tournaments, teams, players, matches, source fields, metric availability, and methodology notes. | Core tables, documentation, and validation outputs |

## 3. Database Schema

Version 1 should use a star-friendly relational model around tournaments, matches, teams, players, and event facts.

### Core Dimensions

| Table | Grain | Primary key candidate |
| --- | --- | --- |
| `dim_tournament` | One row per tournament | `tournament_id` |
| `dim_team` | One row per team | `team_id` |
| `dim_player` | One row per player | `player_id` |
| `dim_match` | One row per match | `match_id` |
| `dim_squad_player` | One player on one team roster in one tournament | `tournament_id`, `team_id`, `player_id` |

### Core Facts

| Table | Grain | Primary key candidate |
| --- | --- | --- |
| `fact_team_match` | One team in one match | `match_id`, `team_id` |
| `fact_player_appearance` | One player appearance record in one match | source `key_id` or composite after validation |
| `fact_goal` | One goal event | `goal_id` |
| `fact_booking` | One card/booking event | `booking_id` |
| `fact_substitution` | One substitution event record | `substitution_id` |
| `fact_group_standing` | One team in one tournament group/stage standing | source `key_id` or validated composite |
| `fact_tournament_standing` | One team finishing position in one tournament | source `key_id` or `tournament_id`, `team_id` |

### Relationship Overview

```mermaid
erDiagram
    dim_tournament ||--o{ dim_match : contains
    dim_tournament ||--o{ dim_squad_player : has
    dim_tournament ||--o{ fact_group_standing : has
    dim_tournament ||--o{ fact_tournament_standing : has
    dim_team ||--o{ dim_squad_player : rosters
    dim_team ||--o{ fact_team_match : appears
    dim_team ||--o{ fact_player_appearance : fields
    dim_player ||--o{ dim_squad_player : selected
    dim_player ||--o{ fact_player_appearance : appears
    dim_match ||--o{ fact_team_match : has
    dim_match ||--o{ fact_player_appearance : has
    dim_match ||--o{ fact_goal : has
    dim_match ||--o{ fact_booking : has
    dim_match ||--o{ fact_substitution : has
    dim_player ||--o{ fact_goal : scores
    dim_player ||--o{ fact_booking : receives
    dim_player ||--o{ fact_substitution : involved
```

## 4. Feature Engineering Plan

Feature engineering must be conservative and traceable to verified source columns.

### Supported Derived Fields

| Feature | Source columns | Notes |
| --- | --- | --- |
| `player_full_name` | `given_name`, `family_name` | Display field only; never use as a join key. |
| `match_year` | `match_date` or `year` | Useful for filters and trends. |
| `is_knockout_match` | `knockout_stage` | Already source-supported in match/team appearance data. |
| `is_group_stage_match` | `group_stage` | Already source-supported in match/team appearance data. |
| `goal_count` | `goal_id` | Aggregate count from `goals`. |
| `penalty_goal_count` | `penalty` | Count where `penalty = 1`. |
| `own_goal_count` | `own_goal` | Count where `own_goal = 1`. |
| `yellow_card_count` | `yellow_card` | Count from `bookings`. |
| `red_card_count` | `red_card` | Count from `bookings`. |
| `starts_count` | `starter` | Count from `player_appearances`. |
| `substitute_appearance_count` | `substitute` | Count from `player_appearances`. |
| `substitution_events_count` | `substitution_id` | Count from `substitutions`. |
| `goals_for_total` | `goals_for` | Aggregate from `team_appearances`. |
| `goals_against_total` | `goals_against` | Aggregate from `team_appearances`. |
| `goal_difference_total` | `goal_differential` | Aggregate from `team_appearances` or recompute from verified team totals. |

### Explicitly Unsupported for V1

Do not engineer these as if they are source facts:

- Assists
- Minutes played
- Passes
- Tackles
- Shots
- xG / expected goals
- Saves
- Touches
- Distance covered
- Player ratings

Substitution-derived minutes could be explored later as an assumption-based estimate, but it must not be represented as confirmed minutes played.

## 5. Supported KPIs

### Platform-Level KPIs

| KPI | Supported? | Source |
| --- | --- | --- |
| Number of tournaments | Yes | `tournaments.tournament_id` |
| Number of matches | Yes | `matches.match_id` |
| Number of teams | Yes | `teams.team_id` |
| Number of players | Yes | `players.player_id` |
| Total goals | Yes | `goals.goal_id` |
| Total bookings | Yes | `bookings.booking_id` |
| Total substitutions | Yes | `substitutions.substitution_id` |
| Average goals per match | Yes | `goals`, `matches` |
| Matches by stage | Yes | `matches.stage_name` |

### Team KPIs

| KPI | Supported? | Source |
| --- | --- | --- |
| Wins / draws / losses | Yes | `team_appearances.win`, `draw`, `lose` |
| Goals for / against | Yes | `team_appearances.goals_for`, `goals_against` |
| Goal differential | Yes | `team_appearances.goal_differential` |
| Tournament finishing position | Yes | `tournament_standings.position` |
| Group points | Yes | `group_standings.points` |

### Player KPIs

| KPI | Supported? | Source |
| --- | --- | --- |
| Appearances | Yes | `player_appearances` |
| Starts | Yes | `player_appearances.starter` |
| Substitute appearances | Yes | `player_appearances.substitute` |
| Goals | Yes | `goals.goal_id` |
| Penalty goals | Yes | `goals.penalty` |
| Own goals | Yes | `goals.own_goal` |
| Yellow cards | Yes | `bookings.yellow_card` |
| Red cards | Yes | `bookings.red_card` |
| Substitution events | Yes | `substitutions.substitution_id` |
| Assists | No | No source column |
| Minutes played | No | No source column |
| Shots / passes / tackles / xG | No | No source columns |

## 6. Charts To Build

Only build charts backed by confirmed fields.

| Page | Chart | Source |
| --- | --- | --- |
| 🏠 Executive Dashboard | KPI cards for tournaments, matches, teams, players, goals, bookings, substitutions | Core dimensions/events |
| 🏠 Executive Dashboard | Goals per tournament over time | `goals`, `tournaments` |
| 🏠 Executive Dashboard | Average goals per match by tournament | `goals`, `matches`, `tournaments` |
| 🏆 Tournament Intelligence | Tournament summary table | `tournaments`, `matches`, `tournament_standings` |
| 🏆 Tournament Intelligence | Match count by stage | `matches.stage_name` |
| 🏆 Tournament Intelligence | Group and tournament standings views | `group_standings`, `tournament_standings` |
| ⚽ Player Intelligence | Top goal scorers table/bar chart | `goals`, `players` |
| ⚽ Player Intelligence | Player starts vs substitute appearances | `player_appearances` |
| ⚽ Player Intelligence | Player cards leaderboard | `bookings`, `players` |
| 🌍 Team Intelligence | Team win/draw/loss stacked bar | `team_appearances` |
| 🌍 Team Intelligence | Goals for vs goals against scatter | `team_appearances` |
| 🌍 Team Intelligence | Team tournament finishing positions heatmap/table | `tournament_standings` |
| 📈 Match Intelligence | Match facts panel and scoreline | `matches` |
| 📈 Match Intelligence | Match event timeline | `goals`, `bookings`, `substitutions` |
| 🟨 Discipline Analytics | Cards by tournament/team/player | `bookings` |
| 🟨 Discipline Analytics | Bookings by match period/minute bucket | `bookings.minute_regulation`, `match_period` |
| 🕒 Goal Timeline Analytics | Goals by match period/minute bucket | `goals.minute_regulation`, `match_period` |
| 🕒 Goal Timeline Analytics | Penalty and own-goal timing views | `goals.penalty`, `goals.own_goal`, minute fields |
| 🔍 Search Explorer | Searchable entity tables for players, teams, matches, tournaments | Core dimensions/facts |
| 🔍 Search Explorer | Missingness and unsupported metric summary | Validation outputs and docs |

## 7. Navigation Flow

Primary navigation should support both executive scanning and deep analysis.

```text
🏠 Executive Dashboard
    ├── Select tournament
    │   ├── 🏆 Tournament Intelligence
    │   ├── 📈 Match Intelligence
    │   └── 🔍 Search Explorer
    ├── Select team
    │   └── 🌍 Team Intelligence
    ├── Select player
    │   └── ⚽ Player Intelligence
    ├── Explore discipline trends
    │   └── 🟨 Discipline Analytics
    └── Explore goal timing
        └── 🕒 Goal Timeline Analytics
```

Global filters should include:

- Tournament
- Year range
- Men's / women's tournament, using available tournament naming or team flags after validation
- Team
- Player
- Stage
- Match

Filter behavior should be centralized in the analytics layer so pages behave consistently.

## 8. Folder Responsibilities

| Folder | Responsibility |
| --- | --- |
| `app.py` | Streamlit entry point. |
| `dashboard/` | Streamlit page files, UI components, chart helpers, and cached data access. |
| `config/` | Paths, table names, validation settings, and application configuration. |
| `data/raw/` | Immutable downloaded source files. |
| `data/interim/` | Temporary pipeline outputs if needed during validation/cleaning. |
| `data/processed/` | Cleaned and feature-ready files generated by reproducible scripts. |
| `database/` | SQLite database files generated from processed data. |
| `docs/` | Research, metadata, data dictionary, schema overview, architecture, and methodology. |
| `scripts/` | CLI entry points for validation, cleaning, database build, and report generation. |
| `src/fifa_world_cup_player_analytics/data/` | Loading, validation, and cleaning modules. |
| `src/fifa_world_cup_player_analytics/features/` | Feature engineering modules. |
| `src/database/` | SQLite schema creation, loading, query examples, and validation helpers. |
| `tests/` | Unit and integration tests for pipeline, database, analytics, and app-support logic. |

## 9. Python Modules

Planned modules only. Do not implement until approved.

```text
src/fifa_world_cup_player_analytics/
├── data/
│   ├── paths.py                 # Central path resolution
│   ├── load_raw.py              # Raw CSV loading helpers
│   ├── validate_raw.py          # Schema and integrity validation
│   ├── clean.py                 # Cleaning transformations
│   └── write_processed.py       # Processed output writers
├── features/
│   ├── player_features.py       # Player aggregates from appearances/events
│   ├── team_features.py         # Team match and tournament aggregates
│   ├── tournament_features.py   # Tournament summary features
│   └── event_features.py        # Goal/card/substitution event features
├── database/
│   ├── schema.py                # SQLite DDL definitions
│   ├── build.py                 # Database build orchestration
│   ├── load.py                  # Table loading utilities
│   └── connection.py            # SQLite connection helpers
├── analytics/
│   ├── filters.py               # Shared filter definitions
│   ├── executive.py             # Executive Dashboard KPIs
│   ├── tournaments.py           # Tournament Intelligence queries
│   ├── players.py               # Player Intelligence queries
│   ├── teams.py                 # Team Intelligence queries
│   ├── matches.py               # Match Intelligence queries
│   ├── discipline.py            # Discipline Analytics queries
│   ├── goal_timeline.py         # Goal Timeline Analytics queries
│   └── search.py                # Search Explorer queries
└── visualization/
    ├── charts.py                # Shared chart creation helpers
    ├── tables.py                # Table formatting helpers
    └── view_models.py           # Page-specific presentation models
```

## 10. SQLite Schema

Proposed SQLite tables for Version 1:

```sql
dim_tournament(
  tournament_id PRIMARY KEY,
  tournament_name,
  year,
  start_date,
  end_date,
  host_country,
  winner,
  count_teams
)

dim_team(
  team_id PRIMARY KEY,
  team_name,
  team_code,
  mens_team,
  womens_team,
  federation_name,
  region_name,
  confederation_id,
  confederation_name,
  confederation_code
)

dim_player(
  player_id PRIMARY KEY,
  family_name,
  given_name,
  birth_date,
  female,
  goal_keeper,
  defender,
  midfielder,
  forward,
  count_tournaments,
  list_tournaments
)

dim_match(
  match_id PRIMARY KEY,
  tournament_id REFERENCES dim_tournament(tournament_id),
  match_name,
  stage_name,
  group_name,
  group_stage,
  knockout_stage,
  match_date,
  match_time,
  stadium_name,
  city_name,
  country_name,
  home_team_id REFERENCES dim_team(team_id),
  away_team_id REFERENCES dim_team(team_id),
  home_team_score,
  away_team_score,
  extra_time,
  penalty_shootout,
  result
)

dim_squad_player(
  tournament_id REFERENCES dim_tournament(tournament_id),
  team_id REFERENCES dim_team(team_id),
  player_id REFERENCES dim_player(player_id),
  shirt_number,
  position_name,
  position_code,
  PRIMARY KEY (tournament_id, team_id, player_id)
)

fact_team_match(
  match_id REFERENCES dim_match(match_id),
  tournament_id REFERENCES dim_tournament(tournament_id),
  team_id REFERENCES dim_team(team_id),
  opponent_id REFERENCES dim_team(team_id),
  home_team,
  away_team,
  goals_for,
  goals_against,
  goal_differential,
  result,
  win,
  lose,
  draw,
  PRIMARY KEY (match_id, team_id)
)

fact_player_appearance(
  source_key_id PRIMARY KEY,
  match_id REFERENCES dim_match(match_id),
  tournament_id REFERENCES dim_tournament(tournament_id),
  team_id REFERENCES dim_team(team_id),
  player_id REFERENCES dim_player(player_id),
  shirt_number,
  position_name,
  position_code,
  starter,
  substitute
)

fact_goal(
  goal_id PRIMARY KEY,
  match_id REFERENCES dim_match(match_id),
  tournament_id REFERENCES dim_tournament(tournament_id),
  team_id REFERENCES dim_team(team_id),
  player_id REFERENCES dim_player(player_id),
  player_team_id REFERENCES dim_team(team_id),
  minute_label,
  minute_regulation,
  minute_stoppage,
  match_period,
  own_goal,
  penalty
)

fact_booking(
  booking_id PRIMARY KEY,
  match_id REFERENCES dim_match(match_id),
  tournament_id REFERENCES dim_tournament(tournament_id),
  team_id REFERENCES dim_team(team_id),
  player_id REFERENCES dim_player(player_id),
  minute_label,
  minute_regulation,
  minute_stoppage,
  match_period,
  yellow_card,
  red_card,
  second_yellow_card,
  sending_off
)

fact_substitution(
  substitution_id PRIMARY KEY,
  match_id REFERENCES dim_match(match_id),
  tournament_id REFERENCES dim_tournament(tournament_id),
  team_id REFERENCES dim_team(team_id),
  player_id REFERENCES dim_player(player_id),
  minute_label,
  minute_regulation,
  minute_stoppage,
  match_period,
  going_off,
  coming_on
)

fact_group_standing(
  source_key_id PRIMARY KEY,
  tournament_id REFERENCES dim_tournament(tournament_id),
  stage_name,
  group_name,
  position,
  team_id REFERENCES dim_team(team_id),
  played,
  wins,
  draws,
  losses,
  goals_for,
  goals_against,
  goal_difference,
  points,
  advanced
)

fact_tournament_standing(
  source_key_id PRIMARY KEY,
  tournament_id REFERENCES dim_tournament(tournament_id),
  position,
  team_id REFERENCES dim_team(team_id)
)
```

SQLite design notes:

- Use source identifiers wherever stable and documented.
- Keep `source_key_id` where the source file has no stronger natural ID.
- Do not use `key_id` to join across source files.
- Use indexes on high-traffic filters: `tournament_id`, `team_id`, `player_id`, `match_id`, `year`, and `stage_name`.
- Keep raw source tables out of the analytics database unless a separate `raw_` schema/table strategy is explicitly approved.

## 11. Streamlit Page Structure

Planned structure only:

```text
app.py
dashboard/
├── components.py
├── charts.py
├── data_access.py
├── formatting.py
└── pages/
    ├── home.py
    ├── tournament_intelligence.py
    ├── player_intelligence.py
    ├── team_intelligence.py
    ├── match_intelligence.py
    ├── discipline_analytics.py
    ├── goal_timeline.py
    └── search_explorer.py
```

Streamlit design rules:

- Page files should call analytics-layer functions, not run raw SQL inline everywhere.
- Shared filters should be consistent across pages.
- Search Explorer should include methodology and metric-availability notes so engineering judgment remains visible without feeling like a separate academic appendix.
- Unsupported metrics should never appear as disabled-looking fake features; they should be documented in methodology.

## 12. Future Version 2 Enhancements

Version 2 should only expand after Version 1 is validated and tested.

### Data Enhancements

- Add an approved secondary dataset only if licensing and reproducibility are clear.
- Consider official or licensed event-level data for assists, shots, passes, tackles, xG, saves, and minutes played.
- Add `penalty_kicks.csv` for shootout-specific analysis.
- Add `stadiums.csv` for venue and geography pages.
- Add `awards.csv` and `award_winners.csv` for awards storytelling.
- Add managers and referees for tactical/discipline/officials analysis.

### Platform Enhancements

- Add automated validation reports in CI.
- Add SQL query tests against a temporary SQLite database.
- Add data lineage documentation for every table and KPI.
- Add exportable CSV summaries from the app.
- Add model experiments only where the target variable is valid and leakage is controlled.
- Add richer app polish: saved filters, deep links, downloadable methodology report, and responsive page layouts.

### Possible ML Enhancements

Only after the core data platform is stable:

- Match outcome classification using pre-match-safe team/tournament features.
- Team progression prediction using group-stage standings and match history.
- Player event clustering using confirmed event counts, not unsupported advanced metrics.

ML caution: do not train models using post-match outcomes to predict those same outcomes, and do not label derived estimates as source facts.

## Approval Gate

Before implementation, approve or revise:

1. Version 1 page hierarchy
2. Version 1 database tables
3. Supported KPI list
4. Chart list
5. Folder/module plan
6. Whether Phase 4 should start with data validation or SQLite schema design
