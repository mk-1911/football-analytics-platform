# Data

The project uses a large football dataset containing information related to players, clubs, competitions, matches, appearances, events, transfers, lineups, and player valuations.

Due to dataset size and/or redistribution considerations, the raw source files are not included directly in this repository.

The cleaned data was transformed into a relational SQLite database for analysis.

## Main Data Entities

- Players
- Clubs
- Competitions
- Games
- Appearances
- Game Events
- Game Lineups
- Club Games
- Transfers
- Player Valuations
---



## Data Flow

```text
Source Dataset
      ↓
Data Profiling
      ↓
Data Preparation
      ↓
SQLite Database
      ↓
SQL Analysis
      ↓
CSV Analytical Results
      ↓
Python Visualizations
      ↓
Power BI Dashboard
```
---
## Why the Raw Dataset Is Not Included

The source dataset is substantially large and including it in the repository would unnecessarily increase repository size.

The project therefore focuses on the analytical workflow rather than distributing the complete source dataset.

The repository contains the SQL queries, analytical results, Python visualizations, documentation, and dashboard assets used to communicate the analysis.

## Reproducibility

Reproducing the complete analysis from the raw-data stage requires access to the original source dataset.

The analytical methodology and transformation process are documented through the SQL scripts, Python scripts, data profiling notebook, and supporting documentation included in this repository.

## Data Quality

The source data was profiled before analysis to identify missing values, unusual observations, and differences in data coverage.

Particular attention was given to transfer-market data because the number of recorded transfers varies between seasons.

### Source Database

[Original Football Database](https://www.kaggle.com/datasets/davidcariboo/player-scores)