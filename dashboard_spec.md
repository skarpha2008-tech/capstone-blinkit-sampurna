# Blinkit 10-Minute Delivery SLA Dashboard

## C1. Dashboard Worksheets

| **Worksheet** | **Question Answered** | **Chart Type** | **Columns Shelf** | **Rows Shelf** | **Marks Colour** | **Filters** | **Values** |
|---|---|---|---|---|---|---|---|
| Overall SLA KPI | What is the overall 10-minute SLA compliance compared with the 90% target? | KPI Big Number | None | None | Red below 90%, Green at or above 90% | City | SLA compliance, 90% target |
| Weekly SLA Trend | How does SLA compliance change across the four weeks? | Line Chart | Week | SLA compliance | City | City, Week | SLA compliance |
| Day-part SLA | Which day-part has the weakest SLA compliance? | Bar Chart | Day-part | SLA compliance | SLA compliance | City, Day-part | Delivered orders, late orders, SLA compliance |
| Cluster SLA | Which clusters contribute the highest excess late orders compared with the overall late-delivery baseline? | Bar Chart | Cluster | Excess late orders | Green at or above 90% compliance, Red below 90% | City, Top-N | Delivered orders, late orders, SLA compliance, excess late orders |
| Category SLA | Which product categories have the weakest SLA compliance? | Bar Chart | Category | SLA compliance | SLA compliance | City, Category | Delivered orders, late orders, SLA compliance |

## C2. Filters, Parameters and Annotations

### City Filter

- Add a City filter to all five worksheets.
- Allow users to select Mumbai, Bengaluru or both cities.

### Top-N Parameter

- Parameter name: Top-N Clusters
- Data type: Integer
- Current value: 5
- Minimum value: 3
- Maximum value: 8
- Purpose: Display the top N clusters ranked by excess late orders in the cluster worksheet.

### Dashboard Annotations

1. **Mark annotation:** "Evening has the weakest SLA compliance at 70.2586%, significantly below the 90% target."
2. **Point annotation:** "Bengaluru – Whitefield records 74.4552% SLA compliance, making it the weakest Bengaluru cluster."
3. **Area annotation:** "Overall SLA compliance declined from 86.5073% in Week 1 to 81.2589% in Week 4, a decrease of 5.2484 percentage points."

## C3. Dashboard Layout and Refresh Frequency

### Canvas

- Canvas size: 1200 × 768 pixels.

### Component Placement (top to bottom)

1. **Dashboard Header:** Project title and selected city filter.
2. **KPI Section:** Overall SLA compliance big number alongside the 90% target.
3. **Weekly Trend:** Weekly SLA compliance line chart across the dashboard width.
4. **Day-part and Cluster Analysis:** Two charts placed side by side to identify time-based and location-based bottlenecks.
5. **Category Analysis:** Category-wise SLA compliance chart at the bottom.

The layout moves from overall performance to weekly trends, then to day-part and cluster bottlenecks, and finally to category-level analysis, allowing managers to move from a high-level diagnosis to specific operational areas.

### Refresh Frequency

- Refresh the dashboard daily.
- Daily refresh is suitable because this project analyses historical delivery data over four weeks.
- Real-time refresh is unnecessary for this diagnostic dashboard and would add infrastructure and processing costs without materially improving the historical analysis.
