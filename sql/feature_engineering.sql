WITH orders_target AS (
    SELECT 
        order_id, 
        customer_id, 
        order_purchase_timestamp, 
        (CASE
            WHEN order_delivered_customer_date > order_estimated_delivery_date THEN 1
            ELSE 0 
        END) AS target_is_late, 
        date_diff('hour', order_purchase_timestamp, order_approved_at) AS approval_delay
    FROM orders
    WHERE order_status = 'delivered'
    
),
items_agg AS (
    SELECT 
        order_id, 
        COUNT(*) AS n_items, 
        SUM(price) AS total_price, 
        SUM(freight_value) AS total_freight, 
        COUNT(DISTINCT seller_id) AS n_sellers
    FROM items_order 
    GROUP BY order_id
),
payments_agg AS (
    SELECT 
        order_id,
        SUM(payment_value) AS total_payment_value,
        MAX(payment_installments) AS max_installments,
        COUNT(*) AS n_payment_methods
    FROM orders_payments
    GROUP BY order_id
) 
SELECT 
    -- Identifiants et Temps
    ot.order_id,
    ot.customer_id,
    ot.order_purchase_timestamp,

    -- Target
    ot.target_is_late,

    -- Features 
    ot.approval_delay,
    ia.n_items,
    ia.total_price,
    ia.total_freight,
    ia.n_sellers,
    pa.total_payment_value,
    pa.max_installments,
    pa.n_payment_methods
FROM orders_target ot
LEFT JOIN items_agg ia ON ot.order_id = ia.order_id
LEFT JOIN payments_agg pa ON ot.order_id = pa.order_id;
