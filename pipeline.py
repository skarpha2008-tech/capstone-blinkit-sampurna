
import pandas as pd

PROJECT_PATH = "/content/drive/MyDrive/Blinkit_Capstone"

def clean(raw, stores):
    orders = raw.drop_duplicates().copy()
    orders = orders[orders["customer_id"] != "test_01"].copy()
    orders = orders.drop(columns=["city"])
    orders = orders.merge(
        stores[["store_id", "city", "cluster"]],
        on="store_id",
        how="left"
    )
    return orders

def check(raw, cleaned):
    print("DATA RECONCILIATION")
    print("Raw rows:", len(raw))
    print("Duplicates removed:", len(raw) - len(raw.drop_duplicates()))
    print("Clean rows:", len(cleaned))
    print("Cancelled:", (cleaned["status"] == "cancelled").sum())
    print("Delivered:", (cleaned["status"] == "delivered").sum())

def summarize(cleaned):
    delivered = cleaned[cleaned["status"] == "delivered"].copy()
    delivered["on_time"] = delivered["delivery_minutes"] <= 10

    print("\nOVERALL SLA")
    print("Delivered:", len(delivered))
    print("On-time:", delivered["on_time"].sum())
    print("Compliance:", round(delivered["on_time"].mean() * 100, 4))

    print("\nCITY-WISE SLA")
    city_summary = delivered.groupby("city").agg(
        total_delivered=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )
    city_summary["sla_compliance"] = (
        city_summary["on_time_orders"] /
        city_summary["total_delivered"] * 100
    )
    print(city_summary.round(4))

    print("\nCLUSTER SLA")
    cluster_summary = delivered.groupby(["city", "cluster"]).agg(
        total_delivered=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )
    cluster_summary["sla_compliance"] = (
        cluster_summary["on_time_orders"] /
        cluster_summary["total_delivered"] * 100
    )
    print(cluster_summary.round(4))

if __name__ == "__main__":
    raw = pd.read_csv(f"{PROJECT_PATH}/orders_raw.csv")
    stores = pd.read_csv(f"{PROJECT_PATH}/dark_stores.csv")

    cleaned = clean(raw, stores)
    check(raw, cleaned)
    summarize(cleaned)

    cleaned.to_csv(f"{PROJECT_PATH}/orders_clean.csv", index=False)
