# Platform Architecture

FIFA Insight is designed as a layered analytics product, not just a dashboard.

```text
Raw CSV data
    ↓
Data Validation
    ↓
Data Cleaning
    ↓
Feature Engineering
    ↓
SQLite Database
    ↓
Query Layer
    ↓
Visualization Layer
    ↓
Streamlit Dashboard
```

## Architecture Diagram

```mermaid
flowchart TD
    raw["Raw CSV data"]
    validation["Validation"]
    cleaning["Cleaning"]
    features["Feature Engineering"]
    sqlite["SQLite Warehouse"]
    analytics["Query Layer"]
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

## Layer Responsibilities

| Layer | Responsibility | Output |
| --- | --- | --- |
| Raw Data | Preserve original downloaded files without modification. | Immutable source files in `data/raw/` |
| Data Validation | Check schemas, required columns, data types, row counts, duplicates, missingness, and key integrity. | Validation reports and test results |
| Data Cleaning | Produce reproducible cleaned tables while keeping raw files unchanged. | Cleaned tabular files in `data/processed/` |
| Feature Engineering | Create documented analytical fields only after source availability is verified. | Feature tables or feature views |
| SQLite Warehouse | Store cleaned, query-ready tables with documented relationships. | `database/fifa_world_cup.db` |
| Query Layer | Provide cached, parameterized dashboard queries. | `dashboard/data_access.py` |
| Visualization Layer | Convert analytical outputs into chart-ready and table-ready structures. | `dashboard/charts.py` |
| Streamlit Dashboard | Deliver the interactive user-facing analytics experience. | `app.py` and `dashboard/pages/` |

## Design Principles

- Raw data is never edited.
- Every transformation should be reproducible.
- Every metric should trace back to verified source columns.
- SQLite is the platform's analytical storage layer, not a replacement for raw data.
- The Streamlit dashboard should call the analytics layer rather than embedding business logic directly in UI code.
- Tests should cover validation rules, transformation behavior, database constraints, and core analytics queries.
