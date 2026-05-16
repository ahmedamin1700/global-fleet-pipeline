-- Create dedicated schemas for our Medallion Architecture
CREATE SCHEMA IF NOT EXISTS raw;

CREATE SCHEMA IF NOT EXISTS analytics;

-- Note: We are not creating the tables here. 
-- We will let PySpark and dbt dynamically generate the tables later.
-- This keeps our pipeline flexible to schema changes (schema evolution).