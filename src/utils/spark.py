from pyspark.sql import SparkSession
from src.utils.logger import logger


def create_spark_session(app_name="GlobalFleetPipeline"):
    logger.info(f"Initializing Spark Session: {app_name}")
    return (
        SparkSession.builder.appName(app_name)
        .config("spark.sql.session.timeZone", "UTC")
        .config("spark.driver.memory", "1g")
        .config("spark.executor.memory", "1g")
        .getOrCreate()
    )
