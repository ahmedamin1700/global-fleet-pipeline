import os

from src.utils.spark import create_spark_session
from src.utils.logger import logger
from src.utils.config import RAW_DIR, PROCESSED_DIR
from src.process.clean_deliveries import process_deliveries
from src.process.clean_roster import process_roster
from src.load.silver_to_postgres import run_postgres_load


def main():
    logger.info("Starting Global Fleet Pipeline...")

    # --- PHASE 1: EXTRACT & TRANSFORM (PySpark) ---
    logger.info("=== PHASE 1: TRANSFORMATION ===")
    spark = create_spark_session()

    # Process Deliveries
    deliveries_input = os.path.join(RAW_DIR, "messy_deliveries.csv")
    deliveries_output = os.path.join(PROCESSED_DIR, "clean_deliveries")

    if os.path.exists(deliveries_input):
        process_deliveries(spark, deliveries_input, deliveries_output)
    else:
        logger.warning(f"File not found: {deliveries_input}")

    # Process Roster
    drivers_input = os.path.join(RAW_DIR, "drivers.json")
    vehicles_input = os.path.join(RAW_DIR, "vehicles.csv")
    roster_output = os.path.join(PROCESSED_DIR, "clean_driver_vehicles")

    if os.path.exists(drivers_input) and os.path.exists(vehicles_input):
        process_roster(spark, drivers_input, vehicles_input, roster_output)

    spark.stop()

    # --- PHASE 2: LOAD (Pandas/SQLAlchemy) ---
    logger.info("=== PHASE 2: LOADING TO WAREHOUSE ===")
    run_postgres_load()

    logger.info("Global Fleet Pipeline execution completed successfully. ✅")


if __name__ == "__main__":
    main()
