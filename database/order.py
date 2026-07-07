"""
order.py
---------
Handles Order operations.
"""


class Order:

    def __init__(self, order_id, product_id, order_qty, order_date):
        self.order_id = order_id
        self.product_id = product_id
        self.order_qty = order_qty
        self.order_date = order_date

    def __str__(self):
        return (f"Order ID: {self.order_id} | "
                f"Product ID: {self.product_id} | "
                f"Quantity: {self.order_qty} | "
                f"Date: {self.order_date}")


# ---------------------------------------------------
# View All Orders
# ---------------------------------------------------

def get_all_orders(connection):

    orders = []

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT ORDER_ID,
                   PRODUCT_ID,
                   ORDER_QTY,
                   ORDER_DATE
            FROM ORDERS
            ORDER BY ORDER_ID
        """)

        rows = cursor.fetchall()

        for row in rows:

            orders.append(
                Order(
                    row[0],
                    row[1],
                    row[2],
                    row[3]
                )
            )

        cursor.close()

    except Exception as e:
        print("Error :", e)

    return orders

def get_total_orders(connection):

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM ORDERS
        """)

        total = cursor.fetchone()[0]

        cursor.close()

        return total

    except Exception as e:
        print("Error :", e)
        return 0
# ---------------------------------------------------
# Order Report
# ---------------------------------------------------

def order_report(connection):

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                O.ORDER_ID,
                P.PRODUCT_NAME,
                O.ORDER_QTY,
                P.PRICE,
                O.ORDER_DATE
            FROM ORDERS O
            JOIN PRODUCT P
            ON O.PRODUCT_ID = P.PRODUCT_ID
            ORDER BY O.ORDER_ID
        """)

        rows = cursor.fetchall()

        print("\n========== ORDER REPORT ==========\n")

        if len(rows) == 0:
            print("No Orders Found.")
        else:

            for row in rows:

                print("Order ID     :", row[0])
                print("Product Name :", row[1])
                print("Quantity     :", row[2])
                print("Price        :", row[3])
                print("Order Date   :", row[4])
                print("-" * 40)

        cursor.close()

    except Exception as e:
        print("Error :", e)