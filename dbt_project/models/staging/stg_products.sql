SELECT
    product_id,
    INITCAP(name) AS name,
    INITCAP(category) AS category,
    CAST(price AS numeric) AS price
FROM {{ ref('products') }}
