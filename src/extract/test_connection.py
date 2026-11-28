import os
import pyodbc
from dotenv import load_dotenv

load_dotenv()

server = os.getenv("SQL_SERVER")
port = os.getenv("SQL_PORT")
database = os.getenv("SQL_DATABASE")
username = os.getenv("SQL_USERNAME")
password = os.getenv("SQL_PASSWORD")

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={"localhost"},{1433};"
    f"DATABASE={"AdventureWorksDW"};"
    f"UID={"sa"};"
    f"PWD={"admin@123"};"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

try:
    connection = pyodbc.connect(connection_string)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            @@VERSION,
            DB_NAME(),
            GETDATE()
    """)

    row = cursor.fetchone()

    print("Connection successful!")
    print("SQL Server:", row[0].splitlines()[0])
    print("Database:", row[1])
    print("Server time:", row[2])

    connection.close()

except Exception as error:
    print("Connection failed:", error)