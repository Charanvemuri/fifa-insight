# Database Schema

Generated in Phase 6.

Database path: `database/fifa_world_cup.db`

Source: Phase 5 analytics tables in `data/processed/analytics/`.

## Design

The SQLite warehouse is a normalized analytics store built only from Phase 5 outputs. It does not read raw data and does not create dashboard, chart, notebook, or machine-learning artifacts.

## Tables

| Table | Source CSV | Grain | Primary key |
| --- | --- | --- | --- |
| `tournaments` | `tournament_summary.csv` | one row per tournament | `tournament_id` |
| `teams` | `team_all_time_summary.csv` | one row per team | `team_id` |
| `players` | `player_all_time_summary.csv` | one row per player | `player_id` |
| `matches` | `match_analytics.csv` | one row per match | `match_id` |
| `goal_events` | `goal_events_analytics.csv` | one row per goal event | `goal_id` |
| `discipline_events` | `discipline_summary.csv` | one player/team/tournament discipline record | `tournament_id`, `team_id`, `player_id` |
| `player_tournament_summary` | `player_tournament_summary.csv` | one row per player/team/tournament | `tournament_id`, `team_id`, `player_id` |
| `team_tournament_summary` | `team_tournament_summary.csv` | one row per team/tournament | `tournament_id`, `team_id` |
| `team_all_time_summary` | `team_all_time_summary.csv` | one row per team | `team_id` |
| `tournament_summary` | `tournament_summary.csv` | one row per tournament | `tournament_id` |

## Relationships

```mermaid
erDiagram
    tournaments ||--o{ matches : contains
    tournaments ||--o{ goal_events : has
    tournaments ||--o{ discipline_events : has
    tournaments ||--o{ player_tournament_summary : has
    tournaments ||--o{ team_tournament_summary : has
    teams ||--o{ matches : home_or_away
    teams ||--o{ goal_events : scores
    teams ||--o{ discipline_events : receives_cards
    teams ||--o{ player_tournament_summary : fields
    teams ||--o{ team_tournament_summary : summarizes
    players ||--o{ goal_events : scores
    players ||--o{ discipline_events : receives_cards
    players ||--o{ player_tournament_summary : summarizes
    matches ||--o{ goal_events : contains
```

## Foreign Keys

- `matches.tournament_id -> tournaments.tournament_id`
- `matches.home_team_id -> teams.team_id`
- `matches.away_team_id -> teams.team_id`
- `goal_events.tournament_id -> tournaments.tournament_id`
- `goal_events.match_id -> matches.match_id`
- `goal_events.team_id -> teams.team_id`
- `goal_events.player_team_id -> teams.team_id`
- `goal_events.player_id -> players.player_id`
- `discipline_events.tournament_id -> tournaments.tournament_id`
- `discipline_events.team_id -> teams.team_id`
- `discipline_events.player_id -> players.player_id`
- `player_tournament_summary.tournament_id -> tournaments.tournament_id`
- `player_tournament_summary.team_id -> teams.team_id`
- `player_tournament_summary.player_id -> players.player_id`
- `team_tournament_summary.tournament_id -> tournaments.tournament_id`
- `team_tournament_summary.team_id -> teams.team_id`
- `team_all_time_summary.team_id -> teams.team_id`
- `tournament_summary.tournament_id -> tournaments.tournament_id`

## Indexes

- `idx_matches_tournament`
- `idx_matches_home_team`
- `idx_matches_away_team`
- `idx_goal_events_match`
- `idx_goal_events_player`
- `idx_goal_events_team`
- `idx_discipline_player`
- `idx_discipline_team`
- `idx_player_tournament_player`
- `idx_team_tournament_team`
- `idx_tournament_summary_year`

## Validation

The loader validates:

- row counts match the source analytics CSVs
- primary-key groups are unique
- `PRAGMA foreign_key_check` returns no violations
- database indexes are created

## Note On Discipline Events

Phase 5 produced `discipline_summary.csv`, not row-level booking events. The warehouse table `discipline_events` therefore uses the available Phase 5 discipline grain: one player/team/tournament discipline record with card counts.
