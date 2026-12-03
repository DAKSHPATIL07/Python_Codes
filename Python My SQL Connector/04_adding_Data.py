import os
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD", ""),
        database="employeedb"
    )

    if connection.is_connected():
        print("Database Connected Successfully!")

        cursor = connection.cursor()

        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        for table in tables:
            table_name = table[0]
            print("\n", table_name, "")

            cursor.execute(f"SELECT * FROM `{table_name}`")

            columns = [col[0] for col in cursor.description]
            print(" | ".join(columns))
            print("-" * 60)

            rows = cursor.fetchall()
            for row in rows:
                print(" | ".join(str(value) for value in row))

            if not rows:
                print("No data found!")

except Error as e:
    print(f"Error occurred - {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("\nDatabase Connection Closed!")