```python
import os
import pandas as pd

# --------------------------------------------------
# PROJECT PATH
# --------------------------------------------------

PROJECT_PATH = "/content/drive/MyDrive/Blinkit_Capstone"

RAW_FILE = os.path.join(PROJECT_PATH, "orders_raw.csv")
STORE_FILE = os.path.join(PROJECT_PATH, "dark_stores.csv")
CLEAN_FILE = os.path.join(PROJECT_PATH, "orders_clean.csv")


# --------------------------------------------------
# 1. CLEAN DATA
# --------------------------------------------------

def clean(raw, stores):

    # Remove exact duplicate rows
    cleaned = raw.drop_duplicates().copy()

    # Remove test records
    cleaned = cleaned[cleaned["customer_id"] != "test_01"].copy()

    # Remove raw city column if present
    if "city" in cleaned.columns:
        cleaned = cleaned.drop(columns=["city"])

    # Add city and cluster from store master
    cleaned = cleaned.merge(
        stores[["store_id", "city", "cluster"]],
        on="store_id",
        how="left"
    )

    return cleaned


# --------------------------------------------------
# 2. DATA QUALITY AND RECONCILIATION CHECK
# --------------------------------------------------

def check(raw, cleaned):

    duplicates_removed = len(raw) - len(raw.drop_duplicates())

    test_records_removed = len(
        raw.drop_duplicates()
        .loc[lambda df: df["customer_id"] == "test_01"]
    )

    cancelled_orders = (cleaned["status"] == "cancelled").sum()
    delivered_orders = (cleaned["status"] == "delivered").sum()

    print("\nDATA RECONCILIATION")
    print("-" * 45)

    print(f"Raw rows: {len(raw)}")
    print(f"Duplicates removed: {duplicates_removed}")
    print(f"Test records removed: {test_records_removed}")
    print(f"Clean rows: {len(cleaned)}")
    print(f"Cancelled orders: {cancelled_orders}")
    print(f"Delivered orders: {delivered_orders}")

    print("\nCHECKS")
    print("-" * 45)

    print(
        "Missing city values:",
        cleaned["city"].isna().sum()
    )

    print(
        "Missing cluster values:",
        cleaned["cluster"].isna().sum()
    )

    print(
        "Reconciliation passed:",
        len(raw) - duplicates_removed - test_records_removed == len(cleaned)
    )


# --------------------------------------------------
# 3. SLA SUMMARY
# --------------------------------------------------

def summarize(cleaned):

    delivered = cleaned[
        cleaned["status"] == "delivered"
    ].copy()

    delivered["on_time"] = (
        delivered["delivery_minutes"] <= 10
    )

    print("\nOVERALL SLA")
    print("-" * 45)

    total = len(delivered)
    on_time = delivered["on_time"].sum()

    print(f"Total delivered: {total}")
    print(f"On-time orders: {on_time}")
    print(f"Late orders: {total - on_time}")
    print(f"SLA compliance: {on_time / total * 100:.4f}%")

    print("\nCITY-WISE SLA")
    print("-" * 45)

    city_summary = (
        delivered.groupby("city")
        .agg(
            total_delivered=("order_id", "count"),
            on_time_orders=("on_time", "sum")
        )
    )

    city_summary["sla_compliance"] = (
        city_summary["on_time_orders"]
        / city_summary["total_delivered"] * 100
    )

    print(city_summary.round(4))

    print("\nCLUSTER-WISE SLA")
    print("-" * 45)

    cluster_summary = (
        delivered.groupby(["city", "cluster"])
        .agg(
            total_delivered=("order_id", "count"),
            on_time_orders=("on_time", "sum")
        )
    )

    cluster_summary["late_orders"] = (
        cluster_summary["total_delivered"]
        - cluster_summary["on_time_orders"]
    )

    cluster_summary["sla_compliance"] = (
        cluster_summary["on_time_orders"]
        / cluster_summary["total_delivered"] * 100
    )

    print(cluster_summary.round(4))


# --------------------------------------------------
# 4. MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    raw = pd.read_csv(RAW_FILE)
    stores = pd.read_csv(STORE_FILE)

    cleaned = clean(raw, stores)

    check(raw, cleaned)

    summarize(cleaned)

    cleaned.to_csv(CLEAN_FILE, index=False)

    print("\nCleaned data saved successfully.")
    print(CLEAN_FILE)
```
