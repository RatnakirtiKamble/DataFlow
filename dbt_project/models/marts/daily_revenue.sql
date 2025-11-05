SELECT
    order_date,
    SUM(total_amount) AS daily_revenue,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM {{ ref('stg_orders') }}
GROUP BY order_date
ORDER BY order_date
