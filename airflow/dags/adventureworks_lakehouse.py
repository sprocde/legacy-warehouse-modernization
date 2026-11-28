from datetime import datetime, timezone

from airflow import DAG
from airflow.providers.databricks.operators.databricks import (
    DatabricksRunNowOperator,
)
from airflow.operators.bash import BashOperator


with DAG(
    dag_id="adventureworks_lakehouse",
    description="Orchestrate the AdventureWorks Lakehouse and dbt pipeline",
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    tags=["adventureworks", "databricks", "lakehouse", "dbt"],
) as dag:

    # Step 1: Execute the Databricks Medallion pipeline
    run_medallion_pipeline = DatabricksRunNowOperator(
        task_id="run_medallion_pipeline",
        databricks_conn_id="databricks_default",
        job_id=1045751735262472,
    )

    # Step 2: Build the dbt mart after Databricks succeeds
    run_dbt_mart = BashOperator(
        task_id="run_dbt_mart",
        bash_command=(
            "cd /opt/airflow/dbt/adventureworks_databricks "
            "&& dbt run --select mart_sales_territory"
        ),
        env={
            "DBT_PROFILES_DIR": "/home/airflow/.dbt",
        },
    )

    run_medallion_pipeline >> run_dbt_mart