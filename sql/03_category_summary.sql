-- Independent PostgreSQL cross-check of Python category rankings.
-- Keep eligibility rules synchronized with 01_eligible_orders.sql.
WITH cats AS (
    SELECT i.order_id, MIN(p.product_category_name) AS category
    FROM olist.order_items i
    LEFT JOIN olist.products p USING (product_id)
    GROUP BY i.order_id
    HAVING COUNT(*) = COUNT(p.product_category_name)
   AND COUNT(DISTINCT p.product_category_name) = 1
   AND MIN(TRIM(p.product_category_name)) <> ''
), pay AS (
    SELECT order_id, MAX(payment_installments) AS installments,
           SUM(payment_value)::float AS payment_value
    FROM olist.order_payments
    GROUP BY order_id
    HAVING COUNT(*) = 1
       AND MIN(payment_type) = 'credit_card'
       AND MIN(payment_installments) >= 1
       AND MIN(payment_value) > 0
), eligible AS (
    SELECT o.order_id,
           COALESCE(t.product_category_name_english, c.category) AS category,
           pay.installments, pay.payment_value
    FROM olist.orders o
    JOIN cats c USING (order_id)
    JOIN pay USING (order_id)
    LEFT JOIN olist.product_category_name_translation t
        ON c.category = t.product_category_name
    WHERE o.order_status = 'delivered'
      AND o.order_purchase_timestamp >= DATE '2016-10-03'
      AND o.order_purchase_timestamp < DATE '2018-08-30'
), summary AS (
    SELECT category,
           COUNT(*) AS eligible_orders,
           COUNT(*) FILTER (WHERE installments > 1) AS installment_orders,
           PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY payment_value) AS median_payment,
           100.0 * COUNT(*) FILTER (WHERE installments > 1) / COUNT(*) AS installment_use_rate
    FROM eligible
    GROUP BY category
    HAVING COUNT(*) >= 200
)
SELECT ROW_NUMBER() OVER (ORDER BY installment_use_rate DESC,
                                  eligible_orders DESC, category COLLATE "C" ASC) AS rank,
       category, eligible_orders, installment_orders, median_payment, installment_use_rate
FROM summary
ORDER BY rank;
