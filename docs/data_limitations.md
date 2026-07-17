# Data Limitations

This project intentionally uses only metrics supported by the confirmed Fjelstul World Cup Database schema.

## Unsupported Metrics

The current dataset does not support:

- assists
- expected goals / xG
- shots
- passing statistics
- tackles
- minutes played
- per-90 metrics
- player ratings
- distance covered
- touches

## Warehouse Limitations

The Phase 6 SQLite warehouse does not include:

- attendance
- venue fields
- referee fields
- raw booking-event rows

`discipline_events` is based on the Phase 5 `discipline_summary.csv` table and uses one player/team/tournament discipline record as its grain.

## Historical Coverage Notes

- Player appearances and substitutions are limited for early tournaments according to source availability.
- Booking/card data begins where cards exist in the historical record.
- Some player birth dates are missing or marked as unavailable in the source.

## Modeling Choice

The project avoids imputing unknown values. Missing values remain missing unless a metric is a count of absent source events, where zero is meaningful.
