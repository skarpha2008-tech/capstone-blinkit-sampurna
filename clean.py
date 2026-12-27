
import pandas as pd

# Set project directory
PROJECT_PATH = "/content/drive/MyDrive/Blinkit_Capstone"

# Read original datasets
orders = pd.read_csv(f"{PROJECT_PATH}/orders_raw.csv")
stores = pd.read_csv(f"{PROJECT_PATH}/dark_stores.csv")

# Step 1: Count raw rows
raw_rows = len(orders)

# Step 2: Remove exact duplicate rows
orders = orders.drop_duplicates()
duplicates_removed = raw_rows - len(orders)

# Step 3: Remove test records
before_test_removal = len(orders)
orders = orders[orders["customer_id"] != "test_01"].copy()
test_records_removed = before_test_removal - len(orders)

# Step 4: Remove city spelling variations and merge store details
orders = orders.drop(columns=["city"])

orders = orders.merge(
    stores[["store_id", "city", "cluster"]],
    on="store_id",
    how="left"
)

# Step 5: Save cleaned dataset
orders.to_csv(f"{PROJECT_PATH}/orders_clean.csv", index=False)

# Step 6: Reconciliation table
clean_rows = len(orders)
cancelled = (orders["status"] == "cancelled").sum()
delivered = (orders["status"] == "delivered").sum()

reconciliation = pd.DataFrame({
    "Metric": [
        "Raw rows",
        "Duplicates removed",
        "Test records removed",
        "Clean rows",
        "Cancelled",
        "Delivered"
    ],
    "Count": [
        raw_rows,
        duplicates_removed,
        test_records_removed,
        clean_rows,
        cancelled,
        delivered
    ]
})

print("\nDATA RECONCILIATION")
print(reconciliation.to_string(index=False))

print("\nCleaned dataset saved successfully.")
