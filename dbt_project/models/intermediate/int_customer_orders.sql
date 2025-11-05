WITH joined AS (
    SELECT
        o.order_id,
        o.customer_id,
        c.first_name || ' ' || c.last_name AS customer_name,
        o.order_date,
        o.total_amount
    FROM {{ ref('stg_orders') }} o
    JOIN {{ ref('stg_customers') }} c
      ON o.customer_id = c.customer_id
)
SELECT
    customer_id,
    customer_name,
    COUNT(order_id) AS total_orders,
    SUM(total_amount) AS total_spent,
    MIN(order_date) AS first_order_date,
    MAX(order_date) AS last_order_date
FROM joined
GROUP BY 1, 2
