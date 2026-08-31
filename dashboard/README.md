# Football Analytics Platform

### Turning 1.7M+ football records into actionable insights across clubs, leagues, matches, transfers, and players.

![Football Analytics Platform](visuals/Dashboard/executive_overview.png)

**Tools:** SQL · Python · Pandas · SQLite · Power BI

---
## Project Overview

The Football Analytics Platform is an end-to-end data analytics project designed to transform a large football dataset into decision-oriented insights across team performance, league competitiveness, match dynamics, player performance, and the transfer market.

The project combines Python for data cleaning and exploratory analysis, SQLite for structured data storage, SQL for analytical querying, and Power BI for interactive visualization.

The final product is a six-page Power BI dashboard covering:

- Executive Overview
- Club Performance
- League Intelligence
- Transfer Market
- Match Intelligence
- Player Intelligence
---

## Objectives

The project was designed to answer questions such as:

- Which clubs consistently perform at the highest level?
- How does competitive balance change across seasons?
- Which teams perform better at home than away?
- Which matches produce the highest levels of intensity?
- When do teams score most frequently?
- How has transfer spending evolved over time?
- Which players provide the strongest return relative to market value?
- Which players perform best in clutch situations?
- Which positions contribute most to goal involvement?
- Which players combine productivity with consistency and availability?
---
## Dataset

The project uses a large football dataset containing more than 1.7 million records across multiple relational tables.

The main entities include:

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

The data was transformed and structured into a SQLite database before being used for analytical querying and visualization.

> Raw source data is not included in this repository where repository size makes doing so impractical.

---
## Data Pipeline

The project follows an end-to-end analytics workflow:

```
Raw Data
   ↓
Data Cleaning
   ↓
Exploratory Data Analysis
   ↓
SQLite Database
   ↓
SQL Analysis
   ↓
Analytical Result Tables
   ↓
Power BI Data Model
   ↓
Interactive Dashboard
```
---
### 1. Data Cleaning

Python and Pandas were used to:

- Inspect data quality
- Handle missing values
- Identify duplicate records
- Standardize data types
- Prepare tables for database storage
- Validate key relationships

### 2. Database Construction

The cleaned datasets were organized into a relational SQLite database containing player, club, match, event, appearance, transfer, and valuation data.

### 3. SQL Analysis

SQL was used to create analytical datasets through:

- Joins
- CTEs
- Aggregations
- Conditional logic
- Statistical calculations
- Performance normalization
- Ranking and filtering

### 4. Visualization

Power BI was used to transform the analytical outputs into an interactive six-page dashboard.

---

## Database Structure

The project uses SQLite as the analytical database.

Core tables include:

| Table | Description |
|---|---|
| `players` | Player information |
| `clubs` | Club information |
| `competitions` | Competition information |
| `games` | Match-level information |
| `appearances` | Player match appearances and performance |
| `game_events` | Match events such as goals |
| `game_lineups` | Match lineup information |
| `club_games` | Club-level match participation |
| `transfers` | Player transfer activity |
| `player_valuations` | Historical player market valuations |

The SQL analysis layer builds higher-level datasets from these underlying tables.

---
## Dashboard

The final Power BI dashboard contains six analytical pages.

### 1. Executive Overview

Provides a high-level summary of overall football performance and key trends.

![Executive Overview](visuals/Dashboard/executive_overview.png)

### 2. Club Performance

Examines club-level performance, offensive efficiency, winning performance, home/away differences, and performance trends.

![Club Performance](visuals/Dashboard/club_performance.png)

### 3. League Intelligence

Explores competitive balance, standings, league-level trends, and differences in competitive performance across seasons.

![League Intelligence](visuals/Dashboard/league_intelligence.png)

### 4. Transfer Market

Analyzes transfer spending, market inflation, player investment returns, and transfer spending trends.

![Transfer Market](visuals//Dashboard/transfer_market.png)

### 5. Match Intelligence

Examines match intensity, home/away performance, goal timing, close-match contribution, and defensive patterns.

![Match Intelligence](visuals/Dashboard/match_intelligence.png)

### 6. Player Intelligence

Analyzes player contribution efficiency, clutch performance, positional impact, consistency, player value, and durability.

![Player Intelligence](visuals/Dashboard/player_intelligence.png)

---
## Key Metrics

The project uses several custom analytical metrics to normalize and compare football performance.

| Metric | Definition |
|---|---|
| Contributions per 90 | `(Goals + Assists) × 90 / Minutes Played` |
| Clutch Goals per 90 | `Goals after 75th minute × 90 / Minutes Played` |
| Contribution per €M | `Total Contributions / Average Market Value (€M)` |
| HAPI | `(Average Home Points − Average Away Points) / (Average Home Points + Average Away Points)` |
| Contribution Consistency Index | `Average Contribution per 90 / Standard Deviation of Contribution per 90` |
| Durability Index | `Contribution per 90 × (Player Minutes / Maximum Player Minutes)` |
| Average Concession Minute | Average match minute at which goals were conceded |

---
## Analytical Areas

### Club Intelligence

The club analysis focuses on:

- Seasonal winning performance
- Offensive efficiency
- Comeback performance
- Home vs away performance
- Performance progression
- Club dominance across seasons

### League Intelligence

The league analysis focuses on:

- League standings
- Competitive balance
- Performance concentration
- Seasonal competitiveness
- Historical league patterns

### Match Intelligence

The match analysis focuses on:

- Match intensity
- Goal timing
- Home vs away performance
- Close-match impact
- Comeback matches
- Goal concession timing

### Transfer Market Intelligence

The transfer analysis focuses on:

- Transfer spending
- Net transfer spending
- Market inflation
- Player investment returns
- Transfer spending trends

### Player Intelligence

The player analysis focuses on:

- Goal contribution per 90
- Clutch performance
- Contribution relative to market value
- Positional goal involvement
- Performance consistency
- Close-match contribution
- Durability
---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data cleaning and exploratory analysis |
| Pandas | Data manipulation |
| Matplotlib | Exploratory visualization |
| SQLite | Relational data storage and analysis |
| SQL | Analytical querying and metric development |
| Power BI | Data modeling and interactive dashboard |
| Git / GitHub | Version control and project documentation |

---
## Repository Structure

```text
football-analytics-platform/
│
├── dashboard/       # Power BI dashboard
├── data/            # Dataset documentation
├── notebooks/       # Data profiling
├── src/             # Python Scripts
├── sql/             # Analytical SQL queries
├── results/         # SQL output datasets
├── visuals/         # Dashboard screenshots
└── README.md        # Project documentation
```
---

## Reproducing the Project

1. Obtain the source football dataset.
2. Run the data cleaning scripts.
3. Build the SQLite database.
4. Execute the SQL analysis queries.
5. Export the analytical result datasets.
6. Load the result datasets into Power BI.
7. Open the Power BI dashboard to explore the final analysis.

The SQL queries and Python scripts are included in the repository to document the analytical workflow.

---
## Limitations

Several analytical limitations should be considered when interpreting the results:

- Rate-based player metrics can be distorted by very small sample sizes, so minimum playing-time thresholds are applied where appropriate.
- Player market value represents recorded valuation data rather than the actual economic value of a player.
- Transfer ROI does not capture wages, contract length, agent fees, bonuses, or other financial costs.
- Historical football data may contain differences in coverage across competitions and seasons.
- Custom metrics such as HAPI, Contribution Consistency Index, and Durability Index are analytical constructs developed specifically for this project and should be interpreted according to their stated definitions.

---
## What I Learned

This project strengthened my ability to work across the full analytics workflow rather than focusing only on visualization.

Key lessons included:

- Designing analytical questions before building visuals
- Working with large relational datasets
- Writing reusable SQL queries using CTEs and aggregations
- Normalizing performance metrics for fair comparison
- Building analytical datasets specifically for visualization
- Designing Power BI pages around a clear analytical narrative
- Recognizing the limitations of rate-based metrics and small samples
- Validating dashboard outputs against the underlying SQL calculations
- Balancing analytical depth with dashboard usability

---

## Author

**Mohamed Khaled**

Data Analyst focused on SQL, Python, Power BI, data visualization, and business-oriented analytics.

[LinkedIn](https://www.linkedin.com/in/mohamed-khaled-888661341) · [GitHub](https://github.com/mk-1911)