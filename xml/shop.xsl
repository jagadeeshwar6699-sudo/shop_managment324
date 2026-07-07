<?xml version="1.0" encoding="UTF-8"?>
<!--
  shop.xsl
  ---------
  A simple XSLT stylesheet that transforms shop.xml into
  an HTML page with two tables: Products and Orders.
  Open shop.xml in a web browser (Chrome/Edge/Firefox) to see this in action.
-->
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

  <xsl:output method="html" indent="yes"/>

  <xsl:template match="/Shop">
    <html>
      <head>
        <title>Shop Management System</title>
        <style>
          body { font-family: Arial, sans-serif; margin: 30px; background-color: #f7f7f7; }
          h1 { color: #2c3e50; }
          h2 { color: #34495e; margin-top: 40px; }
          table { border-collapse: collapse; width: 100%; background-color: #ffffff; }
          th, td { border: 1px solid #cccccc; padding: 8px 12px; text-align: left; }
          th { background-color: #2c3e50; color: white; }
          tr:nth-child(even) { background-color: #f2f2f2; }
        </style>
      </head>
      <body>
        <h1>Shop Management System</h1>

        <!-- ================= PRODUCTS TABLE ================= -->
        <h2>Products</h2>
        <table>
          <tr>
            <th>Product ID</th>
            <th>Product Name</th>
            <th>Price</th>
            <th>Quantity</th>
          </tr>
          <xsl:for-each select="Products/Product">
            <tr>
              <td><xsl:value-of select="ProductID"/></td>
              <td><xsl:value-of select="ProductName"/></td>
              <td><xsl:value-of select="Price"/></td>
              <td><xsl:value-of select="Quantity"/></td>
            </tr>
          </xsl:for-each>
        </table>

        <!-- ================= ORDERS TABLE ================= -->
        <h2>Orders</h2>
        <table>
          <tr>
            <th>Order ID</th>
            <th>Product ID</th>
            <th>Order Quantity</th>
            <th>Order Date</th>
          </tr>
          <xsl:for-each select="Orders/Order">
            <tr>
              <td><xsl:value-of select="OrderID"/></td>
              <td><xsl:value-of select="ProductID"/></td>
              <td><xsl:value-of select="OrderQty"/></td>
              <td><xsl:value-of select="OrderDate"/></td>
            </tr>
          </xsl:for-each>
        </table>

      </body>
    </html>
  </xsl:template>

</xsl:stylesheet>
