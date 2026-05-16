WITH source AS (
    SELECT * FROM {{ source('raw', 'clean_driver_vehicles') }}
),

renamed AS (
    SELECT
        driver_id,
        full_name,
        email,
        status,
        vehicle_id,
        make,
        model,
        year,
        last_maintenance_date
    FROM source
)

SELECT * FROM renamed