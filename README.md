# Blinkit – Quick-Commerce Delivery SLA Diagnostic

## Project Overview

This project analyses a synthetic quick-commerce delivery dataset covering Mumbai and Bengaluru from 2 November to 29 November 2026.

The objective is to diagnose performance against the 10-minute delivery promise, identify major bottlenecks and recommend evidence-based operational improvements.

**Important:** The dataset is synthetic and does not represent actual Blinkit operational performance.

---

# A. Data Preparation and KPI Definition

## A1. Data Cleaning and Reconciliation

The raw dataset contained 20,702 rows. Data cleaning involved removing duplicate records, excluding test records and enriching orders with city and cluster information from the dark-store dataset.

| Metric | Count |
|---|---:|
| Raw rows | 20,702 |
| Duplicates removed | 240 |
| Test records removed | 30 |
| Clean rows | 20,432 |
| Cancelled orders | 660 |
| Delivered orders | 19,772 |

The cleaned dataset was saved as `orders_clean.csv`.

## A2. KPI Definition

**KPI: 10-Minute Delivery SLA Compliance**

Definition: Percentage of delivered orders completed within 10 minutes.

Formula:

SLA Compliance = (On-time delivered orders / Total delivered orders) × 100

An order is considered on time when delivery time is less than or equal to 10 minutes.

- Delivered orders: 19,772
- On-time orders: 16,659
- Overall SLA compliance: 84.2555%
- Target: 90% in every city

Cancelled orders are excluded from the SLA denominator.

## A3. Overall, City and Weekly Performance

### Overall performance

| Metric | Result |
|---|---:|
| Delivered orders | 19,772 |
| On-time orders | 16,659 |
| SLA compliance | 84.2555% |

### City performance

| City | Delivered | On-time | SLA compliance |
|---|---:|---:|---:|
| Bengaluru | 9,825 | 8,343 | 84.9160% |
| Mumbai | 9,947 | 8,316 | 83.6031% |

Neither city meets the 90% SLA target. Bengaluru performs slightly better than Mumbai.

### Weekly performance

| Week | Delivered | On-time | SLA compliance |
|---|---:|---:|---:|
| Week 1 | 4,936 | 4,270 | 86.5073% |
| Week 2 | 4,960 | 4,242 | 85.5242% |
| Week 3 | 4,935 | 4,132 | 83.7285% |
| Week 4 | 4,941 | 4,015 | 81.2589% |

SLA compliance declined by 5.2484 percentage points from Week 1 to Week 4.

Weekly delivered and on-time totals reconcile with the overall totals.

## A4. Stakeholder Analysis

| Stakeholder | Interest | Influence | Engagement |
|---|---|---|---|
| Regional Operations Director | High | High | Manage Closely |
| City Operations Heads | High | High | Manage Closely |
| Dark-Store Managers | High | Medium | Keep Informed |
| Finance Team | Medium | Medium | Keep Satisfied |
| Data Team | High | Medium | Keep Informed |

**Business question:** How can we improve 10-minute delivery SLA performance?

**Stakeholder need:** The Regional Operations Director needs to identify and monitor SLA bottlenecks weekly so that improvement actions can be prioritised.

**Proposed solution:** A dashboard showing overall, city-wise, weekly, day-part, cluster and product-category SLA performance.

---

# B. Bottleneck Analysis

## B1. Day-Part Analysis

Day-parts were defined as:

- Morning: 07:00–10:59
- Midday: 11:00–14:59
- Afternoon: 15:00–18:59
- Evening: 19:00–21:59
- Night: 22:00–23:59

| Day-part | Delivered | Late orders | SLA compliance |
|---|---:|---:|---:|
| Morning | 3,509 | 274 | 92.1915% |
| Midday | 3,253 | 240 | 92.6222% |
| Afternoon | 3,739 | 268 | 92.8323% |
| Evening | 7,387 | 2,197 | 70.2586% |
| Night | 1,884 | 134 | 92.8875% |

Evening is the weakest day-part, with 70.2586% SLA compliance and 2,197 late orders. Every other day-part has compliance above 92%.

This makes Evening the strongest observed time-based bottleneck.

## B2. Cluster Analysis

| City | Cluster | Delivered | Late orders | Late rate | SLA compliance |
|---|---|---:|---:|---:|---:|
| Bengaluru | Whitefield | 2,478 | 633 | 25.5448% | 74.4552% |
| Bengaluru | Koramangala | 2,473 | 289 | 11.6862% | 88.3138% |
| Bengaluru | Indiranagar | 2,399 | 276 | 11.5048% | 88.4952% |
| Bengaluru | HSR Layout | 2,475 | 284 | 11.4747% | 88.5253% |
| Mumbai | Lower Parel | 2,534 | 420 | 16.5746% | 83.4254% |
| Mumbai | Andheri West | 2,466 | 404 | 16.3828% | 83.6172% |
| Mumbai | Powai | 2,460 | 402 | 16.3415% | 83.6585% |
| Mumbai | Bandra | 2,487 | 405 | 16.2847% | 83.7153% |

Bengaluru's Whitefield cluster is a clear bottleneck. Its late rate is 25.5448%, compared with 11.6862% in the next-worst Bengaluru cluster, Koramangala.

Mumbai's cluster late rates are closely grouped, ranging from 16.2847% to 16.5746%. No strong individual Mumbai cluster outlier is evident.

## B3. Product Category Analysis

### Overall category performance

| Category | Delivered | On-time | SLA compliance |
|---|---:|---:|---:|
| Fruits & Vegetables | 3,874 | 3,102 | 80.0723% |
| Ice Cream & Frozen | 2,387 | 1,983 | 83.0750% |
| Personal Care & Household | 1,877 | 1,592 | 84.8162% |
| Grocery & Staples | 5,429 | 4,645 | 85.5590% |
| Dairy & Bakery | 2,912 | 2,503 | 85.9547% |
| Snacks & Beverages | 3,293 | 2,834 | 86.0613% |

Fruits & Vegetables has the lowest overall SLA compliance, followed by Ice Cream & Frozen.

### Evening versus other hours

| Category | City | Period | Delivered | On-time | SLA compliance |
|---|---|---|---:|---:|---:|
| Fruits & Vegetables | Bengaluru | Evening | 592 | 414 | 69.9324% |
| Fruits & Vegetables | Bengaluru | Other hours | 1,314 | 1,225 | 93.2268% |
| Fruits & Vegetables | Mumbai | Evening | 637 | 340 | 53.3752% |
| Fruits & Vegetables | Mumbai | Other hours | 1,331 | 1,123 | 84.3727% |
| Ice Cream & Frozen | Bengaluru | Evening | 585 | 416 | 71.1111% |
| Ice Cream & Frozen | Bengaluru | Other hours | 591 | 547 | 92.5550% |
| Ice Cream & Frozen | Mumbai | Evening | 601 | 442 | 73.5441% |
| Ice Cream & Frozen | Mumbai | Other hours | 610 | 578 | 94.7541% |

Both categories show substantially weaker performance during Evening hours in both cities.

The category weakness is therefore strongly concentrated in Evening rather than remaining consistent throughout the day.

## B4. Top Three Bottleneck Patterns

Excess late orders are calculated relative to the overall late-delivery rate.

| Rank | Pattern | Orders | Late orders | SLA compliance | Excess late orders |
|---|---|---:|---:|---:|---:|
| 1 | Evening | 7,387 | 2,197 | 70.2586% | 1,033.9547 |
| 2 | Bengaluru – Whitefield | 2,478 | 633 | 74.4552% | 242.8516 |
| 3 | Mumbai – Fruits & Vegetables | 1,968 | 505 | 74.3394% | 195.1485 |

### Interpretation and hypotheses

1. **Evening:** The largest bottleneck, with 7,387 orders and 70.2586% compliance.

   Hypothesis: Higher evening order concentration or workload may contribute to delays. Staffing and workload measurements are unavailable.

2. **Bengaluru – Whitefield:** Compliance is 74.4552%.

   Hypothesis: Local delivery conditions or store-level operational constraints may contribute. These factors are not directly measured.

3. **Mumbai – Fruits & Vegetables:** Compliance is 74.3394%.

   Hypothesis: Product handling or preparation requirements may contribute. The dataset does not measure these processes.

Excess late orders are a benchmark-based calculation, not a directly observed count of additional delayed orders.

## B5. Statistical Confidence Intervals

A 95% confidence interval was calculated for the difference in average delivery time between each bottleneck segment and its comparison group.

| Comparison | Segment n | Comparison n | Mean gap (min) | CI lower | CI upper | Includes zero |
|---|---:|---:|---:|---:|---:|---|
| Evening vs other day-parts | 7,387 | 12,385 | 2.0768 | 2.0007 | 2.1529 | No |
| Whitefield vs other clusters | 2,478 | 17,294 | 1.3415 | 1.2332 | 1.4499 | No |
| Mumbai Fruits & Vegetables vs other Mumbai categories | 1,968 | 7,979 | 1.3263 | 1.2013 | 1.4512 | No |
| Ice Cream & Frozen vs Grocery & Staples – All hours | 2,387 | 5,429 | 0.2296 | 0.0984 | 0.3609 | No |
| Ice Cream & Frozen vs Grocery & Staples – Outside Evening | 1,201 | 3,441 | -0.1105 | -0.2451 | 0.0241 | Yes |

The confidence intervals for Evening, Whitefield and Mumbai Fruits & Vegetables exclude zero, indicating significantly higher average delivery times than their comparison groups.

Ice Cream & Frozen also has a higher average delivery time than Grocery & Staples across all hours. Outside Evening, however, its confidence interval includes zero.

These intervals compare mean delivery times, not SLA compliance percentages.

---

# C. Dashboard Specification

The dashboard specification is documented in `dashboard_spec.md`.

## C1. Dashboard Worksheets

Five worksheets are proposed:

1. Overall SLA KPI
2. Weekly SLA Trend
3. Day-Part SLA
4. Cluster SLA
5. Category SLA

Each worksheet includes its business question, chart type, dimensions, measures and filters.

## C2. Filters, Parameters and Annotations

- City filter across all five worksheets.
- Top-N Clusters parameter: current value 5, minimum 3, maximum 8.
- Cluster ranking based on excess late orders.

Key annotations:

- Evening SLA: 70.2586%.
- Bengaluru–Whitefield SLA: 74.4552%.
- Week 1 SLA: 86.5073%.
- Week 4 SLA: 81.2589%.
- Week 1 to Week 4 decline: 5.2484 percentage points.

## C3. Dashboard Layout and Refresh

Proposed dashboard canvas: 1200 × 768 pixels.

The layout includes a header and city filter, overall KPI and target, weekly trend, day-part and cluster charts, and category analysis.

A daily refresh is appropriate for this historical dataset. Real-time infrastructure would add unnecessary processing and maintenance costs for this analysis.

---

# D. AI-Assisted Analysis and Reproducibility

## D1. AI Prompt Design

The prompt in `ai_prompt.txt` asks AI to profile and audit the synthetic delivery dataset, identify data-quality issues, calculate reliable SLA metrics and provide evidence-based findings.

It specifies available columns, the 10-minute SLA definition, constraints against inventing missing information and the required output format.

## D2. AI Claim Audit

Eight claims were checked against actual dataset evidence.

| Claim | Correction | Error type |
|---|---|---|
| Raw file contains 20,702 orders | 20,702 is the raw row count. The clean dataset contains 20,432 rows. | Data quality / misleading count |
| Mumbai has 3,380 delivered orders | Mumbai has 9,947 delivered orders. | Incorrect calculation |
| Customer satisfaction is 4.2/5 | Cannot be calculated because no satisfaction column exists. | Unsupported metric |
| Average delivery of 7.7 minutes means almost every order meets the promise | Only 84.2555% of delivered orders meet the SLA. | Incorrect interpretation |
| Fastest delivery was 1.0 minute | Minimum recorded delivery time is 2.6 minutes. | Incorrect figure |
| Weekly compliance fell by 12 points | It declined by 5.2484 percentage points. | Incorrect calculation |
| Late deliveries were caused by rider shortages | Rider and staffing information is unavailable. | Unsupported causal claim |
| Delays are skyrocketing everywhere and the worst cluster should close | Whitefield is an outlier, while Mumbai cluster results are closely grouped. Closure is unsupported. | Overgeneralisation / unsupported recommendation |

The detailed audit and evidence are saved in `d2_ai_audit.csv`.

## D3. Reproducible Pipeline

`pipeline.py` contains three functions:

- `clean(raw, stores)`: removes duplicates and test records and enriches orders with store information.
- `check(raw, cleaned)`: prints reconciliation figures.
- `summarize(cleaned)`: prints overall, city and cluster SLA summaries.

The pipeline was executed successfully.

Verified output:

- Raw rows: 20,702
- Duplicates removed: 240
- Clean rows: 20,432
- Delivered orders: 19,772
- On-time orders: 16,659
- Overall compliance: 84.2555%

The course-provided SQLite example was also executed unchanged and returned 20,432 rows.

---

# E. Communication, Extension and Engineering Quality

## E1. Decision Memo

Decision required: Approve focused operational reviews of Evening performance, Bengaluru–Whitefield and Mumbai Fruits & Vegetables.

What we found: Overall compliance is 84.2555%, below the 90% target.

Evidence: The three leading bottleneck patterns are Evening (70.2586%), Bengaluru–Whitefield (74.4552%) and Mumbai Fruits & Vegetables (74.3394%).

Recommendations:

- Review Evening order flow and dispatch processes. Owner: City Operations Heads. Due: 4 January 2027.
- Investigate Bengaluru–Whitefield conditions. Owner: Bengaluru City Operations Head. Due: 4 January 2027.
- Examine Mumbai Fruits & Vegetables processes. Owner: Mumbai City Operations Head. Due: 6 January 2027.
- Monitor weekly SLA performance. Owner: Data Team. Due: 8 January 2027.

Next steps: Review operational records, identify measurable causes, assign corrective actions and monitor weekly results.

Limitations: The dataset is synthetic and lacks rider, staffing, traffic and preparation-time fields. Causes remain unknown; hypotheses require operational validation.

The full memo is available in `E1_decision_memo.md`.

## E2. Manager Explainer

Overall SLA compliance of 84.2555% means approximately 84 out of every 100 delivered orders met the 10-minute promise.

An average delivery time of 7.6798 minutes does not mean every order was on time. Some orders exceeded 10 minutes.

The 95% confidence interval for the Evening versus other day-parts mean delivery-time difference is 2.0007 to 2.1529 minutes. Since zero is excluded, this provides evidence of a difference in average delivery time.

The full explainer is available in `E2_manager_explainer.md`.

## E3. Technical Extension – Weekly Evening Analysis

| Week | Total delivered | Evening orders | Evening share | Evening SLA | Other-hours SLA |
|---|---:|---:|---:|---:|---:|
| Week 1 | 4,936 | 1,732 | 35.0891% | 75.8083% | 92.2909% |
| Week 2 | 4,960 | 1,786 | 36.0081% | 72.1725% | 93.0372% |
| Week 3 | 4,935 | 1,863 | 37.7508% | 69.0284% | 92.6432% |
| Week 4 | 4,941 | 2,006 | 40.5991% | 64.9053% | 92.4361% |

Evening order share increased by 5.5100 percentage points from Week 1 to Week 4.

Evening SLA compliance declined by 10.9030 percentage points, while Other Hours compliance remained relatively stable.

**Conclusion:** Both increasing Evening order share and worsening Evening SLA performance are associated with the overall weekly decline. This descriptive analysis does not establish causation.

Supporting output: `e3_weekly_evening_analysis.csv`.

## E4. AI Usage Log

AI assistance was used for Python, SQL, data interpretation, debugging and documentation.

Manual checks included row counts, duplicate removal, SLA calculations, city and cluster results, weekly trends, confidence intervals and pipeline outputs.

Incorrect calculations and unsupported claims were corrected. The dataset's limitations were documented.

The complete log is available in `docs/AI_LOG.md`.

## E5. Repository and Engineering Quality

The project includes:

- Original `make_data.py`, preserved unchanged.
- `clean.py` for data cleaning.
- `pipeline.py` for reproducible reconciliation and summaries.
- `analysis.py` for B1–B5 and E3 analysis.
- Five SQL query files.
- Dashboard specification.
- AI usage log.
- Decision memo, manager explainer and technical extension interpretation.
- Supporting CSV datasets and audit outputs.

The original `make_data.py` generates the synthetic raw orders and dark-store datasets. `clean.py` processes these files to create `orders_clean.csv`. Independently, `pipeline.py` reads the raw files and performs the cleaning steps again through its `clean(raw, stores)` function. It then checks reconciliation, produces SLA summaries and saves its cleaned output as `orders_clean.csv`. The `analysis.py` script reads the cleaned dataset for the detailed analysis.

The original course-provided SQLite code was preserved and executed unchanged.

All reported findings are based on executed Colab outputs. The analysis scripts use the cleaned dataset and project files.

---

# Project Folder Structure

```text
blinkit-capstone/
│
├── README.md
│
├── make_data.py
├── clean.py
├── pipeline.py
├── analysis.py
│
├── dark_stores.csv
├── orders_raw.csv
├── orders_clean.csv
│
├── ai_prompt.txt
├── d2_ai_audit.csv
├── e3_weekly_evening_analysis.csv
│
├── E1_decision_memo.md
├── E2_manager_explainer.md
├── E3_extension_interpretation.md
│
├── dashboard_spec.md
│
├── sql/
│   ├── overall_sla.sql
│   ├── city_sla.sql
│   ├── weekly_sla.sql
│   ├── daypart_sla.sql
│   └── cluster_sla.sql
│
└── docs/
    └── AI_LOG.md
```
