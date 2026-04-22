-- Customer order summary
SELECT
    customer_id,
    COUNT(order_id) AS total_orders,
    SUM(total_amount) AS total_spent
FROM orders
GROUP BY customer_id;

-- Product sales summary
SELECT
    product_id,
    SUM(quantity) AS total_quantity_sold,
    SUM(total_amount) AS total_revenue
FROM orders
GROUP BY product_id;

-- Daily sales summary
SELECT
    order_date,
    SUM(total_amount) AS daily_revenue
FROM orders
GROUP BY order_date
ORDER BY order_date;