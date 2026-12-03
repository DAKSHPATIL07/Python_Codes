import os
import mysql.connector
from mysql.connector import Error

try:
    # Connect Python to MySQL database
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD", ""),
        database="employeedb"
    )

    if connection.is_connected():
        print("Database Connected Successfully!")

    # Create cursor
    cursor = connection.cursor()

    # Display all tables
    cursor.execute("SHOW TABLES")

    print("Tables in Database:")

    for table in cursor.fetchall():
        print(table)

    cursor.close()

except Error as e:
    print("Error:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
        print("Database Connection Closed!")

