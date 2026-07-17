# Dashboard MVP

Phase 7 creates the first working Streamlit MVP for FIFA Insight.

Run command:

```bash
streamlit run app.py
```

## Page Structure

The MVP contains four pages:

1. Home / Executive Overview
2. Tournament Intelligence
3. Player Intelligence
4. Team Intelligence

The app reads from `database/fifa_world_cup.db` only. Streamlit pages do not read raw CSV files.

## SQL Query Areas

Reusable queries live in `dashboard/data_access.py` and use parameterized SQL.

| Function | Purpose |
| --- | --- |
| `overall_kpis` | Platform-level tournament, match, goal, team, player totals |
| `tournament_list` | Tournament filter values and inferred category |
| `tournament_summary` | Tournament-level metrics |
| `team_list` | Team filter values |
| `team_summary` | Team all-time or tournament-level metrics |
| `player_search` | Safe player search by name or ID |
| `player_summary` | Player all-time or tournament-level metrics |
| `top_goal_scorers` | Top player scoring table |
| `top_teams` | Top all-time team table |
| `goals_by_tournament` | Goals and matches by tournament year |
| `goals_by_decade` | Goals by decade |

## Filters

- Home / Executive Overview: no filters
- Tournament Intelligence: tournament category, tournament, optional team
- Player Intelligence: tournament filter, player search, player selector
- Team Intelligence: team selector, optional tournament filter

## Chart Definitions

| Page | Chart |
| --- | --- |
| Home / Executive Overview | Goals by tournament year |
| Home / Executive Overview | Matches by tournament year |
| Home / Executive Overview | Top 10 all-time teams by wins |
| Home / Executive Overview | Top 10 all-time goal scorers |
| Tournament Intelligence | Team results for selected tournament |
| Tournament Intelligence | Goals by stage |
| Tournament Intelligence | Top scorers in selected tournament |
| Tournament Intelligence | Tournament scoring comparison over time |
| Player Intelligence | Player goals by tournament |
| Player Intelligence | Top scorers |
| Player Intelligence | Starts versus substitute appearances |
| Player Intelligence | Goals by event period |
| Team Intelligence | Results by tournament |
| Team Intelligence | Goals for versus goals against |
| Team Intelligence | Win percentage trend |
| Team Intelligence | Top teams comparison |

## Known Limitations

- The dashboard does not display assists, minutes played, goals per 90, shots, xG, passes, tackles, or ratings because the confirmed source schema does not support them.
- Match goals exclude penalty shootout goals.
- Match/team result fields reflect advancement outcomes when penalty shootouts decide matches.
- Player birth-date limitations from Phase 4 are not surfaced in this MVP.
- Discipline Analytics, Goal Timeline Analytics, Match Explorer, machine learning, deployment, and Docker are intentionally postponed.
