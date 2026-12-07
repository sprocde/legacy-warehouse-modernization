# Legacy Warehouse Modernization

This repository contains two AdventureWorks data platform projects: a traditional warehouse modernization path using SQL Server, cloud object storage, Snowflake, and dbt; and a Databricks lakehouse path using Delta Lake and the Bronze, Silver, and Gold processing pattern. Supporting scripts and Airflow configuration demonstrate parts of both workflows.

## Projects

### Project 1: SQL Server warehouse modernization — `adventureworks_dbt/`

This project modernizes a traditional SQL Server data warehouse by extracting source data, storing it in cloud object storage, loading it into Snowflake, and building dimensional transformations with dbt. The repository's extraction and load examples are in `src/extract/` and `src/load/`; the dbt project contains AdventureWorks staging models, an Internet Sales intermediate model, and a sales performance mart. `generate_staging_models.py` helps generate staging model files.

### Project 2: Databricks lakehouse — `adventureworks_databricks/`

This project implements a modern lakehouse architecture on Databricks and Delta Lake, following Bronze, Silver, and Gold processing layers. The Spark examples in `src/spark/` show transformations between those layers, including sales aggregation in Gold. The dbt project reads the Gold sales-by-territory dataset and builds a mart with order count, quantity, revenue, cost, gross profit, and profit margin.

The Airflow DAG in `airflow/dags/adventureworks_lakehouse.py` runs a configured Databricks job and then builds the Databricks dbt mart.

## Supporting code

- `src/` contains extraction and Snowflake load scripts for Project 1, and Spark Bronze, Silver, and Gold transformations and validation scripts for Project 2.
- `sql/` contains source SQL and table DDL. `scripts/generate_ddl.py` generates DDL.
- `terraform/` contains Terraform configuration for supporting infrastructure. Review its variables and credentials before applying it.
- `airflow/` contains a Docker Compose based local Airflow environment, its DAG, and its Docker configuration.
- `requirements.txt` lists Python dependencies for the root pipeline scripts.

## Running dbt

Run dbt from the project directory so it uses the corresponding `dbt_project.yml`. Configure a profile with the matching name (`adventureworks_dbt` for Snowflake or `adventureworks_databricks` for Databricks) and credentials for the target platform first.

For Project 2, the Airflow configuration expects the Databricks profile in `airflow/.dbt/profiles.yml`:

```bash
cd adventureworks_databricks
dbt debug --profiles-dir ../airflow/.dbt
dbt run --profiles-dir ../airflow/.dbt
```

For Project 1, configure the Snowflake profile in your dbt profiles directory:

```bash
cd adventureworks_dbt
dbt debug
dbt run
```

## Local Airflow

Configure the local environment and dbt profile used by Airflow, then start the stack:

```bash
cd airflow
docker compose up -d
```

The UI is available at `http://localhost:8080`. Configure the `databricks_default` Airflow connection with access to the Databricks job referenced by the DAG. The DAG is manually triggered (`schedule=None`).

## Repository layout

```text
adventureworks_dbt/         Project 1: Snowflake warehouse dbt transformations
adventureworks_databricks/  Project 2: Databricks lakehouse dbt mart
airflow/                    Local Airflow configuration and DAG
scripts/                    Utilities, including DDL generation
src/                        Extraction, Spark, validation, and Snowflake scripts
sql/                        Source SQL and table DDL
terraform/                  Infrastructure configuration
```

Several examples require external services and local credentials, including Databricks, SQL Server, AWS/S3, Snowflake, and Airflow. Set up the required environment variables, connections, and profiles before running them. Keep credentials, populated `.env` and profile files, generated data, Terraform state, and Airflow runtime files out of version control.
