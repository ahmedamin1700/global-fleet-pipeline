WITH
    details AS (
        SELECT * FROM {{ ref('stg_driver_vehicles') }}
    ),
    performance AS (
        SELECT * FROM {{ ref('fct_driver_performance') }}
    )

    SELECT
        p.driver_id,
        d.full_name,
        d.email,
        d.make,
        p.total_deliveries,
        p.total_revenue,
        p.total_mileage
    FROM performance AS p
    LEFT JOIN details AS d
    ON p.driver_id = d.driver_id