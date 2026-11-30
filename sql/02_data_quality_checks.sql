-- Audit delivered orders within the stated date window.
-- Exclusion flags overlap: do not add them to obtain excluded orders.
WITH base AS (
    SELECT order_id
    FROM olist.orders
    WHERE order_status = 'delivered'
      AND order_purchase_timestamp >= DATE '2016-10-03'
      AND order_purchase_timestamp < DATE '2018-08-30'
),
items AS (
    SELECT i.order_id,
           COUNT(*) AS item_rows,
           COUNT(p.product_category_name) AS known_categories,
           COUNT(DISTINCT p.product_category_name) AS distinct_categories,
COUNT(*) FILTER (
    WHERE TRIM(p.product_category_name) = ''
) AS blank_categories
    FROM olist.order_items i
    LEFT JOIN olist.products p USING (product_id)
    GROUP BY i.order_id
),
payments AS (
    SELECT order_id, COUNT(*) AS payment_rows,
           COUNT(*) FILTER (WHERE payment_value IS NULL OR payment_value <= 0) AS bad_values,
           COUNT(*) FILTER (WHERE payment_type IS DISTINCT FROM 'credit_card') AS non_credit,
           COUNT(*) FILTER (WHERE payment_installments IS NULL OR payment_installments < 1) AS bad_installments,
           MAX(payment_installments) AS installments
    FROM olist.order_payments
    GROUP BY order_id
),
flags AS (
    SELECT b.order_id, i.item_rows, i.known_categories, i.distinct_categories,
           p.payment_rows, p.bad_values, p.non_credit, p.bad_installments,
           p.installments,
          COALESCE(i.item_rows = i.known_categories AND i.distinct_categories = 1
         AND i.blank_categories = 0
         AND p.payment_rows = 1 AND p.bad_values = 0
         AND p.non_credit = 0 AND p.bad_installments = 0, FALSE) AS eligible
    FROM base b
    LEFT JOIN items i USING (order_id)
    LEFT JOIN payments p USING (order_id)
)
SELECT COUNT(*) AS delivered_orders_in_window,
       COUNT(*) FILTER (WHERE item_rows IS NULL) AS no_item_records,
       COUNT(*) FILTER (WHERE item_rows > known_categories) AS missing_category_orders,
       COUNT(*) FILTER (WHERE distinct_categories > 1) AS mixed_category_orders,
       COUNT(*) FILTER (WHERE payment_rows IS NULL) AS no_payment_records,
       COUNT(*) FILTER (WHERE payment_rows > 1) AS multiple_payment_orders,
       COUNT(*) FILTER (WHERE bad_values > 0) AS missing_or_nonpositive_payment_orders,
       COUNT(*) FILTER (WHERE non_credit > 0) AS non_credit_card_orders,
       COUNT(*) FILTER (WHERE bad_installments > 0) AS invalid_installment_orders,
       COUNT(*) FILTER (WHERE NOT eligible) AS excluded_orders,
       COUNT(*) FILTER (WHERE eligible) AS eligible_orders,
       COUNT(*) FILTER (WHERE eligible AND installments > 1) AS installment_orders
FROM flags;
