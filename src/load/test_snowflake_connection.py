import os
import snowflake.connector
from dotenv import load_dotenv

load_dotenv()

connection = snowflake.connector.connect(
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema=os.getenv("SNOWFLAKE_SCHEMA"),
    role="ACCOUNTADMIN"

    # account="MXUZGSB-PY99666",
    #     user="sandhyagandhi88@gmail.com",
    #     password="Hakunamatata@16",
    #     warehouse="ADVENTUREWORKS_WH",
    #     database="ADVENTUREWORKS_DB",
    #     schema="RAW"
    #     #role="ACCOUNTADMIN"

    # account="SNOWFLAKE_ACCOUNT",
    #     user="SNOWFLAKE_USER",
    #     password="SNOWFLAKE_PASSWORD",
    #     warehouse="SNOWFLAKE_WAREHOUSE",
    #     database="SNOWFLAKE_DATABASE",
    #     schema="SNOWFLAKE_SCHEMA",
    #     role="ACCOUNTADMIN"
)

cursor = connection.cursor()

cursor.execute("""
    SELECT
        CURRENT_USER(),
        CURRENT_DATABASE(),
        CURRENT_SCHEMA(),
        CURRENT_WAREHOUSE()
""")

print("Snowflake connection successful!")
print(cursor.fetchone())

cursor.close()
connection.close()