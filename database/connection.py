"""
connection.py
-------------
Handles Oracle Database connection.
"""

import oracledb

# ==========================
# Database Configuration
# ==========================

DB_USER = "SYSTEM"
DB_PASSWORD = "y24cs324"      # Change if your password is different

HOST = "localhost"
PORT = 1521
SERVICE_NAME = "xepdb1"

# ==========================
# Connect to Oracle
# ==========================

def get_connection():
    """Creates and returns a connection to the Oracle Database."""

    try:
        connection = oracledb.connect(
            user=DB_USER,
            password=DB_PASSWORD,
            host=HOST,
            port=PORT,
            service_name=SERVICE_NAME
        )

        print("===================================")
        print(" Database Connection Successful!")
        print("===================================")

        return connection

    except oracledb.DatabaseError as e:

        error = e.args[0]

        print("===================================")
        print(" Database Connection Failed!")
        print("===================================")
        print("Oracle Error:", error.message)

        return None

    except Exception as e:

        print("Unexpected Error:", e)
        return None


# ==========================
# Close Connection
# ==========================

def close_connection(connection):
    """Safely closes the database connection."""

    if connection is not None:
        try:
            connection.close()
            print("Database connection closed.")
        except Exception as e:
            print("Error while closing connection:", e)