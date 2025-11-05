SELECT
    product_id,
    product_name,
    category,
    total_units_sold,
    total_sales,
    ROUND(total_sales / NULLIF(total_units_sold,0), 2) AS avg_price,
    RANK() OVER (PARTITION BY category ORDER BY total_sales DESC) AS rank_in_category
FROM {{ ref('int_product_sales') }}
ORDER BY total_sales DESC
