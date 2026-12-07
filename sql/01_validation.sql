SELECT 'orders' AS t, COUNT(*) AS n FROM orders
UNION ALL SELECT 'customers', COUNT(*) FROM customers
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL SELECT 'order_payments', COUNT(*) FROM order_payments
UNION ALL SELECT 'order_reviews', COUNT(*) FROM order_reviews
UNION ALL SELECT 'products', COUNT(*) FROM products
UNION ALL SELECT 'sellers', COUNT(*) FROM sellers
UNION ALL SELECT 'geolocation', COUNT(*) FROM geolocation
UNION ALL SELECT 'category_translation', COUNT(*) FROM category_translation;

-- the two-customer-ID trap
SELECT COUNT(*) AS customer_ids,
       COUNT(DISTINCT customer_unique_id) AS real_people
FROM customers;

-- legitimate nulls: only non-delivered orders should lack a delivery date
SELECT order_status,
       COUNT(*) AS n,
       SUM(CASE WHEN order_delivered_customer_date IS NULL THEN 1 ELSE 0 END) AS null_delivery
FROM orders
GROUP BY order_status;
