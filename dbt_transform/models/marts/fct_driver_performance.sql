SELECT 
    driver_id,
    COUNT(delivery_id) AS total_deliveries,
    SUM(revenue_clean) AS total_revenue,
    SUM(mileage_driven) AS total_mileage
FROM {{ ref('stg_clean_deliveries') }}
WHERE mileage_driven > 0 
  AND mileage_driven IS NOT NULL
GROUP BY driver_id
