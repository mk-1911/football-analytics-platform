# Football Analytics Platform

## Project Overview

The Football Analytics Platform is an end-to-end data analytics project built to investigate football performance, competition dynamics, player impact, and transfer-market activity.

The project was developed from the perspective of an analyst tasked with transforming a large football dataset into actionable insights across multiple levels of the football ecosystem.

The analysis combines SQL, Python, data visualization, and Power BI to move from raw data to analytical results and finally to an interactive business intelligence dashboard.

---

## Business Objective

The objective of the project was to answer a structured set of analytical questions covering five major areas:

- Club performance
- League performance
- Match performance
- Player performance
- Transfer-market activity

The analysis focuses on identifying performance patterns, trends, differences between teams and players, competitive behavior, and relationships between transfer-market activity and sporting performance.

---

## Analytical Areas

### Club Analysis

The club-level analysis examines:

- Goals per game efficiency
- Home vs. away performance
- Performance consistency
- Reliance on top players
- Goal timing patterns
- Squad depth efficiency
- Performance improvement

### League Analysis

The league-level analysis examines:

- League standings
- Dominant teams by season
- Offensive performance
- Competitive balance index
- Comeback performance
- Toughest league seasons
- Home vs. away performance
- Momentum shifts

### Market & Transfer Analysis

The transfer-market analysis examines:

- Transfer fee growth over time
- Net transfer spending
- Transfer return on investment
- Top transfer spending seasons

### Match Analysis

The match-level analysis examines:

- Match intensity
- Close-match impact
- Goal timing
- Home vs. away performance
- Half-level consistency
- Comeback matches
- Defensive efficiency

### Player Analysis

The player-level analysis examines:

- Top players by goals
- Clutch player impact
- Player value by performance
- Positional impact
- Player consistency index
- Impact in tight matches
- Player durability index

---

## Technology Stack

| Technology | Purpose |
|---|---|
| **SQL** | Data querying and analytical calculations |
| **SQLite** | Database storage and analysis |
| **Python** | Data processing and visualization |
| **Pandas** | Data manipulation |
| **Matplotlib** | Data visualization |
| **Power BI** | Interactive dashboard development |
| **Git** | Version control |
| **GitHub** | Project documentation and portfolio presentation |

---

## Analytical Workflow

```text
Source Data
    ↓
Data Profiling
    ↓
Data Preparation
    ↓
SQLite Database
    ↓
SQL Analysis
    ↓
Analytical Results
    ↓
Python Visualization
    ↓
Power BI Dashboard
    ↓
Business Insights
```
---
## Repository Structure


The repository is organized into separate layers for analysis, visualization, documentation, and reporting.

```text
football-analytics-platform/
│
├── data/            # Dataset documentation
├── notebooks/       # Data profiling and exploration
├── scripts/         # SQL analysis and Python scripts
├── results/         # Analytical query outputs
├── visuals/         # Generated charts and visual assets
├── dashboard/       # Power BI dashboard documentation
├── docs/            # Project methodology and documentation
│
├── README.md
├── LICENSE
└── .gitignore 
```
---
## Data

The original source dataset is not included in the repository due to its size.

The repository instead contains the analytical workflow, SQL queries, analytical outputs, visualizations, documentation, and dashboard assets required to understand the project.

For more information about the data and its availability, see [data/README.md](data/README.md).

---
## Key Findings

The final findings from the analysis are presented through the Power BI dashboard and supporting visualizations.

The dashboard focuses on the most significant patterns identified across:

Club performance
League competitiveness
Player contribution
Match outcomes
Transfer-market activity

Detailed findings will be presented through the completed dashboard.

---
## Dashboard

The final Power BI dashboard consolidates the analytical results into an interactive reporting experience.

The dashboard is organized around the project's major analytical areas and allows users to explore performance and market trends through interactive filters and visualizations.

**The dashboard includes dedicated analysis for:**

- Club performance
- League performance
- Match performance
- Player performance
- Market and transfer activity

The completed dashboard is added to the dashboard/ directory.

---
## Limitations

The analysis is dependent on the completeness, accuracy, and consistency of the source dataset.

Transfer-market analysis in particular can be affected by uneven data coverage between seasons. Seasons with very small numbers of recorded transfers may produce unstable averages and were therefore treated carefully during analysis.

The results should therefore be interpreted as insights derived from the available dataset rather than a complete representation of the entire football ecosystem.

---
## Documentation

Additional project documentation is available in the [docs/](docs) directory:

* **[Methodology](docs/methodology.md)** — Analytical workflow and methodology
* **[Analytical Questions](docs/analytical_questions.md)** — Complete list of analytical questions
* **[Data Dictionary](docs/data_dictionary.md)** — Overview of the underlying data structure
---
## Author

**[Mohamed Khaled](https://www.linkedin.com/in/mohamed-khaled-888661341)**

Data Analyst | SQL | Python | Power BI | Data Visualization