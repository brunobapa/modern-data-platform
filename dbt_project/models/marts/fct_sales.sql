{{ config(materialized='table') }}

with orders as (
    select * from {{ ref('stg_orders') }}
),

order_items as (
    select * from {{ ref('stg_order_items') }}
),

final as (
    select
        oi.order_item_id,
        o.order_id,
        o.customer_id,
        o.order_date,
        oi.product_id,
        oi.amount,
        oi.quantity,
        (oi.amount * oi.quantity) as total_revenue
    from orders o
    join order_items oi on o.order_id = oi.order_id
)

select * from final
