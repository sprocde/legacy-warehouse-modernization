{{ config(materialized='table') }}

SELECT
    "CustomerKey" AS customer_key,
    "GeographyKey" AS geography_key,
    "CustomerAlternateKey" AS customer_alternate_key,
    "Title" AS title,
    "FirstName" AS first_name,
    "MiddleName" AS middle_name,
    "LastName" AS last_name,
    "NameStyle" AS name_style,
    "BirthDate" AS birth_date,
    "MaritalStatus" AS marital_status,
    "Suffix" AS suffix,
    "Gender" AS gender,
    "EmailAddress" AS email_address,
    "YearlyIncome" AS yearly_income,
    "TotalChildren" AS total_children,
    "EnglishEducation" AS english_education,
    "EnglishOccupation" AS english_occupation
FROM {{ source('raw', 'DIMCUSTOMER') }}