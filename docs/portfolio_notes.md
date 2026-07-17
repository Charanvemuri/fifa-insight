# Portfolio Notes

## Business Problem

FIFA Insight turns historical World Cup data into an interactive analytics product for exploring tournament, team, player, match, goal, and discipline trends.

## Technical Decisions

- Use a phased build process so each layer is validated before the next.
- Preserve raw data and create reproducible processed outputs.
- Use SQLite as a lightweight analytics warehouse suitable for a portfolio deployment.
- Keep business logic outside Streamlit pages in reusable modules.
- Use parameterized SQL for all dashboard filters and search.
- Exclude unsupported metrics rather than inventing them.
- Use a shared component layer for product-style KPI cards, page headers, footer, and table formatting.
- Use a semantic chart color palette so similar outcomes look consistent across pages.

## Challenges

- The public dataset does not include modern event metrics such as xG, assists, shots, passes, tackles, or minutes played.
- Discipline data in the dashboard is aggregated rather than raw event-level.
- Venue, attendance, and referee data are not present in the deployed warehouse.
- Historical football entities must be preserved rather than merged into modern identities.

## Validation Strategy

- Schema validation before cleaning.
- Missingness, duplicate, numeric, date, category, and relationship checks.
- Feature reconciliation across source and derived tables.
- SQLite primary-key, foreign-key, row-count, and index validation.
- Dashboard data-access tests and Streamlit page rendering tests.

## Tradeoffs

- The app ships with a committed SQLite database for simple deployment.
- Processed CSV artifacts are generated locally and documented, while the dashboard reads only SQLite.
- The MVP prioritizes trustworthy analytics and product polish over speculative advanced metrics.

## Future Improvements

- Add venue, referee, and attendance analysis if supported by a verified licensed source.
- Add stage-level card analytics from event-level booking data.
- Add ML only after defining leakage-safe targets.

## Portfolio Links

- GitHub repository: [https://github.com/Charanvemuri/fifa-insight](https://github.com/Charanvemuri/fifa-insight)
- Live demo: [https://fifa-insight.streamlit.app](https://fifa-insight.streamlit.app)
- Dashboard preview: `assets/dashboard_preview.png`

## Interview Talking Points

- Explain how unsupported metrics were excluded after schema audit.
- Walk through raw data preservation, validation, cleaning, feature engineering, and warehouse design.
- Discuss penalty shootout treatment and why shootout goals are excluded from match goals.
- Highlight parameterized SQL and Streamlit caching.
- Discuss how the project demonstrates data engineering, analytics engineering, testing, and product thinking.
- Use the About This Project page to walk through architecture, validation strategy, tradeoffs, and known limitations.
