import os
from pathlib import Path

import snowflake.connector
from dotenv import load_dotenv

# Locate project folders
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data" / "processed"

# Load environment variables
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

try:
    parquet_files = list(DATA_DIR.glob("*.parquet"))

    print(f"Found {len(parquet_files)} Parquet files.")

    for file_path in parquet_files:
        print(f"Uploading: {file_path.name}")

        cursor.execute(
            f"PUT file://{file_path} @ADVENTUREWORKS_STAGE "
            "AUTO_COMPRESS=FALSE OVERWRITE=TRUE"
        )

    print("Upload completed!")

finally:
    cursor.close()
    connection.close()