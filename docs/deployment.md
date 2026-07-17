# Deployment

This project is prepared for Streamlit Community Cloud and Docker-based local deployment.

## Streamlit Community Cloud

Entry point:

```text
app.py
```

Required repository files:

- `app.py`
- `dashboard/`
- `database/fifa_world_cup.db`
- `requirements.txt`
- `.streamlit/config.toml`

Do not commit `.streamlit/secrets.toml`.

## Streamlit Setup

Run locally:

```bash
streamlit run app.py
```

The dashboard uses relative paths and expects the SQLite database at:

```text
database/fifa_world_cup.db
```

## Docker

Build:

```bash
docker build -t fifa-insight .
```

Run:

```bash
docker run --rm -p 8501:8501 fifa-insight
```

Open:

```text
http://localhost:8501
```

## Deployment Notes

- No external secrets are required.
- No public deployment is configured automatically.
- GitHub Actions validates tests, linting, formatting, database presence, and app imports.
- The committed SQLite database is required for the dashboard unless the pipeline is run before app startup.
