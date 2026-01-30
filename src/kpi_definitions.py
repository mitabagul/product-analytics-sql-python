"""
Purpose:
Central place to define KPI names and their meanings.
Keeping KPI definitions explicit avoids inconsistent metric logic.
"""

KPI_DEFINITIONS = {
    "total_orders": "Count of unique orders",
    "total_revenue": "Sum of order amounts",
    "aov": "Average order value (total_revenue / total_orders)",
    "active_customers": "Count of unique customers placing orders",
}
