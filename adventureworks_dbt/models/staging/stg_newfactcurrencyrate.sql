{{ config(materialized='table') }}

SELECT *

FROM {{ source('raw', 'NEWFACTCURRENCYRATE') }}

