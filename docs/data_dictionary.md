# Data Dictionary

## Overview

The Football Analytics Platform uses multiple related football datasets covering matches, clubs, players, leagues, and transfer-market activity.

The detailed structure and profiling of the underlying data is documented in the `data_profiling.ipynb` notebook.

This document provides a high-level reference to the main data entities used throughout the project.

---

## Transfers

The transfers data contains player movement between clubs and transfer-market information.

Key information includes:

- Player identifiers
- Player names
- Transfer seasons
- Transfer fees
- Buying clubs
- Selling clubs
- Player market values
- Player nationality
- Player age

This dataset is used extensively in the Market & Transfer analysis.

---

## Matches

The matches data contains match-level information used to analyze team performance and match outcomes.

Key information includes:

- Match identifiers
- Seasons
- Home teams
- Away teams
- Goals
- Match outcomes
- Match performance indicators

This dataset supports the Match, Club, and League analyses.

---

## Players

The players data contains information used to evaluate individual player performance and characteristics.

Key information includes:

- Player identifiers
- Player names
- Positions
- Nationalities
- Player attributes
- Performance-related information

This dataset supports the Player and Transfer analyses.

---

## Clubs / Teams

Club and team information is used to identify teams across matches, competitions, and transfer activity.

Club-level information supports the Club, League, Match, and Transfer analyses.

---

## Leagues / Competitions

League information is used to group teams and matches by competition and season.

This information supports league-level comparisons and competitive analysis.

---

## Detailed Data Profiling

For the complete data dictionary, table structures, sample records, data types, missing-value analysis, and data-quality observations, refer to:

[notebooks/data_profiling.ipynb
](/notebooks/data_profiling.ipynb)

The profiling notebook serves as the primary technical reference for the underlying dataset.