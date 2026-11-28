import os
from pathlib import Path

import pyodbc
import polars as pl
from dotenv import load_dotenv

# Project configuration
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"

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

# Discover tables
cursor.execute("""
    SELECT TABLE_SCHEMA, TABLE_NAME
    FROM INFORMATION_SCHEMA.TABLES
    WHERE TABLE_TYPE = 'BASE TABLE'
""")

tables = cursor.fetchall()

results = []

try:
    for schema, table in tables:

        print(f"Validating {table}...")

        # SQL Server row count
        cursor.execute(
            f"SELECT COUNT_BIG(*) FROM [{schema}].[{table}]"
        )
        sql_count = cursor.fetchone()[0]

        parquet_file = OUTPUT_DIR / f"{table}.parquet"

        if sql_count == 0 and not parquet_file.exists():
            parquet_count = 0
            status = "SKIPPED_EMPTY"

        elif not parquet_file.exists():
            parquet_count = None
            status = "MISSING_PARQUET"

        else:
            # Read Parquet row count
            parquet_count = (
                pl.scan_parquet(parquet_file)
                .select(pl.len())
                .collect()
                .item()
            )

            status = (
                "PASS" if sql_count == parquet_count
                else "COUNT_MISMATCH"
            )

        results.append({
            "table_name": table,
            "sql_row_count": sql_count,
            "parquet_row_count": parquet_count,
            "status": status
        })

        print(
            f"  SQL: {sql_count:,} | "
            f"Parquet: {parquet_count if parquet_count is not None else 'N/A'} | "
            f"{status}"
        )

finally:
    connection.close()

# Create validation report
report = pl.DataFrame(results)

report_path = OUTPUT_DIR / "validation_report.csv"
report.write_csv(report_path)

print("\nValidation completed!")
print(report.group_by("status").len())
print(f"\nReport saved: {report_path}")