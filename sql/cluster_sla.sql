-- Question: Which clusters have the highest late-delivery rates within each city?

WITH cluster_performance AS (
    SELECT
        city,
        cluster,
        COUNT(*) AS total_delivered,
        SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END) AS late_orders,
        ROUND(
            100.0 * SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END) / COUNT(*),
            4
        ) AS late_rate,
        ROUND(
            100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*),
            4
        ) AS sla_compliance
    FROM orders_clean
    WHERE status = 'delivered'
    GROUP BY city, cluster
)
SELECT
    city,
    cluster,
    total_delivered,
    late_orders,
    late_rate,
    sla_compliance,
    DENSE_RANK() OVER (
        PARTITION BY city
        ORDER BY late_rate DESC
    ) AS worst_rank
FROM cluster_performance
ORDER BY city, worst_rank;
