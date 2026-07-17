# Column Availability Audit

Audit date: 2026-07-17

Dataset: Fjelstul World Cup Database

Scope: Published CSV files in `data/raw/worldcup-master/data-csv/`.

## Target Metric Availability

| Metric / concept | Confirmed available? | Evidence |
| --- | --- | --- |
| Assists | No | No column containing `assist` exists in any inspected CSV file. |
| Minutes played | No | No `minutes_played`, `minutes`, or equivalent player-duration column exists. |
| Event minute | Yes | `minute_label`, `minute_regulation`, and `minute_stoppage` exist in `goals.csv`, `bookings.csv`, and `substitutions.csv`. |
| Passes | No | No column containing `pass` or `passes` exists in any inspected CSV file. |
| Tackles | No | No column containing `tackle` or `tackles` exists in any inspected CSV file. |
| Shots | No | No column containing `shot` or `shots` exists in any inspected CSV file. |
| xG / expected goals | No | No column containing `xg` or `expected` exists in any inspected CSV file. |
| Substitutions | Yes | `substitutions.csv` exists and includes `substitution_id`, player/team/match identifiers, minute fields, `going_off`, and `coming_on`. |
| Starter/substitute flag | Yes | `player_appearances.csv` includes `starter` and `substitute`. |

## Confirmed Safe Player-Level MVP Metrics

These metrics can be considered for Phase 4 validation and cleaning because their source columns exist:

- Goals from `goals.csv`
- Penalty goals from `goals.csv.penalty`
- Own goals from `goals.csv.own_goal`
- Bookings from `bookings.csv`
- Yellow cards from `bookings.csv.yellow_card`
- Red cards from `bookings.csv.red_card`
- Second-yellow send-offs from `bookings.csv.second_yellow_card`
- Sending-offs from `bookings.csv.sending_off`
- Starts from `player_appearances.csv.starter`
- Substitute appearances from `player_appearances.csv.substitute`
- Substitution events from `substitutions.csv`

## Metrics Not Supported by Current Dataset

Do not implement these unless another approved and licensed dataset is added later:

- Assists
- Minutes played
- Passes
- Tackles
- Shots
- Expected goals / xG
- Saves
- Touches
- Distance covered
- Player ratings

## Important Interpretation Notes

- Event minute fields are not the same as minutes played.
- `group_standings.csv.played` is team matches played in a group, not player minutes or player appearances.
- `matches.csv.replayed` and `team_appearances.csv.replayed` describe replayed matches, not player participation time.
- `player_appearances.csv.substitute` confirms a player was listed as a substitute appearance, but it does not by itself provide minutes played.
- `substitutions.csv.going_off` and `substitutions.csv.coming_on` can support substitution-event analysis, but any derived minutes-played estimate would require careful assumptions and should not be treated as confirmed source data.
