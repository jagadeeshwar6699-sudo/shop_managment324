-- ===================================================
-- create_tables.sql
-- Creates the PRODUCT and ORDERS tables for the
-- Shop Management System.
-- ===================================================

-- Drop old tables first (only if they already exist)
-- This makes it safe to re-run the script during testing.
BEGIN
   EXECUTE IMMEDIATE 'DROP TABLE ORDERS';
EXCEPTION
   WHEN OTHERS THEN NULL; -- ignore error if table does not exist
END;
/

BEGIN
   EXECUTE IMMEDIATE 'DROP TABLE PRODUCT';
EXCEPTION
   WHEN OTHERS THEN NULL;
END;
/

-- ---------------------------------------------------
-- PRODUCT table: stores basic product information
-- ---------------------------------------------------
CREATE TABLE PRODUCT (
    PRODUCT_ID     NUMBER PRIMARY KEY,
    PRODUCT_NAME   VARCHAR2(100) NOT NULL,
    PRICE          NUMBER(10, 2) NOT NULL,
    QUANTITY       NUMBER DEFAULT 0
);

-- ---------------------------------------------------
-- ORDERS table: stores orders placed for products
-- PRODUCT_ID is a foreign key linking to PRODUCT table
-- ---------------------------------------------------
CREATE TABLE ORDERS (
    ORDER_ID       NUMBER PRIMARY KEY,
    PRODUCT_ID     NUMBER NOT NULL,
    ORDER_QTY      NUMBER NOT NULL,
    ORDER_DATE     DATE DEFAULT SYSDATE,
    CONSTRAINT fk_product
        FOREIGN KEY (PRODUCT_ID)
        REFERENCES PRODUCT (PRODUCT_ID)
);
