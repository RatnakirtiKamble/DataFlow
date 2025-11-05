SELECT
    customer_id,
    TRIM(first_name) AS first_name,
    TRIM(last_name) AS last_name,
    LOWER(email) AS email,
    CAST(signup_date AS date) AS signup_date,
    INITCAP(country) AS country
FROM {{ ref('customers') }}
