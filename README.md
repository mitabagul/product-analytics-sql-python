# Product Analytics (SQL + Python)

## Problem Statement
This project demonstrates an end-to-end product analytics workflow using SQL and Python. The focus is on defining clear KPIs, computing metrics reliably, validating results, and translating insights into actionable recommendations.

## Key Metrics (KPIs)
- **Total Orders** — count of unique orders
- **Total Revenue** — sum of order amounts
- **Average Order Value (AOV)** — revenue per order
- **Active Customers** — unique customers placing orders

## Repository Structure
- `sql/` — SQL queries used to compute KPIs
- `notebooks/` — Python notebooks for analysis and validation
- `src/` — reusable metric definitions and helper logic
- `data/` — datasets used for analysis
- `reports/` — summaries, insights, and screenshots

## Workflow
1. Define KPIs explicitly to avoid ambiguity
2. Compute metrics using SQL
3. Validate and explore results using Python
4. Summarize insights and recommendations

## How to Run
Instructions will be added as the analysis evolves.

## Trade-offs & Assumptions
- Prioritizes metric clarity and reproducibility over complexity
- Uses simplified datasets for demonstration purposes

## Example Output
Running the Python KPI script computes metrics from `data/orders.csv`, such as total orders, revenue, AOV, and active customers.

To run:
- `python3 notebooks/kpi_analysis.py`

