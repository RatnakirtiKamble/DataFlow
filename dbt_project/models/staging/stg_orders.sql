SELECT
    order_id,
    customer_id,
    product_id,
    CAST(order_date AS date) AS order_date,
    CAST(quantity AS integer) AS quantity,
    CAST(total_amount AS numeric) AS total_amount
FROM {{ ref('orders') }}
