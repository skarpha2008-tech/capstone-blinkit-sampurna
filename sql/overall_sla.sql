-- Question: What is the overall 10-minute delivery SLA compliance?

SELECT
    COUNT(*) AS total_delivered,
    SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) AS on_time_orders,
    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*),
        4
    ) AS sla_compliance
FROM orders_clean
WHERE status = 'delivered';
