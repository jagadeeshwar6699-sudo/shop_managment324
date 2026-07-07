# Shop Management System

A simple beginner-friendly **Shop Management System** built with:
- **Python** (backend logic)
- **Oracle Database** (data storage, via the official `oracledb` library)
- **XML** (data export)
- **XSL** (displaying the XML as HTML tables in a browser)

This project is designed as a college mini-project — no frameworks,
no advanced patterns, just plain, readable Python.

---

## Project Structure

```
ShopManagement/
│
├── database/
│   ├── connection.py   -> connects to Oracle DB
│   ├── product.py      -> Product class + read products
│   └── order.py        -> Order class + read orders
│
├── xml/
│   ├── shop.xml         -> generated XML data (sample included)
│   └── shop.xsl         -> XSLT stylesheet to view XML as HTML
│
├── sql/
│   ├── create_tables.sql -> creates PRODUCT and ORDERS tables
│   ├── insert_data.sql   -> inserts sample records
│   └── queries.sql       -> reusable SQL queries
│
├── main.py              -> program entry point
├── requirements.txt
└── README.md
```

---

## Setup Steps

### 1. Install Python requirements
```
pip install -r requirements.txt
```

### 2. Create the database tables
Open `sql/create_tables.sql` in Oracle SQL Developer (or SQL*Plus) and run it.
Then run `sql/insert_data.sql` to insert sample records.

### 3. Configure your database connection
Open `database/connection.py` and edit the top section:

```python
DB_USER = "your_username"
DB_PASSWORD = "ENTER_PASSWORD_HERE"
DB_DSN = "localhost:1521/XEPDB1"
```

- `DB_USER` – your Oracle username (the schema/user you log in as in SQL Developer).
- `DB_PASSWORD` – your real Oracle password. **oracledb (in default "thin" mode)
  always needs a real password** — it cannot reuse the password saved inside
  SQL Developer, even if SQL Developer logs you in automatically.
- `DB_DSN` – the connection string, usually `host:port/service_name`.
  You can see the exact host/port/service name in your SQL Developer
  connection details.

> If your database account uses **OS/External Authentication** (truly no
> password), see the extra comments inside `connection.py` — that setup
> needs the "thick" mode of oracledb plus Oracle Instant Client installed.

### 4. Run the program
From the `ShopManagement` folder:
```
python main.py
```

This will:
1. Connect to the Oracle database.
2. Print all products and orders in the terminal.
3. Generate `xml/shop.xml` with the latest data.

### 5. View the XML/XSL output
Open `xml/shop.xml` in a web browser (Chrome, Edge, or Firefox).
The browser will apply `shop.xsl` automatically and show two
neatly formatted HTML tables: Products and Orders.

---

## Notes
- All SQL statements used by the app are kept in the `sql/` folder
  so they're easy to find, read, and modify.
- Basic `try/except` error handling is included for the database
  connection and for the SQL queries, so errors print a clear
  message instead of crashing with a long traceback.
- This project intentionally avoids ORMs, frameworks, and advanced
  design patterns to stay beginner-friendly.
