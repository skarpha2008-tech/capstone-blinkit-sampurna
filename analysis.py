```python
import pandas as pd
import numpy as np

# --------------------------------------------------
# PROJECT PATH AND DATA
# --------------------------------------------------

PROJECT_PATH = "/content/drive/MyDrive/Blinkit_Capstone"

orders = pd.read_csv(f"{PROJECT_PATH}/orders_clean.csv")

data = orders[orders["status"] == "delivered"].copy()

data["order_ts"] = pd.to_datetime(data["order_ts"])
data["hour"] = data["order_ts"].dt.hour
data["week"] = data["order_ts"].dt.strftime("%W").astype(int)
data["on_time"] = data["delivery_minutes"] <= 10


# --------------------------------------------------
# B1: DAY-PART ANALYSIS
# --------------------------------------------------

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

day_order = [
    "Morning",
    "Midday",
    "Afternoon",
    "Evening",
    "Night",
    "Other"
]

print("\nB1: DAY-PART SLA")
print("-" * 60)

daypart_summary = (
    data.groupby("day_part")
    .agg(
        total_delivered=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )
)

daypart_summary["late_orders"] = (
    daypart_summary["total_delivered"]
    - daypart_summary["on_time_orders"]
)

daypart_summary["sla_compliance"] = (
    daypart_summary["on_time_orders"]
    / daypart_summary["total_delivered"] * 100
)

daypart_summary = daypart_summary.reindex(day_order).dropna()

print(daypart_summary.round(4))


# --------------------------------------------------
# B2: CLUSTER ANALYSIS WITH DENSE RANK
# --------------------------------------------------

print("\nB2: CLUSTER SLA AND RANKING")
print("-" * 60)

cluster_summary = (
    data.groupby(["city", "cluster"])
    .agg(
        total_delivered=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )
)

cluster_summary["late_orders"] = (
    cluster_summary["total_delivered"]
    - cluster_summary["on_time_orders"]
)

cluster_summary["late_rate"] = (
    cluster_summary["late_orders"]
    / cluster_summary["total_delivered"] * 100
)

cluster_summary["sla_compliance"] = (
    cluster_summary["on_time_orders"]
    / cluster_summary["total_delivered"] * 100
)

cluster_summary["worst_rank"] = (
    cluster_summary.groupby(level="city")["late_rate"]
    .rank(method="dense", ascending=False)
    .astype(int)
)

print(cluster_summary.round(4))


# --------------------------------------------------
# B3: CATEGORY ANALYSIS
# --------------------------------------------------

print("\nB3: CATEGORY SLA")
print("-" * 60)

category_summary = (
    data.groupby("category")
    .agg(
        total_delivered=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )
)

category_summary["late_orders"] = (
    category_summary["total_delivered"]
    - category_summary["on_time_orders"]
)

category_summary["sla_compliance"] = (
    category_summary["on_time_orders"]
    / category_summary["total_delivered"] * 100
)

category_summary = category_summary.sort_values(
    "sla_compliance"
)

print(category_summary.round(4))


# Identify the two weakest categories
weakest_categories = category_summary.head(2).index.tolist()

print("\nB3: TWO WEAKEST CATEGORIES BY CITY")
print("-" * 60)

weakest_city = (
    data[data["category"].isin(weakest_categories)]
    .groupby(["city", "category"])
    .agg(
        total_delivered=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )
)

weakest_city["sla_compliance"] = (
    weakest_city["on_time_orders"]
    / weakest_city["total_delivered"] * 100
)

print(weakest_city.round(4))


print("\nB3: TWO WEAKEST CATEGORIES - EVENING VS OTHER HOURS")
print("-" * 60)

data["period_group"] = np.where(
    data["day_part"] == "Evening",
    "Evening",
    "Other hours"
)

weakest_period = (
    data[data["category"].isin(weakest_categories)]
    .groupby(["category", "period_group"])
    .agg(
        total_delivered=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )
)

weakest_period["sla_compliance"] = (
    weakest_period["on_time_orders"]
    / weakest_period["total_delivered"] * 100
)

print(weakest_period.round(4))


# --------------------------------------------------
# B4: EXCESS LATE ORDERS FOR EVERY SEGMENT
# --------------------------------------------------

print("\nB4: EXCESS LATE ORDER ANALYSIS")
print("-" * 60)

overall_late_rate = (~data["on_time"]).mean()

print(f"Overall late rate: {overall_late_rate * 100:.4f}%")


def calculate_segments(df, group_columns, family_name):

    results = (
        df.groupby(group_columns)
        .agg(
            total_delivered=("order_id", "count"),
            late_orders=("on_time", lambda x: (~x).sum())
        )
        .reset_index()
    )

    results["late_rate"] = (
        results["late_orders"]
        / results["total_delivered"]
    )

    results["sla_compliance"] = (
        1 - results["late_rate"]
    ) * 100

    results["excess_late_orders"] = (
        results["late_orders"]
        - results["total_delivered"] * overall_late_rate
    )

    results["family"] = family_name

    return results


# Family 1: Every day-part
daypart_segments = calculate_segments(
    data,
    ["day_part"],
    "Day-part"
)

# Family 2: Every city-cluster
cluster_segments = calculate_segments(
    data,
    ["city", "cluster"],
    "City-cluster"
)

# Family 3: Every city-category combination
category_segments = calculate_segments(
    data,
    ["city", "category"],
    "City-category"
)


print("\nB4: ALL DAY-PART SEGMENTS")
print(daypart_segments.round(4).to_string(index=False))

print("\nB4: ALL CITY-CLUSTER SEGMENTS")
print(cluster_segments.round(4).to_string(index=False))

print("\nB4: ALL CITY-CATEGORY SEGMENTS")
print(category_segments.round(4).to_string(index=False))


# Select the highest excess late-order segment
# from each family.

top_daypart = daypart_segments.nlargest(
    1, "excess_late_orders"
)

top_cluster = cluster_segments.nlargest(
    1, "excess_late_orders"
)

top_category = category_segments.nlargest(
    1, "excess_late_orders"
)

top_segments = pd.concat(
    [top_daypart, top_cluster, top_category],
    ignore_index=True
)

print("\nB4: TOP THREE BOTTLENECK SEGMENTS")
print("-" * 60)

print(
    top_segments[
        [
            "family",
            "day_part",
            "city",
            "cluster",
            "category",
            "total_delivered",
            "late_orders",
            "sla_compliance",
            "excess_late_orders"
        ]
    ].round(4).to_string(index=False)
)


# --------------------------------------------------
# B5: CONFIDENCE INTERVALS
# --------------------------------------------------

def compare_groups(name, group1, group2):

    n1 = len(group1)
    n2 = len(group2)

    mean1 = group1["delivery_minutes"].mean()
    mean2 = group2["delivery_minutes"].mean()

    gap = mean1 - mean2

    se = np.sqrt(
        group1["delivery_minutes"].var(ddof=1) / n1
        + group2["delivery_minutes"].var(ddof=1) / n2
    )

    lower = gap - 1.96 * se
    upper = gap + 1.96 * se

    return {
        "Comparison": name,
        "Segment n": n1,
        "Comparison n": n2,
        "Segment mean": mean1,
        "Comparison mean": mean2,
        "Mean gap": gap,
        "CI lower": lower,
        "CI upper": upper,
        "Includes zero": lower <= 0 <= upper
    }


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
        data[
            (data["city"] == "Mumbai")
            & (data["category"] == "Fruits & Vegetables")
        ],
        data[
            (data["city"] == "Mumbai")
            & (data["category"] != "Fruits & Vegetables")
        ]
    ),

    compare_groups(
        "Ice Cream & Frozen vs Grocery & Staples (all hours)",
        data[data["category"] == "Ice Cream & Frozen"],
        data[data["category"] == "Grocery & Staples"]
    ),

    compare_groups(
        "Ice Cream & Frozen vs Grocery & Staples (outside Evening)",
        data[
            (data["category"] == "Ice Cream & Frozen")
            & (data["day_part"] != "Evening")
        ],
        data[
            (data["category"] == "Grocery & Staples")
            & (data["day_part"] != "Evening")
        ]
    )
]

print("\nB5: 95% CONFIDENCE INTERVALS")
print("-" * 60)

print(pd.DataFrame(comparisons).round(4).to_string(index=False))


# --------------------------------------------------
# E3: WEEKLY EVENING ANALYSIS
# --------------------------------------------------

print("\nE3: WEEKLY EVENING ANALYSIS")
print("-" * 60)

weekly_results = []

for week_number in [44, 45, 46, 47]:

    weekly = data[data["week"] == week_number]

    evening = weekly[
        weekly["day_part"] == "Evening"
    ]

    other = weekly[
        weekly["day_part"] != "Evening"
    ]

    weekly_results.append({
        "Week": f"Week {week_number - 43}",
        "Total delivered": len(weekly),
        "Evening orders": len(evening),
        "Evening share (%)": (
            len(evening) / len(weekly) * 100
        ),
        "Evening SLA (%)": (
            evening["on_time"].mean() * 100
        ),
        "Other hours SLA (%)": (
            other["on_time"].mean() * 100
        )
    })

weekly_results = pd.DataFrame(weekly_results)

print(weekly_results.round(4).to_string(index=False))


print("\nAnalysis completed successfully.")
```
