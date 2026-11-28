import os
from pathlib import Path

import snowflake.connector
from dotenv import load_dotenv

# Load environment variables
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

# Connect to Snowflake
connection = snowflake.connector.connect(
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema=os.getenv("SNOWFLAKE_SCHEMA"),
)

cursor = connection.cursor()

STAGE = "@ADVENTUREWORKS_STAGE"
FILE_FORMAT = "PARQUET_FORMAT"

try:
    # Get files from Snowflake stage
    cursor.execute(f"LIST {STAGE}")

    staged_files = cursor.fetchall()

    parquet_files = [
        row[0].rsplit("/", 1)[-1]
        for row in staged_files
        if row[0].lower().endswith(".parquet")
    ]

    print(f"Found {len(parquet_files)} Parquet files.")

    for file_name in parquet_files:

        table_name = Path(file_name).stem.upper()

        # DIMCUSTOMER has already been created and loaded
        if table_name == "DIMCUSTOMER":
            print(f"Skipping {table_name} - already loaded.")
            continue

        print(f"\nProcessing {table_name}...")

        # Infer schema and create table
        create_sql = f"""
        CREATE TABLE IF NOT EXISTS {table_name}
        USING TEMPLATE (
            SELECT ARRAY_AGG(OBJECT_CONSTRUCT(*))
            FROM TABLE(
                INFER_SCHEMA(
                    LOCATION => '{STAGE}/{file_name}',
                    FILE_FORMAT => '{FILE_FORMAT}'
                )
            )
        )
        """

        cursor.execute(create_sql)

        # Load Parquet records
        copy_sql = f"""
        COPY INTO {table_name}
        FROM {STAGE}/{file_name}
        FILE_FORMAT = (FORMAT_NAME = '{FILE_FORMAT}')
        MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE
        ON_ERROR = 'ABORT_STATEMENT'
        """

        cursor.execute(copy_sql)

        print(f"Loaded {table_name}")

    print("\nAll remaining tables processed!")

finally:
    cursor.close()
    connection.close()