import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
from src.utils.logger import logger
from src.utils.config import PROCESSED_DIR


def get_db_engine():
    """Constructs the SQLAlchemy engine using .env credentials."""
    load_dotenv()
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    db = os.getenv("POSTGRES_DB")
    port = os.getenv("POSTGRES_PORT", "5432")
    host = os.getenv("POSTGRES_HOST", "localhost")

    db_url = f"postgresql://{user}:{password}@{host}:{port}/{db}"
    return create_engine(db_url)


def load_parquet_to_postgres(engine, parquet_dir, table_name, schema="raw"):
    """Reads a directory of Parquet files and loads them into PostgreSQL."""
    logger.info(f"Loading {table_name} into PostgreSQL schema '{schema}'...")
    try:
        df = pd.read_parquet(parquet_dir)
        df.to_sql(
            name=table_name,
            con=engine,
            schema=schema,
            if_exists="replace",
            index=False,
            method="multi",
            chunksize=10000,
        )
        logger.info(f"Successfully loaded {len(df)} rows into {schema}.{table_name}.")
    except Exception as e:
        logger.error(f"Failed to load {table_name}. Error: {e}")
        raise


def run_postgres_load():
    """Loops through processed data and pushes to PostgreSQL."""
    engine = get_db_engine()

    if not os.path.exists(PROCESSED_DIR):
        logger.error(f"Processed directory not found at {PROCESSED_DIR}.")
        return

    for dataset_name in os.listdir(PROCESSED_DIR):
        parquet_path = os.path.join(PROCESSED_DIR, dataset_name)
        if os.path.isdir(parquet_path):
            load_parquet_to_postgres(engine, parquet_path, dataset_name, schema="raw")
