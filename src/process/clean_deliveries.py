from pyspark.sql import SparkSession, functions as F
from src.utils.logger import logger


def process_deliveries(spark: SparkSession, input_path: str, output_path: str):
    logger.info("Starting processing for deliveries")
    try:
        df = spark.read.csv(input_path, header=True, inferSchema=True, escape='"')
        df = df.dropna(subset=["delivery_id"])

        df = df.withColumn(
            "revenue_clean",
            F.regexp_replace(F.col("revenue_string"), "\\$|USD", "").alias(
                "revenue_clean"
            ),
        )
        df = df.withColumn(
            "revenue_clean", F.trim(F.col("revenue_clean")).cast("float")
        )

        df = df.withColumn(
            "standard_timestamp",
            F.coalesce(
                F.expr("try_to_timestamp(delivery_timestamp, 'yyyy-MM-dd HH:mm:ss')"),
                F.expr("try_to_timestamp(delivery_timestamp, 'dd/MM/yyyy')"),
            ),
        )

        df = df.withColumn(
            "mileage_driven",
            F.get_json_object(F.col("telemetry_json"), "$.mileage_driven")
            .cast("float")
            .alias("mileage_driven"),
        )

        df.write.mode("overwrite").parquet(output_path)
        logger.info(f"Successfully processed deliveries. Total Rows: {df.count()}")
    except Exception as e:
        logger.error(f"Failed to process deliveries. Error: {e}")
        raise
