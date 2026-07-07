from flask import Flask, render_template, request, redirect, url_for, flash

from database.connection import get_connection, close_connection
from database.product import (
    get_all_products,
    add_product_db,
    update_product_db,
    delete_product_db,
    search_product_db,
    get_inventory_value,
    get_total_products
)

from database.order import (
    get_all_orders,
    get_total_orders
)

app = Flask(__name__)
app.secret_key = "shopmanagement123"

@app.route("/")
def home():

    connection = get_connection()

    total_products = get_total_products(connection)

    total_orders = get_total_orders(connection)

    inventory_value = get_inventory_value(connection)

    close_connection(connection)

    return render_template(
        "dashboard.html",
        total_products=total_products,
        total_orders=total_orders,
        inventory_value=inventory_value
    )


@app.route("/products")
def products():

    connection = get_connection()

    products = get_all_products(connection)

    close_connection(connection)

    return render_template("products.html", products=products)

@app.route("/add-product", methods=["GET", "POST"])
def add_product():

    if request.method == "POST":

        product_id = request.form["product_id"]
        product_name = request.form["product_name"]
        price = request.form["price"]
        quantity = request.form["quantity"]

        connection = get_connection()

        add_product_db(
            connection,
            int(product_id),
            product_name,
            float(price),
            int(quantity)
        )

        close_connection(connection)

        flash("Product added successfully!", "success")
        return redirect(url_for("products"))

    return render_template("add_product.html")

@app.route("/update-product", methods=["GET", "POST"])
def update_product():

    if request.method == "POST":

        product_id = int(request.form["product_id"])
        price = float(request.form["price"])
        quantity = int(request.form["quantity"])

        connection = get_connection()

        update_product_db(
            connection,
            product_id,
            price,
            quantity
        )

        close_connection(connection)

        flash("Product updated successfully!", "success")
        return redirect(url_for("products"))

    return render_template("update_product.html")


@app.route("/search-product", methods=["GET", "POST"])
def search_product():

    products = []

    if request.method == "POST":

        product_name = request.form["product_name"]

        connection = get_connection()

        products = search_product_db(connection, product_name)

        close_connection(connection)

    return render_template(
        "search_product.html",
        products=products
    )



@app.route("/delete-product", methods=["GET", "POST"])
def delete_product():

    if request.method == "POST":

        product_id = int(request.form["product_id"])

        connection = get_connection()

        delete_product_db(connection, product_id)

        close_connection(connection)

        flash("Product deleted successfully!", "success")
        return redirect(url_for("products"))

    return render_template("delete_product.html")

@app.route("/orders")
def orders():

    connection = get_connection()

    orders = get_all_orders(connection)

    close_connection(connection)

    return render_template("orders.html", orders=orders)

import xml.etree.ElementTree as ET


@app.route("/generate-xml")
def generate_xml():

    connection = get_connection()

    products = get_all_products(connection)
    orders = get_all_orders(connection)

    root = ET.Element("Shop")

    products_element = ET.SubElement(root, "Products")

    for p in products:

        product = ET.SubElement(products_element, "Product")

        ET.SubElement(product, "ProductID").text = str(p.product_id)
        ET.SubElement(product, "ProductName").text = p.product_name
        ET.SubElement(product, "Price").text = str(p.price)
        ET.SubElement(product, "Quantity").text = str(p.quantity)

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

    close_connection(connection)

    return render_template("xml_generated.html")

if __name__ == "__main__":
    app.run(debug=True)