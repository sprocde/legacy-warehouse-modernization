{{ config(materialized='table') }}

SELECT
--s.Sales identifiers
s."SalesOrderNumber"AS sales_order_number,
s."SalesOrderLineNumber" AS sales_order_line_number,

-- Customer and product keys
s."CustomerKey" AS customer_key,
s."ProductKey" AS product_key,
s."SalesTerritoryKey" AS sales_territory_key,
-- Order date attributes
d."FullDateAlternateKey" AS order_date,
d."EnglishMonthName" AS order_month,
d."CalendarQuarter" AS calendar_quarter,
d."CalendarYear" AS calendar_year,
-- Product attributes
p."EnglishProductName" AS product_name,
p."ProductSubcategoryKey" AS product_subcategory_key,
p."Color" AS product_color,
p."ModelName" AS product_model,
-- Sales measures
s."OrderQuantity" AS order_quantity,
s."UnitPrice" AS unit_price,
s."UnitPriceDiscountPct" AS unit_price_discount_pct,
s."DiscountAmount" AS discount_amount,
s."SalesAmount" AS sales_amount,
s."TotalProductCost" AS total_product_cost,
s."TaxAmt" AS tax_amount,
s."Freight" AS freight_amount

FROM {{ ref('stg_factinternetsales') }} s

LEFT JOIN {{ ref('stg_dimproduct') }} p
    ON s."ProductKey" = p."ProductKey"

LEFT JOIN {{ ref('stg_dimdate') }} d
    ON s."OrderDateKey" = d."DateKey"