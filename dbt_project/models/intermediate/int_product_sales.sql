WITH joined AS (
    SELECT
        o.product_id,
        p.name AS product_name,
        p.category,
        o.quantity,
        o.total_amount
    FROM {{ ref('stg_orders') }} o
    JOIN {{ ref('stg_products') }} p
      ON o.product_id = p.product_id
)
SELECT
    product_id,
    product_name,
    category,
    SUM(quantity) AS total_units_sold,
    SUM(total_amount) AS total_sales,
    ROUND(SUM(total_amount) / NULLIF(SUM(quantity),0), 2) AS avg_order_value
FROM joined
GROUP BY 1, 2, 3
