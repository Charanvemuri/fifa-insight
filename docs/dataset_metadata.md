# Dataset Metadata

Recorded date: 2026-07-17

## Source

| Field | Value |
| --- | --- |
| Dataset | Fjelstul World Cup Database |
| Repository | https://github.com/jfjelstul/worldcup |
| Downloaded archive URL | https://github.com/jfjelstul/worldcup/archive/refs/heads/master.zip |
| Raw archive path | data/raw/fjelstul-worldcup-master.zip |
| Extracted raw directory | data/raw/worldcup-master/ |
| Archive commit hash from GitHub ZIP listing | 35a8667f518b07469182ae16d35574dd0e7a00fb |
| Archive SHA-256 | 37b3cb8138c801bbabf0c8ca9a6523a9ad3d8d584998d4b9d04c17f5b0fb7779 |
| Package version from DESCRIPTION | 1.2.0 |
| Package date from DESCRIPTION | 2023-07-19 |
| License from DESCRIPTION | CC-BY-SA 4.0 |
| Download date | 2026-07-17 |

## License Handling

The upstream package declares `CC-BY-SA 4.0`. Any redistribution or derived dataset should preserve attribution, indicate modifications, and respect share-alike obligations. Raw files were stored as downloaded and were not modified.

## Observed Coverage

The package `DESCRIPTION` file describes version `1.2.0`; the inspected `tournaments.csv` contains 30 tournaments with observed coverage through the 2022 FIFA Men's World Cup and the 2019 FIFA Women's World Cup.

## Acquired Files

| Area | Path / Count |
| --- | --- |
| CSV dataset tables inspected | 27 files in data/raw/worldcup-master/data-csv/ |
| Codebook CSV files | data/raw/worldcup-master/codebook/csv/datasets.csv and variables.csv |
| SQLite database | data/raw/worldcup-master/data-sqlite/worldcup.db |
| JSON export | data/raw/worldcup-master/data-json/worldcup.json |
| RData files | data/raw/worldcup-master/data/ |
| Provenance/raw-source files | data/raw/worldcup-master/data-raw/ |

## Inspection Boundary

The Phase 3 inspection reports the 27 published CSV dataset tables. Alternate exports such as JSON, SQLite, and RData were retained untouched for reproducibility but not separately profiled because they represent the same packaged database in different formats.
