from pyspark.sql import SparkSession, Window, functions as F
from src.utils.logger import logger


def process_roster(
    spark: SparkSession, drivers_path: str, vehicles_path: str, output_path: str
):
    logger.info("Starting processing for fleet roster (drivers + vehicles)")
    try:
        # 1. Load the data
        df_drivers = spark.read.json(drivers_path)
        df_vehicles = spark.read.csv(vehicles_path, header=True, inferSchema=True)

        # ==========================================
        # YOUR TURN: Write the transformations here!
        # ==========================================

        # 2. Extract 'email' from the nested 'contact_info' struct in df_drivers
        df_drivers = df_drivers.withColumn("email", F.col("contact_info.email")).drop(
            "contact_info"
        )

        # 3. Deduplicate df_vehicles by 'vehicle_id', keeping the most recent 'last_maintenance_date'
        # Hint: window_spec = Window.partitionBy("vehicle_id").orderBy(F.col("last_maintenance_date").desc())
        window_spec = Window.partitionBy("vehicle_id").orderBy(
            F.col("last_maintenance_date").desc()
        )
        df_ranked = df_vehicles.withColumn(
            "row_number", F.row_number().over(window=window_spec)
        )
        df_vehicles = df_ranked.filter(F.col("row_number") == 1).drop("row_number")

        # 4. Join df_drivers and df_vehicles
        # Hint: What kind of join keeps drivers even if they don't have a vehicle yet?
        df_joined = df_drivers.join(df_vehicles, on="vehicle_id", how="left")

        # 5. Fill null 'make' and 'model' columns with "Unassigned"
        df_joined = df_joined.fillna({"make": "Unassigned", "model": "Unassigned"})

        # ==========================================

        # 6. Save the final output
        df_joined.write.mode("overwrite").parquet(output_path)
        logger.info(f"Successfully processed roster. Total Rows: {df_joined.count()}")

    except Exception as e:
        logger.error(f"Failed to process roster. Error: {e}")
        raise


# ==========================================
# DEV / TEST BLOCK (Only runs if you execute this specific file)
# ==========================================
if __name__ == "__main__":
    import os
    from src.utils.spark import create_spark_session
    from src.utils.config import RAW_DIR, PROCESSED_DIR

    # 1. Spin up a temporary Spark session just for this test
    test_spark = create_spark_session("RosterDev")

    # 2. Define paths
    d_path = os.path.join(RAW_DIR, "drivers.json")
    v_path = os.path.join(RAW_DIR, "vehicles.csv")
    o_path = os.path.join(PROCESSED_DIR, "clean_driver_vehicles")

    # 3. Run ONLY this function
    process_roster(test_spark, d_path, v_path, o_path)
