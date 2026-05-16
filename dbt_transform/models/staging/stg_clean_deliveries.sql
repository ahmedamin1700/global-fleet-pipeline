WITH source AS (
    SELECT * FROM {{ source('raw', 'clean_deliveries') }}
),

renamed AS (
    SELECT
        delivery_id,
        driver_id,
        standard_timestamp,
        revenue_clean,
        mileage_driven
    FROM source
)

SELECT * FROM renamed