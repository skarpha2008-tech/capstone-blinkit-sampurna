# Blinkit – Quick-Commerce Delivery SLA Diagnostic

**Program:** Applied AI & Data Intelligence  
**Institution:** Vishlesan i-hub – IIT Patna  
**Batch:** WE-DA-EN-II-2608  
**Project:** Quick-Commerce Delivery SLA Diagnostic

## Project Overview

This project analyses a synthetic quick-commerce delivery dataset covering Mumbai and Bengaluru from 2 November to 29 November 2026.

The objective is to diagnose performance against the 10-minute delivery promise, identify major bottlenecks and recommend evidence-based operational improvements.

**Important:** The dataset is synthetic and does not represent actual Blinkit operational performance.

---

# A. Data Preparation and KPI Definition

## A1. Data Cleaning and Reconciliation

The raw dataset contained 20,702 rows. The cleaning process involved:

1. Removing exact duplicate records. Without this step, repeated orders could inflate order counts and distort SLA calculations.
2. Removing test records identified by `customer_id == "test_01"`. Without this step, test activity could affect operational performance metrics.
3. Removing the raw city field and enriching orders with city and cluster information from the dark-store dataset using `store_id`. Without this step, city and cluster analysis could be incomplete or inconsistent.

### Reconciliation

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

`SLA Compliance = (On-time delivered orders / Total delivered orders) × 100`

An order is on time when `delivery_minutes <= 10`.

| KPI measure | Result |
|---|---:|
| Delivered orders | 19,772 |
| Orders below 10 minutes | 16,486 |
| Orders exactly at 10 minutes | 173 |
| Orders above 10 minutes | 3,113 |
| On-time orders (10 minutes or less) | 16,659 |
| Overall SLA compliance | 84.2555% |
| Target | 90% |

Cancelled orders are excluded from the SLA denominator.

The distinction between `<10`, `=10` and `>10` matters because an order taking exactly 10 minutes is still on time under the stated SLA definition. The `<=10` condition includes both orders below and exactly at 10 minutes.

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

Weekly delivered and on-time totals reconcile with the overall totals. Overall, city and weekly results were checked against the corresponding pandas calculations.

## A4. Stakeholder Analysis

### Interest–Influence Grid

| Stakeholder | Interest | Influence | Quadrant | Engagement action |
|---|---|---|---|---|
| Regional Operations Director | High | High | Manage closely | Review performance and approve priorities |
| City Operations Heads | High | High | Manage closely | Own investigations and operational actions |
| Dark-Store Managers | High | Low | Keep informed | Share relevant cluster and store findings |
| Finance Team | Low | High | Keep satisfied | Provide cost and resource implications |
| Data Team | High | Low | Keep informed | Maintain metrics, analysis and dashboard |

The four grid quadrants are Manage Closely (high interest, high influence), Keep Satisfied (low interest, high influence), Keep Informed (high interest, low influence) and Monitor (low interest, low influence).

### Ask / Need / Build

- **Ask:** How can 10-minute delivery SLA performance be improved?
- **Need:** The Regional Operations Director needs to identify and monitor SLA bottlenecks weekly so that improvement actions can be prioritised.
- **Build:** A dashboard showing overall, city-wise, weekly, day-part, cluster and product-category SLA performance.

---

# B. Bottleneck Analysis

## B1. Day-Part Analysis

Day-parts were defined as:

- Morning: 07:00–10:59
- Midday: 11:00–14:59
- Afternoon: 15:00–18:59
- Evening: 19:00–21:59
- Night: 22:00–23:59

| Day-part | Delivered | On-time | Late orders | SLA compliance |
|---|---:|---:|---:|---:|
| Morning | 3,509 | 3,235 | 274 | 92.1915% |
| Midday | 3,253 | 3,013 | 240 | 92.6222% |
| Afternoon | 3,739 | 3,471 | 268 | 92.8323% |
| Evening | 7,387 | 5,190 | 2,197 | 70.2586% |
| Night | 1,884 | 1,750 | 134 | 92.8875% |

Evening is the weakest day-part, with 70.2586% SLA compliance and 2,197 late orders. Every other day-part has compliance above 92%.

This makes Evening the strongest observed time-based bottleneck.

## B2. Cluster Analysis and Ranking

Clusters were ranked within each city using `DENSE_RANK()` on late-delivery rate in descending order. Rank 1 represents the worst late-delivery rate in that city.

| City | Cluster | Delivered | Late orders | Late rate | SLA compliance | Worst rank |
|---|---|---:|---:|---:|---:|---:|
| Bengaluru | Whitefield | 2,478 | 633 | 25.5448% | 74.4552% | 1 |
| Bengaluru | Koramangala | 2,473 | 289 | 11.6862% | 88.3138% | 2 |
| Bengaluru | Indiranagar | 2,399 | 276 | 11.5048% | 88.4952% | 3 |
| Bengaluru | HSR Layout | 2,475 | 284 | 11.4747% | 88.5253% | 4 |
| Mumbai | Lower Parel | 2,534 | 420 | 16.5746% | 83.4254% | 1 |
| Mumbai | Andheri West | 2,466 | 404 | 16.3828% | 83.6172% | 2 |
| Mumbai | Powai | 2,460 | 402 | 16.3415% | 83.6585% | 3 |
| Mumbai | Bandra | 2,487 | 405 | 16.2847% | 83.7153% | 4 |

Bengaluru's Whitefield cluster is a clear bottleneck. Its late rate is 25.5448%, compared with 11.6862% in the next-worst Bengaluru cluster, Koramangala.

Mumbai's cluster late rates are closely grouped, ranging from 16.2847% to 16.5746%. No strong individual Mumbai cluster outlier is evident.

## B3. Product Category Analysis

### Overall category performance

| Category | Delivered | On-time | Late orders | SLA compliance |
|---|---:|---:|---:|---:|
| Fruits & Vegetables | 3,874 | 3,102 | 772 | 80.0723% |
| Ice Cream & Frozen | 2,387 | 1,983 | 404 | 83.0750% |
| Personal Care & Household | 1,877 | 1,592 | 285 | 84.8162% |
| Grocery & Staples | 5,429 | 4,645 | 784 | 85.5590% |
| Dairy & Bakery | 2,912 | 2,503 | 409 | 85.9547% |
| Snacks & Beverages | 3,293 | 2,834 | 459 | 86.0613% |

Fruits & Vegetables has the lowest overall SLA compliance, followed by Ice Cream & Frozen.

### Two weakest categories by city

| City | Category | Delivered | On-time | SLA compliance |
|---|---|---:|---:|---:|
| Bengaluru | Fruits & Vegetables | 1,906 | 1,639 | 85.9916% |
| Bengaluru | Ice Cream & Frozen | 1,176 | 963 | 81.8878% |
| Mumbai | Fruits & Vegetables | 1,968 | 1,463 | 74.3394% |
| Mumbai | Ice Cream & Frozen | 1,211 | 1,020 | 84.2279% |

### Two weakest categories: Evening versus other hours

| Category | Period | Delivered | On-time | SLA compliance |
|---|---|---:|---:|---:|
| Fruits & Vegetables | Evening | 1,229 | 754 | 61.3507% |
| Fruits & Vegetables | Other hours | 2,645 | 2,348 | 88.7713% |
| Ice Cream & Frozen | Evening | 1,186 | 858 | 72.3440% |
| Ice Cream & Frozen | Other hours | 1,201 | 1,125 | 93.6719% |

Both categories show substantially weaker performance during Evening hours. This suggests that their overall category weakness is strongly concentrated in Evening rather than remaining consistent throughout the day.

## B4. Excess Late Orders and Top Three Bottlenecks

Excess late orders are calculated relative to the overall late-delivery rate of 15.7445%.

For each segment:

`Excess late orders = Actual late orders − (Segment delivered orders × Overall late rate)`

The analysis calculates this measure for every day-part, every city-cluster combination and every city-category combination. The largest excess-late segment from each family is then selected.

### Top three bottleneck patterns

| Rank | Pattern | Orders | Late orders | SLA compliance | Excess late orders |
|---|---|---:|---:|---:|---:|
| 1 | Evening | 7,387 | 2,197 | 70.2586% | 1,033.9547 |
| 2 | Bengaluru – Whitefield | 2,478 | 633 | 74.4552% | 242.8516 |
| 3 | Mumbai – Fruits & Vegetables | 1,968 | 505 | 74.3394% | 195.1485 |

### Interpretation and hypotheses

1. **Evening:** The largest bottleneck, with 7,387 orders and 70.2586% compliance. Higher evening order concentration or workload may contribute, but staffing and workload measurements are unavailable.

2. **Bengaluru – Whitefield:** Compliance is 74.4552%. Local delivery conditions or store-level operational constraints may contribute, but these factors are not directly measured.

3. **Mumbai – Fruits & Vegetables:** Compliance is 74.3394%. Product handling or preparation requirements may contribute, but the dataset does not measure these processes.

Excess late orders are a benchmark-based calculation, not a directly observed count of additional delayed orders. The proposed explanations are hypotheses, not proven causes.

## B5. Statistical Confidence Intervals

A 95% confidence interval was calculated for the difference in average delivery time between each bottleneck segment and its comparison group.

| Comparison | Segment n | Comparison n | Mean gap (min) | CI lower | CI upper | Includes zero |
|---|---:|---:|---:|---:|---:|---|
| Evening vs other day-parts | 7,387 | 12,385 | 2.0768 | 2.0007 | 2.1529 | No |
| Whitefield vs other clusters | 2,478 | 17,294 | 1.3415 | 1.2332 | 1.4499 | No |
| Mumbai Fruits & Vegetables vs other Mumbai categories | 1,968 | 7,979 | 1.3263 | 1.2013 | 1.4512 | No |
| Ice Cream & Frozen vs Grocery & Staples – All hours | 2,387 | 5,429 | 0.2296 | 0.0984 | 0.3609 | No |
| Ice Cream & Frozen vs Grocery & Staples – Outside Evening | 1,201 | 3,441 | -0.1105 | -0.2451 | 0.0241 | Yes |

The confidence intervals for Evening, Whitefield and Mumbai Fruits & Vegetables exclude zero, indicating higher average delivery times than their comparison groups.

Ice Cream & Frozen also has a higher average delivery time than Grocery & Staples across all hours. Outside Evening, however, its confidence interval includes zero, so the analysis does not establish a clear difference for that comparison.

These intervals compare mean delivery times, not SLA compliance percentages.

---

# C. Dashboard Specification

The detailed dashboard specification is documented in `dashboard_spec.md`.

## C1. Five Dashboard Worksheets

1. Overall SLA KPI
2. Weekly SLA Trend
3. Day-Part SLA
4. Cluster SLA
5. Category SLA

Each worksheet includes its business question, chart type, dimensions, measures and filters.

## C2. Filters and Parameters

- **City filter:** Applied across all five worksheets.
- **Top-N Clusters parameter:** Current value 5, minimum 3 and maximum 8.
- **Ranking:** Clusters are ranked using excess late orders.

## C3. Dashboard Annotations

The dashboard specification includes these annotations:

- **Mark annotation:** "Evening has the weakest SLA compliance at 70.2586%, significantly below the 90% target."
- **Point annotation:** "Bengaluru – Whitefield records 74.4552% SLA compliance, making it the weakest Bengaluru cluster."
- **Area annotation:** "Overall SLA compliance declined from 86.5073% in Week 1 to 81.2589% in Week 4, a decrease of 5.2484 percentage points."

## C4. Layout and Refresh

Proposed dashboard canvas: 1200 × 768 pixels.

The layout includes a header and city filter, overall KPI and target, weekly trend, day-part and cluster charts, and category analysis.

A daily refresh is appropriate for this historical dataset. Real-time infrastructure would add unnecessary processing and maintenance costs for this analysis.

---

# D. AI-Assisted Analysis and Reproducibility

## D1. AI Prompt Design

The prompt in `ai_prompt.txt` uses four labelled sections:

- **TASK:** Profile and audit the synthetic quick-commerce delivery dataset.
- **CONTEXT:** Identify the available files, columns, statuses and 10-minute SLA definition.
- **CONSTRAINTS:** Use supplied columns, avoid invented information and unsupported causes, and calculate metrics using Python.
- **FORMAT:** Report data quality, findings, calculations, Python code and output, and questions for the data owner.

The prompt is designed to encourage evidence-based analysis and make limitations explicit.

## D2. AI Claim Audit

Exactly eight claims were checked against the dataset and analysis results.

| # | Claim checked | Correct evidence / result | Error type |
|---:|---|---|---|
| 1 | Raw file contains 20,702 clean orders. | Raw rows = 20,702; after removing 240 duplicates and 30 test records, clean rows = 20,432. Evidence: `len(raw)`, `len(cleaned)` and reconciliation output. | Misleading count |
| 2 | Mumbai has 3,380 delivered orders. | Mumbai has 9,947 delivered orders. Evidence: `delivered.groupby("city")["order_id"].count()`. | Incorrect calculation |
| 3 | Customer satisfaction is 4.2/5. | Customer satisfaction cannot be calculated because the dataset has no customer satisfaction field. Evidence: inspect `orders.columns`. | Unsupported metric |
| 4 | Average delivery time of about 7.7 minutes means almost every order meets the SLA. | Mean delivery time is 7.6798 minutes, but SLA compliance is 84.2555%. Evidence: `data["delivery_minutes"].mean()` and `data["on_time"].mean() * 100`. | Incorrect interpretation |
| 5 | The fastest recorded delivery was 1.0 minute. | Minimum recorded delivery time is 2.6 minutes. Evidence: `data["delivery_minutes"].min()`. | Incorrect figure |
| 6 | Weekly SLA compliance fell by 12 percentage points. | It declined from 86.5073% to 81.2589%, a decrease of 5.2484 percentage points. Evidence: weekly SLA output and Week 4 minus Week 1. | Incorrect calculation |
| 7 | Rider shortages caused the late deliveries. | Rider and staffing information is unavailable, so this cause cannot be established. Evidence: inspect the available dataset columns. | Unsupported causal claim |
| 8 | All clusters perform equally poorly and the worst cluster should close. | Whitefield has 74.4552% compliance, while Mumbai cluster compliance ranges from 83.4254% to 83.7153%. Closure is not supported by these results. Evidence: `cluster_summary` grouped by city and cluster. | Overgeneralisation / unsupported recommendation |

The detailed audit is saved in `d2_ai_audit.csv`.

## D3. Reproducible Pipeline

`pipeline.py` contains three main functions:

- `clean(raw, stores)`: removes duplicates and test records and enriches orders with store information.
- `check(raw, cleaned)`: prints reconciliation figures and checks the cleaned output.
- `summarize(cleaned)`: prints overall, city and cluster SLA summaries.

The pipeline was executed successfully in Google Colab.

Verified output:

- Raw rows: 20,702
- Duplicates removed: 240
- Test records removed: 30
- Clean rows: 20,432
- Delivered orders: 19,772
- On-time orders: 16,659
- Overall compliance: 84.2555%

The course-provided SQLite example was also executed unchanged and returned 20,432 rows.

---

# E. Communication, Extension and Engineering Quality

## E1. Decision Memo

The decision memo recommends focused operational reviews of Evening performance, Bengaluru–Whitefield and Mumbai Fruits & Vegetables.

Overall compliance is 84.2555%, below the 90% target. The three leading bottleneck patterns are Evening (70.2586%), Bengaluru–Whitefield (74.4552%) and Mumbai Fruits & Vegetables (74.3394%).

Recommendations include reviewing Evening order flow, investigating Whitefield conditions, examining Mumbai Fruits & Vegetables processes and monitoring weekly SLA performance.

The memo identifies owners and due dates and states that the causes of delays remain unknown because the synthetic dataset lacks rider, staffing, traffic and preparation-time information.

Full memo: `E1_decision_memo.md`.

## E2. Manager Explainer

Overall SLA compliance of 84.2555% means approximately 84 out of every 100 delivered orders met the 10-minute promise.

An average delivery time of 7.6798 minutes does not mean every order was on time. Some orders exceeded 10 minutes.

The 95% confidence interval for the Evening versus other day-parts mean delivery-time difference is 2.0007 to 2.1529 minutes. Since zero is excluded, this provides evidence of a difference in average delivery time.

Full explainer: `E2_manager_explainer.md`.

## E3. Technical Extension – Weekly Evening Analysis

| Week | Total delivered | Evening orders | Evening share | Evening SLA | Other-hours SLA |
|---|---:|---:|---:|---:|---:|
| Week 1 | 4,936 | 1,732 | 35.0891% | 75.8083% | 92.2909% |
| Week 2 | 4,960 | 1,786 | 36.0081% | 72.1725% | 93.0372% |
| Week 3 | 4,935 | 1,863 | 37.7508% | 69.0284% | 92.6432% |
| Week 4 | 4,941 | 2,006 | 40.5991% | 64.9053% | 92.4361% |

Evening order share increased by 5.5100 percentage points from Week 1 to Week 4.

Evening SLA compliance declined by 10.9030 percentage points, while Other Hours compliance remained relatively stable. Overall weekly SLA compliance declined by 5.2484 percentage points.

**Conclusion:** Both increasing Evening order share and worsening Evening SLA performance are associated with the overall weekly decline. This descriptive analysis does not establish causation.

Supporting output: `e3_weekly_evening_analysis.csv`.

Full interpretation: `E3_extension_interpretation.md`.

## E4. AI Usage Log

AI assistance was used for Python, SQL, data interpretation, debugging, evidence checking and documentation.

Manual checks included row counts, duplicate removal, SLA calculations, city and cluster results, weekly trends, confidence intervals and pipeline outputs.

Incorrect calculations and unsupported claims were corrected. Dataset limitations were documented.

The complete log is available in `docs/AI_LOG.md`.

## E5. Repository and Engineering Quality

The repository includes:

- Original `make_data.py`, preserved unchanged.
- `clean.py` for data cleaning.
- `pipeline.py` for reproducible reconciliation and summaries.
- `analysis.py` for B1–B5 and E3 analysis.
- Five SQL query files.
- Dashboard specification.
- AI usage log.
- Decision memo, manager explainer and technical extension interpretation.
- Supporting CSV datasets and audit outputs.

The project workflow is:

1. `make_data.py` generates the synthetic raw orders and dark-store datasets.
2. `clean.py` processes the raw files and creates `orders_clean.csv`.
3. `pipeline.py` independently performs cleaning through `clean(raw, stores)`, checks reconciliation, prints SLA summaries and saves its cleaned output.
4. `analysis.py` reads the cleaned dataset for detailed analysis.

The Python scripts use the Google Colab project directory configured in the code: `/content/drive/MyDrive/Blinkit_Capstone`. The project files should be placed in that directory when running the scripts in the supplied Colab setup.

Each SQL file begins with a comment describing the business question it answers.

The original course-provided code blocks were preserved unchanged and executed as required.

All reported findings are based on the synthetic dataset and executed project outputs.

---

# Project Folder Structure

```text
capstone-blinkit-sampurna/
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

---

## Final Note

This project demonstrates data cleaning, SQL and Python analysis, SLA measurement, bottleneck identification, statistical comparison, AI claim auditing and evidence-based operational recommendations using a synthetic quick-commerce dataset.
