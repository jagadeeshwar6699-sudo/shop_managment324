from database.connection import get_connection

connection = get_connection()

if connection:

    cursor = connection.cursor()

    cursor.execute("SELECT SYS_CONTEXT('USERENV','CON_NAME') FROM dual")
    print("Container:", cursor.fetchone()[0])

    cursor.execute("SELECT USER FROM dual")
    print("User:", cursor.fetchone()[0])

    print("\nTables:")

    cursor.execute("SELECT table_name FROM user_tables ORDER BY table_name")

    for row in cursor.fetchall():
        print(row[0])

    cursor.close()
    connection.close()

else:
    print("Connection Failed")