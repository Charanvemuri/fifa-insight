# Phase 2: Dataset Research and Selection

Research date: 2026-07-17

Project: FIFA Insight

## Scope and Constraints

This document evaluates public datasets for:

1. Historical FIFA World Cup matches
2. Player-level World Cup statistics
3. Team and tournament results

No datasets were downloaded. No websites were scraped. This research is based on public documentation, dataset pages, schemas, and licensing notes.

## Candidate Dataset 1: Fjelstul World Cup Database

Source:

- GitHub: https://github.com/jfjelstul/worldcup
- DataHub mirror/package: https://datahub.io/football/worldcup

### Confirmed Facts

- The database was created by Joshua C. Fjelstul, Ph.D.
- The GitHub repository describes it as covering all 22 men's World Cup tournaments from 1930 through 2022 and 9 women's tournaments from 1991 through 2019.
- The database includes 27 datasets covering tournaments, teams, players, managers, referees, matches, goals, bookings, penalty kicks, substitutions, group standings, tournament standings, awards, and related entities.
- DataHub lists the package as CSV format, 36 files, updated about one month before this research date, with stable file URLs.
- DataHub lists the license as Creative Commons Attribution-ShareAlike 4.0 International.
- The GitHub README states the database and `worldcup` package are published under CC BY-SA 4.0.
- The GitHub README states the data is coded from Wikipedia pages and some information is cross-referenced with official FIFA match reports.
- The repository provides data in `.RData`, `.csv`, `.json`, and SQLite formats.
- The repository provides a codebook in PDF and CSV formats.

### Confirmed Available Tables and Useful Columns

Minimum relevant tables:

- `tournaments`
  - `tournament_id`, `tournament_name`, `year`, `start_date`, `end_date`, `host_country`, `winner`, `count_teams`
- `matches`
  - `tournament_id`, `tournament_name`, `match_id`, `match_name`, `stage_name`, `group_name`, `match_date`, `match_time`, `stadium_name`, `city_name`, `country_name`, `home_team_id`, `home_team_name`, `home_team_code`, `away_team_id`, `away_team_name`, `away_team_code`, `score`, `home_team_score`, `away_team_score`, `extra_time`, `penalty_shootout`, `score_penalties`, `result`, `home_team_win`, `away_team_win`, `draw`
- `team_appearances`
  - `tournament_id`, `match_id`, `team_id`, `team_name`, `team_code`, `opponent_id`, `opponent_name`, `opponent_code`, `goals_for`, `goals_against`, `goal_differential`, `result`, `win`, `lose`, `draw`
- `players`
  - `player_id`, `family_name`, `given_name`, `birth_date`, positional flags, `count_tournaments`, `list_tournaments`, `player_wikipedia_link`
- `squads`
  - `tournament_id`, `team_id`, `team_name`, `team_code`, `player_id`, `family_name`, `given_name`, `shirt_number`, `position_name`, `position_code`
- `player_appearances`
  - `tournament_id`, `match_id`, `match_date`, `stage_name`, `group_name`, `team_id`, `team_name`, `team_code`, `player_id`, `family_name`, `given_name`, `shirt_number`, `position_name`, `position_code`, `starter`, `substitute`
- `goals`
  - `goal_id`, `tournament_id`, `match_id`, `team_id`, `team_name`, `team_code`, `player_id`, `family_name`, `given_name`, `shirt_number`, `player_team_id`, `player_team_name`, `player_team_code`, `minute_label`, `minute_regulation`, `minute_stoppage`, `match_period`, `own_goal`, `penalty`
- `bookings`
  - `booking_id`, `tournament_id`, `match_id`, `team_id`, `player_id`, `minute_label`, `minute_regulation`, `minute_stoppage`, `yellow_card`, `red_card`, `second_yellow_card`, `sending_off`
- `substitutions`
  - `substitution_id`, `tournament_id`, `match_id`, `team_id`, `player_id`, `minute_label`, `minute_regulation`, `minute_stoppage`, `going_off`, `coming_on`
- `group_standings`
  - `tournament_id`, `stage_name`, `group_name`, `position`, `team_id`, `team_name`, `team_code`, `played`, `wins`, `draws`, `losses`, `goals_for`, `goals_against`, `goal_difference`, `points`, `advanced`
- `tournament_standings`
  - `tournament_id`, `tournament_name`, `position`, `team_id`, `team_name`, `team_code`

### Evaluation

- Source credibility: Strong for a public portfolio. It is maintained by a named academic author, has a documented GitHub repository, explicit codebook, replication code, and has been referenced by media/data communities.
- Available columns: Strong. It covers the platform's expected match, team, tournament, player, goal, booking, substitution, and squad needs.
- Tournament coverage: Strong for historical men's World Cups through 2022. It also includes women's tournaments, but this project should initially filter to men's tournaments unless the product scope explicitly expands.
- Player-level detail: Strong relative to public datasets. It includes squads, player match appearances, goals, bookings, substitutions, and penalty shootouts. However, advanced event metrics such as assists, expected goals, passes, tackles, distance covered, and minutes played should not be assumed from the confirmed schema.
- Missing data: Known limitations are documented. Player appearances and substitutions start in 1970 because earlier FIFA match reports do not include substitution information. Bookings start in 1970 because yellow/red cards were introduced then. Shirt number handling is limited before 1954. Event times can vary slightly across sources.
- Update frequency: GitHub release history appears slower, while DataHub reports a recent package update. Treat historical coverage through 2022 as stable; do not assume 2026 live updating from this source.
- File format: Strong. CSV, JSON, SQLite, and RData are available.
- Licensing and redistribution restrictions: Usable but important. CC BY-SA 4.0 permits redistribution and modification with attribution, modification notices, and share-alike obligations. A public GitHub portfolio can use it, but derived data/documentation should preserve attribution and compatible licensing notices.
- Ease of reproducibility: Strong. Stable repository, published files, codebook, and replication code. DataHub also exposes stable CSV URLs.
- Suitability for public GitHub portfolio: Strong, if attribution and CC BY-SA obligations are handled carefully.

## Candidate Dataset 2: openfootball/worldcup

Source:

- GitHub: https://github.com/openfootball/worldcup
- JSON mirror: https://github.com/openfootball/worldcup.json

### Confirmed Facts

- The repository describes itself as free, open, public domain football datasets in Football.TXT format for World Cups, including Qatar 2022 and Canada/USA/Mexico 2026.
- The GitHub repository lists the license as CC0-1.0.
- The repository includes match schedules and results in Football.TXT format.
- The README notes a related `openfootball/worldcup.more` dataset for lineups, substitutions, sent-off players, and more.
- The project documentation states updates are volunteer-driven and not guaranteed on a schedule.

### Evaluation

- Source credibility: Good. It is a long-running open-data project with clear public-domain licensing.
- Available columns: Medium. The base data is strong for fixtures, teams, stages, venues, dates, and scores, but less convenient for normalized analytics without parsing Football.TXT or generated JSON/CSV.
- Tournament coverage: Good for many World Cup tournaments and includes 2026 structure/schedule material.
- Player-level detail: Weak to medium. The base repository is not ideal for player-level analytics. The related `worldcup.more` may add lineups and player events, but it would require separate verification before use.
- Missing data: Depends on tournament and file. The project's volunteer-maintained nature means completeness must be validated after download.
- Update frequency: Volunteer-driven; no guaranteed schedule.
- File format: Football.TXT source, generated JSON mirror, and conversion tooling to CSV/JSON.
- Licensing and redistribution restrictions: Excellent. CC0-1.0 is ideal for redistribution.
- Ease of reproducibility: Medium. Reproducible if we pin repository commits and use documented converters, but more work than ready-to-use CSV tables.
- Suitability for public GitHub portfolio: Good as a secondary validation/reference source, especially for match schedules and results, but not ideal as the primary player-performance source.

## Candidate Dataset 3: FIFA.com Statistics and Match Reports

Source:

- FIFA.com tournament statistics and match pages
- Terms: https://inside.fifa.com/terms-of-service

### Confirmed Facts

- FIFA.com publishes official tournament coverage, live/statistics pages, and match reports.
- FIFA's statistics pages expose player statistics categories such as goals, assists, minutes played, attacking, distribution, defending, discipline, goalkeeping, movement, and physical metrics for current tournaments.
- FIFA's Terms of Service restrict use of FIFA content unless allowed under the terms or separately agreed.

### Evaluation

- Source credibility: Excellent as the official competition source.
- Available columns: Potentially rich for current tournaments, but no verified public bulk dataset endpoint was identified for historical reproducible downloads.
- Tournament coverage: Strong for official records, but practical bulk access is unclear.
- Player-level detail: Strong on the live site for current tournaments, but not verified as a downloadable, licensed dataset for this project.
- Missing data: Unknown without a licensed data export or official API.
- Update frequency: Excellent for current tournaments, but this is not enough for reproducible portfolio use.
- File format: Not confirmed as reusable CSV/JSON bulk data.
- Licensing and redistribution restrictions: High risk. FIFA content is protected by terms and brand/content restrictions.
- Ease of reproducibility: Low without an official export/API and explicit license.
- Suitability for public GitHub portfolio: Not recommended as a dataset source. It can be cited manually as an official reference, but should not be scraped or redistributed.

## Candidate Dataset 4: Kaggle World Cup Datasets

Examples observed:

- "A Comprehensive Database on the FIFA World Cup" mirrors the Fjelstul World Cup Database.
- "FIFA World Cup All Dataset" is listed as CC0 on Kaggle.

### Evaluation

- Source credibility: Mixed. Kaggle is a convenient hosting platform, but dataset provenance varies by uploader.
- Available columns: Varies by dataset. Some Kaggle datasets mirror well-documented sources; others provide limited documentation.
- Tournament coverage: Varies.
- Player-level detail: Varies and must be verified per dataset.
- Missing data: Often unclear unless the uploader provides a codebook and provenance.
- Update frequency: Varies.
- File format: Usually CSV.
- Licensing and redistribution restrictions: Varies by dataset page and can be less clear than upstream sources.
- Ease of reproducibility: Medium. Kaggle often requires API credentials or manual download steps.
- Suitability for public GitHub portfolio: Use only if the upstream source and license are clear. Prefer upstream GitHub/DataHub sources over Kaggle mirrors.

## Recommendation

### Primary Dataset Recommendation

Use the Fjelstul World Cup Database as the primary dataset.

Reasons:

- It covers the three required areas: historical matches, player-level World Cup statistics, and team/tournament results.
- It provides normalized identifiers across tournaments, matches, teams, players, and events.
- It has documented schema/codebook assets and reproducible source/replication notes.
- It is available in analysis-friendly formats, especially CSV and SQLite.
- Its license is explicit and compatible with a public GitHub portfolio if attribution and share-alike obligations are respected.

Important caveat:

- The project must include clear CC BY-SA 4.0 attribution before any dataset or derived data is committed or redistributed.

### Secondary Dataset Recommendation

Use openfootball/worldcup only if a secondary reference is needed for schedule/result validation or if we need a CC0 fallback for basic match-result pages.

Reasons:

- It has excellent redistribution terms under CC0-1.0.
- It is useful for independent validation of fixtures, dates, teams, venues, and scores.
- It is not sufficient as the primary source for player-performance analytics unless `worldcup.more` is separately verified.

## Risks of Joining Datasets from Different Sources

Joining Fjelstul data with openfootball, FIFA.com, Kaggle, or other sources introduces several risks:

- Team naming differences: `USA`, `United States`, `United States of America`, historical country names, and FIFA-style names may not match directly.
- Player identity ambiguity: names are not unique, transliterations differ, and single-name players require stable IDs or source-specific links.
- Match identity mismatch: match IDs are source-specific; joins may require tournament, date, teams, stage, and score matching.
- Time/event disagreement: goal, booking, and substitution minutes can differ by source.
- Coverage mismatch: player appearances and substitutions may exist only from 1970 onward in one source while another source handles earlier tournaments differently.
- Licensing contamination: combining CC BY-SA data with differently licensed data can affect redistribution requirements.
- Metric definition drift: "assists", "minutes played", "starter", "substitute", and card categories may be defined differently or be unavailable in some sources.

Recommendation: start with one primary source and only add a secondary source for validation after defining deterministic matching rules and documenting conflicts.

## Minimum Viable Platform Fields

These fields are the minimum needed to build a credible first analytics platform release without inventing metrics.

### Tournament Dimension

- `tournament_id`
- `tournament_name`
- `year`
- `start_date`
- `end_date`
- `host_country`
- `winner`

### Match Dimension / Facts

- `match_id`
- `tournament_id`
- `stage_name`
- `group_name`
- `match_date`
- `stadium_name`
- `city_name`
- `country_name`
- `home_team_id`
- `home_team_name`
- `home_team_code`
- `away_team_id`
- `away_team_name`
- `away_team_code`
- `home_team_score`
- `away_team_score`
- `extra_time`
- `penalty_shootout`
- `result`

### Team Match Facts

- `match_id`
- `tournament_id`
- `team_id`
- `team_name`
- `team_code`
- `opponent_id`
- `opponent_name`
- `goals_for`
- `goals_against`
- `goal_differential`
- `result`
- `win`
- `lose`
- `draw`

### Player Dimension

- `player_id`
- `family_name`
- `given_name`
- `birth_date`
- `position_name`
- `position_code`
- `team_id`
- `team_name`
- `team_code`
- `tournament_id`
- `shirt_number`

### Player Match Appearance Facts

- `match_id`
- `tournament_id`
- `team_id`
- `player_id`
- `starter`
- `substitute`
- `position_name`
- `position_code`

Confirmed limitation: the reviewed schema confirms starter and substitute flags, but does not confirm a numeric `minutes_played` column in the listed fields. Do not build minutes-based metrics until the actual downloaded schema/codebook is validated.

### Player Event Facts

For goals:

- `goal_id`
- `match_id`
- `tournament_id`
- `team_id`
- `player_id`
- `minute_label`
- `minute_regulation`
- `minute_stoppage`
- `match_period`
- `own_goal`
- `penalty`

For cards:

- `booking_id`
- `match_id`
- `tournament_id`
- `team_id`
- `player_id`
- `minute_label`
- `yellow_card`
- `red_card`
- `second_yellow_card`
- `sending_off`

For substitutions:

- `substitution_id`
- `match_id`
- `tournament_id`
- `team_id`
- `player_id`
- `minute_label`
- `going_off`
- `coming_on`

## Metrics Safe for MVP if Schema Validation Passes

- Player goals
- Player penalties scored as goals
- Player own goals
- Player yellow cards
- Player red cards
- Player starts
- Player substitute appearances
- Team goals for and against
- Team wins, draws, losses
- Tournament winners and final standings
- Group standings

## Metrics Not Yet Approved

Do not implement these until data availability is verified from the downloaded files/codebook:

- Assists
- Minutes played
- Expected goals
- Passes
- Shots
- Tackles
- Saves
- Distance covered
- Player ratings
- Advanced possession or tracking metrics

## Next Phase Gate

Before downloading or implementing anything, get approval for:

1. Primary dataset: Fjelstul World Cup Database
2. Secondary dataset: openfootball/worldcup only for validation if needed
3. License handling plan for CC BY-SA 4.0 attribution and redistribution
