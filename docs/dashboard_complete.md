# Complete Dashboard

This document describes the completed Streamlit analytics product for FIFA Insight.

Run locally:

```bash
streamlit run app.py
```

## Pages

FIFA Insight includes nine pages:

1. Executive Overview
2. Tournament Intelligence
3. Player Intelligence
4. Team Intelligence
5. Match Intelligence
6. Discipline Analytics
7. Goal Timeline
8. Search Explorer
9. About This Project

## Data Source

All pages read from `database/fifa_world_cup.db` through cached functions in `dashboard/data_access.py`.

Streamlit pages do not read raw CSV files.

## Filters

| Page | Filters |
| --- | --- |
| Executive Overview | none |
| Tournament Intelligence | tournament category, tournament, team |
| Player Intelligence | tournament, player search, player selector |
| Team Intelligence | team, tournament |
| Match Intelligence | tournament, stage, home team, away team, result type, high-scoring flag, extra-time flag, penalty-shootout flag |
| Discipline Analytics | none in Phase 8 MVP |
| Goal Timeline Analytics | none in Phase 8 MVP |
| Search Explorer | search term, maximum results |
| About This Project | none |

## Chart Definitions

| Page | Charts |
| --- | --- |
| Executive Overview | goals by tournament year, matches by tournament year, top teams by wins, top goal scorers |
| Tournament Intelligence | team results, goals by stage, top scorers, scoring comparison over time |
| Player Intelligence | player goals by tournament, top scorers, starts vs substitute appearances, goals by event period |
| Team Intelligence | results by tournament, goals for vs goals against, win percentage trend, top team comparison |
| Match Intelligence | goals by stage, match-result distribution, highest-scoring matches, average goals by tournament, home vs away scoring |
| Discipline Analytics | cards by tournament, top disciplined teams, top carded players, yellow vs red cards, discipline trend by decade |
| Goal Timeline Analytics | goal-minute histogram, goals by match period, goals by decade, goals by tournament, top scoring minutes, penalty and own-goal trends |
| Search Explorer | searchable result table |
| About This Project | architecture diagram, data pipeline diagram, engineering notes |

## UI Design Decisions

- The Executive Overview opens with a product-style hero, platform description, and KPI row.
- KPI cards use consistent labels, spacing, borders, and responsive wrapping.
- A shared semantic palette keeps wins, draws, losses, goals, trends, and comparisons visually consistent.
- Long-name rankings use horizontal bar charts.
- Important chart summaries are paired with tables or download buttons where practical.
- The sidebar groups pages into Overview, Core Analytics, Specialized Analytics, and Project.
- A subtle shared footer shows dataset attribution, coverage, license, author, and repository link.

## Database Queries

Queries are centralized in `dashboard/data_access.py`.

Important query groups:

- KPI queries: `overall_kpis`, `discipline_kpis`, `goal_timeline_kpis`
- Filter queries: `tournament_list`, `team_list`, `match_filter_options`
- Page queries: `filtered_matches`, `tournament_summary`, `team_summary`, `player_summary`
- Chart queries: `goals_by_tournament`, `goals_by_decade`, `goals_by_stage`, `discipline_by_tournament`, `goals_by_minute`
- Search query: `search_all`

All user-facing filters are passed through parameterized SQL.

## Data Limitations

- Attendance is not available in the Phase 6 SQLite warehouse.
- Venue fields are not available in the Phase 6 SQLite warehouse.
- Referee fields are not available in the Phase 6 SQLite warehouse.
- Discipline Analytics uses `discipline_summary.csv` grain: one player/team/tournament discipline record, not raw event-level bookings.
- Cards by stage are not available because discipline summary has no stage-level field.
- Unsupported metrics remain absent: assists, minutes played, goals per 90, shots, xG, passes, tackles, and player ratings.
- Shootout penalty goals are excluded from match goal totals.

## Validation Results

Phase 8 validation completed with:

- all dashboard data-access tests passing
- all page modules importable
- all analytics pages plus About This Project loading through Streamlit's app test harness
- local Streamlit server returning HTTP 200

Known runtime note: local Streamlit launch may require permission to bind to `localhost:8501` in sandboxed environments.
