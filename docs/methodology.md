# Methodology

## 1. Analytical Approach

The project follows an end-to-end analytical workflow designed to transform a large football dataset into structured insights.

The analysis was organized into five analytical domains:

1. Club
2. League
3. Market & Transfer
4. Match
5. Player

Each domain contains a set of analytical questions designed to investigate a specific aspect of football performance or transfer-market activity.

---

## 2. Data Profiling

The dataset was initially profiled to understand its structure and identify potential data-quality issues.

The profiling process examined:

- Available tables
- Column names
- Data types
- Sample records
- Row counts
- Missing values
- Numerical distributions
- Categorical values
- Potential anomalies
- Relationships between data entities

The detailed profiling work is documented in the `data_profiling.ipynb` notebook.

---

## 3. Data Preparation

The data was prepared for analytical use by reviewing the structure and quality of the available records.

The preparation process included:

- Reviewing missing values
- Checking numerical fields
- Reviewing categorical fields
- Validating relevant relationships
- Identifying unusual observations
- Preparing the data for SQL-based analysis

---

## 4. Database Analysis

The football data was analyzed using SQLite.

SQL was used as the primary analytical layer for producing structured results from the underlying data.

The analysis uses techniques including:

- Aggregations
- GROUP BY
- CASE expressions
- Common Table Expressions
- Window functions
- JOIN operations
- Ranking
- Time-based comparisons
- Conditional calculations

The SQL scripts are organized by analytical domain.

---

## 5. Analytical Results

Each analytical question produces a structured result that can be used independently for further analysis and visualization.

The results are stored as CSV files and organized according to their respective analytical domains.

This separation allows the analytical calculations to remain independent from the visualization layer.

---

## 6. Python Visualization

Python was used to transform the analytical results into visual representations.

Pandas was used for data loading and preparation, while Matplotlib was used for visualization.

Charts were selected according to the analytical question rather than applying a single visualization type to every result.

Examples include:

- Horizontal bar charts
- Vertical bar charts
- Line charts
- Comparative charts
- Distribution charts
- Diverging charts

The objective was to make each visualization communicate the underlying analytical result clearly.

---

## 7. Power BI Reporting

The final analytical results are consolidated into an interactive Power BI dashboard.

The dashboard serves as the reporting layer of the project and focuses on presenting the most important findings rather than reproducing every individual analytical output.

The dashboard is designed around:

- Clear visual hierarchy
- Interactive filtering
- Consistent formatting
- Comparative analysis
- Trend analysis
- Business-oriented storytelling

---

## 8. Analytical Considerations

Certain metrics require contextual interpretation.

For example, transfer-market metrics can be affected by differences in the number of recorded transfers between seasons.

Sparse seasons can produce unusually large percentage changes or unstable averages. These observations were reviewed during the analysis and appropriate filtering or interpretation was applied where necessary.

The analysis therefore focuses not only on calculating metrics, but also on evaluating whether those metrics provide a meaningful representation of the underlying data.