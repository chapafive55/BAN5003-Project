-- One row per eligible delivered order. PostgreSQL / Olist schema.
WITH cats AS (
    SELECT i.order_id, MIN(p.product_category_name) AS category
    FROM olist.order_items i
    LEFT JOIN olist.products p USING (product_id)
    GROUP BY i.order_id
    HAVING COUNT(*) = COUNT(p.product_category_name)
   AND COUNT(DISTINCT p.product_category_name) = 1
   AND MIN(TRIM(p.product_category_name)) <> ''
),
pay AS (
    SELECT order_id, MAX(payment_installments) AS installments,
           SUM(payment_value)::float AS payment_value
    FROM olist.order_payments
    GROUP BY order_id
    HAVING COUNT(*) = 1
       AND MIN(payment_type) = 'credit_card'
       AND MIN(payment_installments) >= 1
       AND MIN(payment_value) > 0
)
SELECT o.order_id,
       COALESCE(t.product_category_name_english, c.category) AS category,
       o.order_purchase_timestamp::date AS purchase_date,
       pay.installments,
       pay.payment_value
FROM olist.orders o
JOIN cats c USING (order_id)
JOIN pay USING (order_id)
LEFT JOIN olist.product_category_name_translation t
    ON c.category = t.product_category_name
WHERE o.order_status = 'delivered'
  AND o.order_purchase_timestamp >= DATE '2016-10-03'
  AND o.order_purchase_timestamp < DATE '2018-08-30'
ORDER BY o.order_id;
