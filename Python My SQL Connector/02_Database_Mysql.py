# Database connection and data retrieval script
import os
import mysql.connector
from mysql.connector import Error

try:
    # Connect Python with MySQL database
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD", ""),
        database="employeedb"
    )

    print("Database Connected Successfully!")

    # Create cursor to execute SQL queries
    cursor = connection.cursor()

    # Fetch all table names from database
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()

    # Loop through each table
    for table in tables:

        # Get table name
        table_name = table[0]

        print("\n", table_name, "")

        # Fetch all rows and columns from current table
        cursor.execute(f"SELECT * FROM `{table_name}`")

        # Get column names from table
        columns = [col[0] for col in cursor.description]

        # Display column names
        print(" | ".join(columns))
        print("-" * 60)

        # Fetch all records from table
        rows = cursor.fetchall()

        # Display each row
        for row in rows:
            print(" | ".join(str(value) for value in row))

        # Check whether table is empty
        if not rows:
            print("No data found!")

    # Close cursor
    cursor.close()

except Error as e:
    # Display database errors
    print("Error:", e)

finally:
    # Close database connection
    if 'connection' in locals() and connection.is_connected():
        connection.close()
        print("\nDatabase Connection Closed!")