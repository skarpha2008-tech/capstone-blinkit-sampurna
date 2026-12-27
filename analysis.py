
import pandas as pd
import numpy as np

PROJECT_PATH = "/content/drive/MyDrive/Blinkit_Capstone"

orders = pd.read_csv(f"{PROJECT_PATH}/orders_clean.csv")
data = orders[orders["status"] == "delivered"].copy()

data["order_ts"] = pd.to_datetime(data["order_ts"])
data["hour"] = data["order_ts"].dt.hour
data["week"] = data["order_ts"].dt.strftime("%W").astype(int)
data["on_time"] = data["delivery_minutes"] <= 10

# B1: Day-part analysis
def day_part(hour):
    if 7 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 14:
        return "Midday"
    elif 15 <= hour <= 18:
        return "Afternoon"
    elif 19 <= hour <= 21:
        return "Evening"
    elif 22 <= hour <= 23:
        return "Night"
    return "Other"

data["day_part"] = data["hour"].apply(day_part)

print("\nB1: DAY-PART SLA")
print(data.groupby("day_part").agg(
    total_delivered=("order_id", "count"),
    on_time_orders=("on_time", "sum"),
    sla_compliance=("on_time", "mean")
).assign(
    sla_compliance=lambda x: x["sla_compliance"] * 100
).round(4))

# B2: Cluster analysis
print("\nB2: CLUSTER SLA")
print(data.groupby(["city", "cluster"]).agg(
    total_delivered=("order_id", "count"),
    on_time_orders=("on_time", "sum"),
    sla_compliance=("on_time", "mean")
).assign(
    sla_compliance=lambda x: x["sla_compliance"] * 100
).round(4))

# B3: Product category analysis
print("\nB3: CATEGORY SLA")
print(data.groupby("category").agg(
    total_delivered=("order_id", "count"),
    on_time_orders=("on_time", "sum"),
    sla_compliance=("on_time", "mean")
).assign(
    sla_compliance=lambda x: x["sla_compliance"] * 100
).round(4))

# B4: Top bottleneck patterns
overall_late_rate = 1 - data["on_time"].mean()

segments = []

def add_segment(name, subset):
    total = len(subset)
    late = (~subset["on_time"]).sum()
    rate = late / total
    segments.append({
        "Pattern": name,
        "Orders": total,
        "Late orders": late,
        "SLA compliance": (1 - rate) * 100,
        "Excess late orders": late - total * overall_late_rate
    })

add_segment(
    "Evening",
    data[data["day_part"] == "Evening"]
)

add_segment(
    "Bengaluru - Whitefield",
    data[(data["city"] == "Bengaluru") &
         (data["cluster"] == "Whitefield")]
)

add_segment(
    "Mumbai - Fruits & Vegetables",
    data[(data["city"] == "Mumbai") &
         (data["category"] == "Fruits & Vegetables")]
)

print("\nB4: TOP BOTTLENECK PATTERNS")
print(pd.DataFrame(segments).round(4))

# B5: Confidence intervals for mean delivery-time differences
def compare_groups(name, group1, group2):
    n1, n2 = len(group1), len(group2)
    mean1 = group1["delivery_minutes"].mean()
    mean2 = group2["delivery_minutes"].mean()

    gap = mean1 - mean2
    se = np.sqrt(
        group1["delivery_minutes"].var(ddof=1) / n1 +
        group2["delivery_minutes"].var(ddof=1) / n2
    )

    lower = gap - 1.96 * se
    upper = gap + 1.96 * se

    return {
        "Comparison": name,
        "Segment n": n1,
        "Comparison n": n2,
        "Mean gap": gap,
        "CI lower": lower,
        "CI upper": upper,
        "Includes zero": lower <= 0 <= upper
    }

# Five B5 comparisons
comparisons = [
    compare_groups(
        "Evening vs other day-parts",
        data[data["day_part"] == "Evening"],
        data[data["day_part"] != "Evening"]
    ),
    compare_groups(
        "Whitefield vs other clusters",
        data[data["cluster"] == "Whitefield"],
        data[data["cluster"] != "Whitefield"]
    ),
    compare_groups(
        "Mumbai Fruits & Vegetables vs other Mumbai categories",
        data[(data["city"] == "Mumbai") &
             (data["category"] == "Fruits & Vegetables")],
        data[(data["city"] == "Mumbai") &
             (data["category"] != "Fruits & Vegetables")]
    ),
    compare_groups(
        "Ice Cream & Frozen vs Grocery & Staples (all hours)",
        data[data["category"] == "Ice Cream & Frozen"],
        data[data["category"] == "Grocery & Staples"]
    ),
    compare_groups(
        "Ice Cream & Frozen vs Grocery & Staples (outside Evening)",
        data[(data["category"] == "Ice Cream & Frozen") &
             (data["day_part"] != "Evening")],
        data[(data["category"] == "Grocery & Staples") &
             (data["day_part"] != "Evening")]
    )
]

print("\nB5: 95% CONFIDENCE INTERVALS")
print(pd.DataFrame(comparisons).round(4))

# E3: Weekly Evening analysis
print("\nE3: WEEKLY EVENING ANALYSIS")

for week_number in [44, 45, 46, 47]:
    weekly = data[data["week"] == week_number]
    evening = weekly[weekly["day_part"] == "Evening"]
    other = weekly[weekly["day_part"] != "Evening"]

    print({
        "Week": f"Week {week_number - 43}",
        "Total delivered": len(weekly),
        "Evening orders": len(evening),
        "Evening share (%)": round(len(evening) / len(weekly) * 100, 4),
        "Evening SLA (%)": round(evening["on_time"].mean() * 100, 4),
        "Other hours SLA (%)": round(other["on_time"].mean() * 100, 4)
    })

print("\nAnalysis completed successfully.")
