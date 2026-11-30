# Data dictionary

Source: PostgreSQL, schema `olist`. Unit of analysis: one order. Owner: Gavin Chapa (data lead).

## Raw columns used

| Table | Columns |
| --- | --- |
| `orders` | `order_id`, `order_status`, `order_purchase_timestamp` |
| `order_items` | `order_id`, `product_id` |
| `products` | `product_id`, `product_category_name` |
| `order_payments` | `order_id`, `payment_type`, `payment_installments`, `payment_value` |
| `product_category_name_translation` | `product_category_name`, `product_category_name_english` |

## Eligibility rules (the same in all three SQL files)

1. `order_status = 'delivered'`.
2. Purchased Oct 3, 2016 through Aug 29, 2018 (`>= '2016-10-03'` and `< '2018-08-30'`).
3. Exactly one payment record, with `payment_type = 'credit_card'`, `payment_installments >= 1` and `payment_value > 0`.
4. Every item has a known product category, and all items share one category. Our database stores missing categories as blank text, so blank counts as missing.

Items and payments are aggregated to one row per order before joining, so no order is counted twice.

## `sql/01_eligible_orders.sql`: one row per eligible order (70,255 rows)

| Column | Type | Meaning |
| --- | --- | --- |
| `order_id` | text | Olist order ID, unique in this output |
| `category` | text | English category name. A category without an English translation keeps its Portuguese name. |
| `purchase_date` | date | Date part of `order_purchase_timestamp` |
| `installments` | integer | `payment_installments` of the order's single payment. 1 means paid at once. |
| `payment_value` | float | Payment amount in BRL, always above 0 |

## `sql/02_data_quality_checks.sql`: one audit row

Covers delivered orders purchased in the window. Flags overlap, so never add them up; use `excluded_orders`.

| Column | Meaning |
| --- | --- |
| `delivered_orders_in_window` | Delivered orders purchased in the window. Equals `eligible_orders + excluded_orders`. |
| `no_item_records` | Orders with no rows in `order_items` |
| `missing_category_orders` | Orders with an item whose category is NULL or whose product is not in `products`. Blank categories are not counted here (see note). |
| `mixed_category_orders` | Orders whose items have two or more different category values |
| `no_payment_records` | Orders with no rows in `order_payments` |
| `multiple_payment_orders` | Orders with two or more payment records |
| `missing_or_nonpositive_payment_orders` | Orders with a payment value that is NULL or 0 or less |
| `non_credit_card_orders` | Orders with any payment that is not `credit_card` |
| `invalid_installment_orders` | Orders with an installment count that is NULL or below 1 |
| `excluded_orders` | Orders in the window that fail at least one rule |
| `eligible_orders` | Orders that pass every rule. Equals the row count of file 01. |
| `installment_orders` | Eligible orders with `installments > 1` |

## `sql/03_category_summary.sql`: ranked categories with 200+ eligible orders (32 rows)

| Column | Meaning |
| --- | --- |
| `rank` | 1 = highest installment-use rate. Ties: more eligible orders first, then category name A to Z. |
| `category` | Same as file 01 |
| `eligible_orders` | Eligible orders in the category |
| `installment_orders` | Of those, orders with `installments > 1` |
| `median_payment` | Median `payment_value` per order, BRL |
| `installment_use_rate` | `100 * installment_orders / eligible_orders` |

Python recomputes every value from file 01, and cell A05 stops if SQL and Python disagree.

## Note: blank categories

Our database stores missing product categories as blank text (`''`) rather than NULL, which is why `missing_category_orders` is 0. The Stage 1 query counted blank as a real category, so it included 998 orders with no real category (655 of them paid in installments). Stage 2 excludes them: 71,253 - 998 = 70,255 eligible orders. The difference is reported in `outputs/analysis_summary.csv` (cell A05).
