{{ config(materialized='table') }}

SELECT
    calendar_year,
    order_month,
    product_name,
    product_color,

    COUNT(DISTINCT sales_order_number) AS total_orders,
    SUM(order_quantity) AS total_quantity_sold,
    SUM(sales_amount) AS total_sales_revenue,
    SUM(total_product_cost) AS total_product_cost,
    SUM(discount_amount) AS total_discount,
    SUM(tax_amount) AS total_tax,
    SUM(freight_amount) AS total_freight

FROM {{ ref('int_internet_sales') }}

GROUP BY
    calendar_year,
    order_month,
    product_name,
    product_color