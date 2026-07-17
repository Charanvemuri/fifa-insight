# FIFA Insight

**FIFA Insight is a production-style historical World Cup analytics platform that turns validated public football data into a SQLite warehouse and a polished Streamlit dashboard.**

GitHub repository name: `fifa-insight`

GitHub repository: [https://github.com/Charanvemuri/fifa-insight](https://github.com/Charanvemuri/fifa-insight)

Live application: [https://fifa-insight.streamlit.app](https://fifa-insight.streamlit.app)

## Dashboard Preview

![FIFA Insight dashboard preview](assets/dashboard_preview.png)

Architecture preview:

![Architecture diagram](assets/architecture_diagram.png)

## Key Features

- End-to-end data workflow from raw source files to validated analytics tables.
- Reproducible cleaning, feature engineering, and SQLite warehouse build scripts.
- Streamlit dashboard with nine portfolio-ready pages, including an About This Project page.
- Cached, parameterized SQLite queries for dashboard data access.
- Documented schema, data dictionary, feature definitions, database design, and deployment steps.
- CI-ready tests, linting, formatting checks, and coverage reporting.

## Supported Analytics

- Tournament summaries, winners, runner-up, third-place, goals, teams, players, and scoring averages.
- Team performance: wins, draws, losses, goals for, goals against, goal difference, points, win percentage, clean sheets.
- Player performance: appearances, starts, substitute appearances, goals, penalty goals, own goals, cards, sending-offs.
- Match intelligence: scores, result type, stage, high-scoring flags, extra-time flags, penalty-shootout flags.
- Goal timeline analytics: event minute, match period, stoppage time, opening goals, penalties, own goals.
- Discipline analytics from aggregated card data.

## Data Limitations

The confirmed dataset schema does **not** support:

- assists
- xG
- shots
- passing statistics
- tackles
- minutes played
- per-90 metrics
- player ratings

Attendance, venue, and referee fields are not included in the Phase 6 SQLite warehouse used by the dashboard.

## Architecture Overview

```text
Raw CSV data
  -> Validation
  -> Cleaning
  -> Feature Engineering
  -> SQLite Warehouse
  -> Query Layer
  -> Streamlit Dashboard
```

## Data Pipeline

![Data pipeline](assets/data_pipeline.png)

Main pipeline commands:

```bash
python scripts/run_cleaning_pipeline.py
python scripts/run_feature_pipeline.py
python scripts/load_sqlite.py
```

## Database Design

SQLite database path:

```text
database/fifa_world_cup.db
```

Core tables:

- `tournaments`
- `teams`
- `matches`
- `players`
- `goal_events`
- `discipline_events`
- `player_tournament_summary`
- `team_tournament_summary`
- `team_all_time_summary`
- `tournament_summary`

See [docs/database_schema.md](docs/database_schema.md) and [docs/database_queries.md](docs/database_queries.md).

## Dashboard Pages

- Executive Overview
- Tournament Intelligence
- Player Intelligence
- Team Intelligence
- Match Intelligence
- Discipline Analytics
- Goal Timeline
- Search Explorer
- About This Project

See [docs/dashboard_complete.md](docs/dashboard_complete.md).

## Technology Stack

- Python
- Pandas
- SQLite
- Streamlit
- Plotly
- Pytest
- Ruff
- Docker
- GitHub Actions

## Repository Structure

```text
.
├── app.py
├── assets/
├── dashboard/
├── database/
├── docs/
├── scripts/
├── src/
├── tests/
├── requirements.txt
├── Dockerfile
└── .github/workflows/ci.yml
```

## Local Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Database Rebuild

The deployed dashboard uses the committed SQLite database. To rebuild it from local processed artifacts:

```bash
python scripts/run_cleaning_pipeline.py
python scripts/run_feature_pipeline.py
python scripts/load_sqlite.py
```

## Run Streamlit

```bash
streamlit run app.py
```

## Testing

```bash
python -m pytest
python -m pytest --cov=dashboard --cov=src --cov-report=term-missing
python -m ruff check .
python -m ruff format --check .
```

## Deployment

Streamlit Community Cloud entry point:

```text
app.py
```

The deployment should include `database/fifa_world_cup.db`, `requirements.txt`, `.streamlit/config.toml`, and the dashboard source files. See [docs/deployment.md](docs/deployment.md).

Live demo: [https://fifa-insight.streamlit.app](https://fifa-insight.streamlit.app)

## Dataset Attribution And License

This project uses the Fjelstul World Cup Database by Joshua C. Fjelstul.

- Dataset license: Creative Commons Attribution-ShareAlike 4.0 International
- Project code license: MIT

The dataset license is separate from the project code license. Attribution and share-alike requirements apply to source and derived data assets.

## Future Roadmap

- Add Match Explorer drill-through interactions.
- Add richer stage-level discipline data if an approved source supports it.
- Add venue/referee/attendance analysis if supported by a verified and licensed dataset.
- Add ML only after careful target definition and leakage review.

## Author

Sai Charan Vemuri

Portfolio project: `fifa-insight`
