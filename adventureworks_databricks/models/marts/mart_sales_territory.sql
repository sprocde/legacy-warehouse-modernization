SELECT
    SalesTerritoryKey,
    total_orders,
    total_quantity_sold,
    total_sales_revenue,
    total_product_cost,

    total_sales_revenue - total_product_cost AS gross_profit,

    ROUND(
        (total_sales_revenue - total_product_cost)
        / NULLIF(total_sales_revenue, 0) * 100,
        2
    ) AS profit_margin_pct

FROM {{ source('adventureworks', 'gold_sales_by_territory') }}