"""
product.py
-----------
Handles Product operations.
"""

class Product:

    def __init__(self, product_id, product_name, price, quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return (f"ID: {self.product_id} | "
                f"Name: {self.product_name} | "
                f"Price: {self.price} | "
                f"Quantity: {self.quantity}")


# ---------------------------------------------------
# View All Products
# ---------------------------------------------------

def get_all_products(connection):

    products = []

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT PRODUCT_ID,
                   PRODUCT_NAME,
                   PRICE,
                   QUANTITY
            FROM PRODUCT
            ORDER BY PRODUCT_ID
        """)

        rows = cursor.fetchall()

        for row in rows:
            products.append(
                Product(
                    row[0],
                    row[1],
                    row[2],
                    row[3]
                )
            )

        cursor.close()

    except Exception as e:
        print("Error :", e)

    return products


def add_product_db(connection, product_id, product_name, price, quantity):
    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO PRODUCT
            (PRODUCT_ID, PRODUCT_NAME, PRICE, QUANTITY)
            VALUES (:1, :2, :3, :4)
        """, (product_id, product_name, price, quantity))

        connection.commit()
        cursor.close()

        return True

    except Exception as e:
        print("Error:", e)
        return False
# ---------------------------------------------------
# Add Product
# ---------------------------------------------------

def add_product(connection):

    try:

        product_id = int(input("Enter Product ID : "))
        product_name = input("Enter Product Name : ")
        price = float(input("Enter Price : "))
        quantity = int(input("Enter Quantity : "))

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO PRODUCT
            VALUES(:1,:2,:3,:4)
        """,
        (product_id,
         product_name,
         price,
         quantity))

        connection.commit()

        cursor.close()

        print("\nProduct Added Successfully.")

    except Exception as e:
        print("Error :", e)


# ---------------------------------------------------
# Update Product
# ---------------------------------------------------

def update_product(connection):

    try:

        product_id = int(input("Enter Product ID : "))
        price = float(input("Enter New Price : "))
        quantity = int(input("Enter New Quantity : "))

        cursor = connection.cursor()

        cursor.execute("""
            UPDATE PRODUCT
            SET PRICE=:1,
                QUANTITY=:2
            WHERE PRODUCT_ID=:3
        """,
        (price,
         quantity,
         product_id))

        connection.commit()

        cursor.close()

        print("\nProduct Updated Successfully.")

    except Exception as e:
        print("Error :", e)


# ---------------------------------------------------
# Delete Product
# ---------------------------------------------------

def delete_product(connection):

    try:

        product_id = int(input("Enter Product ID : "))

        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM PRODUCT
            WHERE PRODUCT_ID=:1
        """,
        (product_id,))

        connection.commit()

        cursor.close()

        print("\nProduct Deleted Successfully.")

    except Exception as e:
        print("Error :", e)

def get_total_products(connection):

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM PRODUCT
        """)

        total = cursor.fetchone()[0]

        cursor.close()

        return total

    except Exception as e:
        print("Error :", e)
        return 0

def update_product_db(connection, product_id, price, quantity):

    try:

        cursor = connection.cursor()

        cursor.execute("""
            UPDATE PRODUCT
            SET PRICE = :1,
                QUANTITY = :2
            WHERE PRODUCT_ID = :3
        """, (price, quantity, product_id))

        connection.commit()

        cursor.close()

        return True

    except Exception as e:
        print("Error:", e)
        return False
    
def delete_product_db(connection, product_id):
    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM PRODUCT
            WHERE PRODUCT_ID = :1
        """, (product_id,))

        connection.commit()

        deleted = cursor.rowcount

        cursor.close()

        return deleted > 0

    except Exception as e:
        print("Error:", e)
        return False
    
def search_product_db(connection, product_name):

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT PRODUCT_ID,
                   PRODUCT_NAME,
                   PRICE,
                   QUANTITY
            FROM PRODUCT
            WHERE UPPER(PRODUCT_NAME) LIKE UPPER(:1)
            ORDER BY PRODUCT_ID
        """, ('%' + product_name + '%',))

        rows = cursor.fetchall()

        cursor.close()

        return rows

    except Exception as e:
        print("Error:", e)
        return []
    


# ---------------------------------------------------
# Search Product
# ---------------------------------------------------
def search_product_db(connection, product_name):

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT PRODUCT_ID,
                   PRODUCT_NAME,
                   PRICE,
                   QUANTITY
            FROM PRODUCT
            WHERE UPPER(PRODUCT_NAME)
            LIKE UPPER(:1)
            ORDER BY PRODUCT_ID
        """, ('%' + product_name + '%',))

        rows = cursor.fetchall()

        cursor.close()

        return rows

    except Exception as e:
        print("Error:", e)
        return []


# ---------------------------------------------------
# Total Inventory Value
# ---------------------------------------------------

def get_inventory_value(connection):

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT NVL(SUM(PRICE * QUANTITY),0)
            FROM PRODUCT
        """)

        total = cursor.fetchone()[0]

        cursor.close()

        return total

    except Exception as e:
        print("Error :", e)
        return 0
# ---------------------------------------------------
# Low Stock Report
# ---------------------------------------------------

def low_stock_products(connection):

    try:

        limit = int(input("Enter Stock Limit : "))

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM PRODUCT
            WHERE QUANTITY < :1
            ORDER BY QUANTITY
        """, (limit,))

        rows = cursor.fetchall()

        print("\n========== LOW STOCK PRODUCTS ==========\n")

        if len(rows) == 0:

            print("No Low Stock Products.")

        else:

            for row in rows:

                print("ID       :", row[0])
                print("Name     :", row[1])
                print("Price    :", row[2])
                print("Quantity :", row[3])
                print("-"*35)

        cursor.close()

    except Exception as e:
        print("Error :", e)