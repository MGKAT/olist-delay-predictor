-- =========================
-- CUSTOMER ORDER VIEW
-- =========================
CREATE VIEW customers_order AS
SELECT
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix
FROM read_csv('data/raw/olist_customers_dataset.csv');

-- =========================
-- ITEMS ORDERS VIEW
-- =========================
CREATE VIEW items_order AS
SELECT
    order_id,
    order_item_id,
    product_id,
    seller_id,
    shipping_limit_date,
    price,
    freight_value
FROM read_csv('data/raw/olist_order_items_dataset.csv');

-- =========================
-- ORDERS PAYMENTS VIEW
-- =========================
CREATE VIEW orders_payments AS
SELECT 
    order_id,
    payment_sequential,
    payment_type,
    payment_installments,
    payment_value
FROM read_csv('data/raw/olist_order_payments_dataset.csv');

-- =========================
-- ORDERS VIEW
-- =========================
CREATE VIEW orders AS
SELECT
    order_id,
    customer_id,
    order_status,
    order_purchase_timestamp,
    order_approved_at,
    order_delivered_carrier_date,
    order_delivered_customer_date,
    order_estimated_delivery_date
FROM read_csv('data/raw/olist_orders_dataset.csv');

-- =========================
-- PRODUCTS VIEW
-- =========================
CREATE VIEW products AS
SELECT
    product_id,
    product_category_name,
    product_length_cm,
    product_height_cm,
    product_width_cm
FROM read_csv('data/raw/olist_products_dataset.csv');

-- =========================
-- SELLERS VIEW
-- =========================
CREATE VIEW sellers AS
SELECT
    seller_id,
    seller_zip_code_prefix
FROM read_csv('data/raw/olist_sellers_dataset.csv');