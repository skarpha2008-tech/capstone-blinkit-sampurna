-- Question: How does 10-minute SLA compliance change week by week?

SELECT
    CASE CAST(STRFTIME('%W', order_ts) AS INTEGER)
        WHEN 44 THEN 'Week 1'
        WHEN 45 THEN 'Week 2'
        WHEN 46 THEN 'Week 3'
        WHEN 47 THEN 'Week 4'
    END AS week,
    COUNT(*) AS total_delivered,
    SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) AS on_time_orders,
    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*),
        4
    ) AS sla_compliance
FROM orders_clean
WHERE status = 'delivered'
GROUP BY STRFTIME('%W', order_ts)
ORDER BY STRFTIME('%W', order_ts);
