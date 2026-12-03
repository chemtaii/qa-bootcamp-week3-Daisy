-- =====================================================
-- DATA QUALITY CHECKS
-- =====================================================

-- RULE 1: Every order must belong to an existing customer.
-- Find orders whose customer_id does not match a customer.

SELECT o.*
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE c.id IS NULL;


-- RULE 2: No two customers should share an email address.
-- Find customers with duplicate email addresses.

SELECT *
FROM customers
WHERE email IN (
    SELECT email
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1
);


-- RULE 3: Every order item must have a quantity of at least 1.
-- Find order items with quantities below 1.

SELECT *
FROM order_items
WHERE quantity < 1;


-- RULE 4: No product should have negative stock.
-- Find products with negative stock.

SELECT *
FROM products
WHERE stock < 0;


-- RULE 5: Every order must have at least one item.
-- Find orders that have no associated order items.

SELECT o.*
FROM orders o
LEFT JOIN order_items oi ON o.id = oi.order_id
WHERE oi.order_id IS NULL;


-- =====================================================
-- STRETCH TASK
-- =====================================================

-- RULE 6: An order's total must equal the sum of
-- quantity multiplied by unit_price across its items.
-- Find orders with mismatched totals.

SELECT
    o.id AS order_id,
    o.total AS recorded_total,
    COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS calculated_total
FROM orders o
LEFT JOIN order_items oi ON o.id = oi.order_id
GROUP BY o.id, o.total
HAVING ABS(
    o.total - COALESCE(SUM(oi.quantity * oi.unit_price), 0)
) > 0.01;

-- Proving query 4 is working
-- find orders with positive quantity

SELECT *
FROM products
WHERE stock >= 0;