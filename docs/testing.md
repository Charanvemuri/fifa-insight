# Testing

The project includes unit and integration tests for:

- data validation
- data cleaning
- feature engineering
- SQLite database creation and integrity
- dashboard data-access functions
- dashboard filtering and search behavior
- unsupported metric exclusion

## Run Tests

```bash
python -m pytest
```

## Coverage

```bash
python -m pytest --cov=dashboard --cov=src --cov-report=term-missing --cov-report=xml
```

## Lint And Formatting

```bash
python -m ruff check .
python -m ruff format --check .
```

## Current Validation Scope

The test suite checks that:

- raw files are not modified by the cleaning pipeline
- required columns are validated
- malformed values are logged
- feature-table reconciliations pass
- SQLite foreign keys resolve
- dashboard queries are parameterized
- all dashboard pages import and render through Streamlit's test harness
