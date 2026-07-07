-- ===================================================
-- queries.sql
-- Common queries used by the Python application.
-- Kept here so all SQL is visible/editable in one place.
-- ===================================================

-- Get all products
SELECT PRODUCT_ID, PRODUCT_NAME, PRICE, QUANTITY FROM PRODUCT ORDER BY PRODUCT_ID;

-- Get all orders
SELECT ORDER_ID, PRODUCT_ID, ORDER_QTY, ORDER_DATE FROM ORDERS ORDER BY ORDER_ID;

-- Get a single product by id (used with a bind variable :product_id in Python)
SELECT PRODUCT_ID, PRODUCT_NAME, PRICE, QUANTITY FROM PRODUCT WHERE PRODUCT_ID = :product_id;

-- Get orders joined with product names (useful extra query)
SELECT o.ORDER_ID, p.PRODUCT_NAME, o.ORDER_QTY, o.ORDER_DATE
FROM ORDERS o
JOIN PRODUCT p ON o.PRODUCT_ID = p.PRODUCT_ID
ORDER BY o.ORDER_ID;x`
