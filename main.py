"""
main.py
--------
Shop Management System
"""

import xml.etree.ElementTree as ET

from database.connection import get_connection, close_connection

from database.product import (
    get_all_products,
    add_product,
    update_product,
    delete_product,
    search_product,
    total_inventory_value,
    low_stock_products
)

from database.order import (
    get_all_orders,
    order_report
)


# ----------------------------------------
# Display Products
# ----------------------------------------

def view_products(connection):

    products = get_all_products(connection)

    print("\n========== PRODUCT LIST ==========\n")

    if len(products) == 0:
        print("No Products Found.")

    else:

        for product in products:
            print(product)


# ----------------------------------------
# Display Orders
# ----------------------------------------

def view_orders(connection):

    orders = get_all_orders(connection)

    print("\n========== ORDER LIST ==========\n")

    if len(orders) == 0:
        print("No Orders Found.")

    else:

        for order in orders:
            print(order)


# ----------------------------------------
# Generate XML
# ----------------------------------------

def generate_xml(connection):

    products = get_all_products(connection)
    orders = get_all_orders(connection)

    root = ET.Element("Shop")

    # Products
    products_element = ET.SubElement(root, "Products")

    for p in products:

        product = ET.SubElement(products_element, "Product")

        ET.SubElement(product, "ProductID").text = str(p.product_id)
        ET.SubElement(product, "ProductName").text = p.product_name
        ET.SubElement(product, "Price").text = str(p.price)
        ET.SubElement(product, "Quantity").text = str(p.quantity)

    # Orders
    orders_element = ET.SubElement(root, "Orders")

    for o in orders:

        order = ET.SubElement(orders_element, "Order")

        ET.SubElement(order, "OrderID").text = str(o.order_id)
        ET.SubElement(order, "ProductID").text = str(o.product_id)
        ET.SubElement(order, "OrderQty").text = str(o.order_qty)
        ET.SubElement(order, "OrderDate").text = str(o.order_date)

    tree = ET.ElementTree(root)

    ET.indent(tree, space="    ")

    with open("xml/shop.xml", "wb") as file:

        file.write(b'<?xml version="1.0" encoding="UTF-8"?>\n')
        file.write(b'<?xml-stylesheet type="text/xsl" href="shop.xsl"?>\n')

        tree.write(file, encoding="utf-8")

    print("\nXML Generated Successfully.")


# ----------------------------------------
# Main Program
# ----------------------------------------

def main():

    connection = get_connection()

    if connection is None:
        return

    while True:

        print("\n")
        print("=" * 40)
        print("     SHOP MANAGEMENT SYSTEM")
        print("=" * 40)

        print("1. View Products")
        print("2. View Orders")
        print("3. Add Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Search Product")
        print("7. Total Inventory Value")
        print("8. Order Report")
        print("9. Generate XML")
        print("10. Exit")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            view_products(connection)

        elif choice == "2":
            view_orders(connection)

        elif choice == "3":
            add_product(connection)

        elif choice == "4":
            update_product(connection)

        elif choice == "5":
            delete_product(connection)

        elif choice == "6":
            search_product(connection)

        elif choice == "7":
            total_inventory_value(connection)

        elif choice == "8":
            order_report(connection)

        elif choice == "9":
            low_stock_products(connection)

        elif choice == "10":
            generate_xml(connection)

        elif choice == "11":
            print("\nThank You!")
            break

        else:

            print("\nInvalid Choice.")

    close_connection(connection)


if __name__ == "__main__":
    main()