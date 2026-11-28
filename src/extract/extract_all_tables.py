import os
from pathlib import Path

import pyodbc
import polars as pl
from dotenv import load_dotenv

# Load environment variables
#load_dotenv("../../.env")

load_dotenv()

# Output directory
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# SQL Server connection
connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={os.getenv('SQL_SERVER')},{os.getenv('SQL_PORT')};"
    f"DATABASE={os.getenv('SQL_DATABASE')};"
    f"UID={os.getenv('SQL_USERNAME')};"
    f"PWD={os.getenv('SQL_PASSWORD')};"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

connection = pyodbc.connect(connection_string)

cursor = connection.cursor()

# Discover all tables
cursor.execute("""
    SELECT TABLE_SCHEMA, TABLE_NAME
    FROM INFORMATION_SCHEMA.TABLES
    WHERE TABLE_TYPE = 'BASE TABLE'
    ORDER BY TABLE_NAME
""")

tables = cursor.fetchall()

print(f"Found {len(tables)} tables.\n")

for schema, table in tables:

    print(f"Processing {schema}.{table}...")

    query = f"SELECT * FROM [{schema}].[{table}]"

    cursor.execute(query)

    columns = [column[0] for column in cursor.description]
    rows = cursor.fetchall()

    if not rows:
        print("  SKIPPED: Table is empty.\n")
        continue

    # Convert to Polars DataFrame
    df = pl.DataFrame(
    [tuple(row) for row in rows],
    schema=columns,
    orient="row",
    infer_schema_length=None,
)

    # Save as Parquet
    output_file = OUTPUT_DIR / f"{table}.parquet"
    df.write_parquet(output_file)

    print(f"  Rows: {df.height:,}")
    print(f"  Columns: {df.width}")
    print(f"  Saved: {output_file}\n")

connection.close()

print("Extraction completed!")