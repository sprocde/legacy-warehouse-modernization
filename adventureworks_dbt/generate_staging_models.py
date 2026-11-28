from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
STAGING_DIR = PROJECT_ROOT / "models" / "staging"

STAGING_DIR.mkdir(parents=True, exist_ok=True)

tables = [
    "DIMACCOUNT",
    "DIMCURRENCY",
    "DIMCUSTOMER",
    "DIMDATE",
    "DIMDEPARTMENTGROUP",
    "DIMEMPLOYEE",
    "DIMGEOGRAPHY",
    "DIMORGANIZATION",
    "DIMPRODUCT",
    "DIMPRODUCTCATEGORY",
    "DIMPRODUCTSUBCATEGORY",
    "DIMPROMOTION",
    "DIMRESELLER",
    "DIMSALESREASON",
    "DIMSALESTERRITORY",
    "DIMSCENARIO",
    "FACTADDITIONALINTERNATIONALPRODUCTDESCRIPTION",
    "FACTCALLCENTER",
    "FACTCURRENCYRATE",
    "FACTFINANCE",
    "FACTINTERNETSALES",
    "FACTINTERNETSALESREASON",
    "FACTPRODUCTINVENTORY",
    "FACTRESELLERSALES",
    "FACTSALESQUOTA",
    "FACTSURVEYRESPONSE",
    "NEWFACTCURRENCYRATE",
    "PROSPECTIVEBUYER",
]

# Generate source definitions
source_yaml = """version: 2

sources:
  - name: raw
    database: ADVENTUREWORKS_DB
    schema: RAW
    tables:
"""

for table in tables:
    source_yaml += f"      - name: {table}\n"

(STAGING_DIR / "sources.yml").write_text(source_yaml)

# Generate staging models
for table in tables:

    model_name = f"stg_{table.lower()}"

    # Preserve your existing customer model
    if table == "DIMCUSTOMER":
        continue

    sql = f"""{{{{ config(materialized='table') }}}}

SELECT *

FROM {{{{ source('raw', '{table}') }}}}

"""

    (STAGING_DIR / f"{model_name}.sql").write_text(sql)

print(f"Generated {len(tables)} source definitions.")
print("Generated 27 staging SQL models.")
print("Existing DIMCUSTOMER model preserved.")