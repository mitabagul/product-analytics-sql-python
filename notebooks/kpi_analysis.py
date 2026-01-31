import pandas as pd


def compute_kpis(df: pd.DataFrame) -> dict:
    """
    Compute core product analytics KPIs from an orders dataset.
    """
    total_orders = df["order_id"].nunique()
    total_revenue = df["amount"].fillna(0).sum()
    active_customers = df["customer_id"].nunique()
    aov = total_revenue / total_orders if total_orders else 0.0

    return {
        "total_orders": total_orders,
        "total_revenue": round(total_revenue, 2),
        "active_customers": active_customers,
        "aov": round(aov, 2),
    }


if __name__ == "__main__":
    df = pd.read_csv("data/orders.csv")
    kpis = compute_kpis(df)

    for k, v in kpis.items():
        print(f"{k}: {v}")
