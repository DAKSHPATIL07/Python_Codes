# Create Database and Table using Python in VS Code
# The created database and table will automatically be visible in My Workbench SQL.
# in MySQL Workbench because both use the same MySQL server.
import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    # Connect Python to MySQL server
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_mysql_password"
    )

    print("Connected Successfully!")

    # Create cursor to execute SQL queries
    cursor = connection.cursor()

    # Create StudentDB database
    newdb = "CREATE DATABASE IF NOT EXISTS StudentDB"
    cursor.execute(newdb)

    print("Database Created Successfully!")

    # Select StudentDB database
    cursor.execute("USE StudentDB")

    # Create Rockets table
    newtable = """
    CREATE TABLE IF NOT EXISTS Rockets (
        Rocket_ID INT AUTO_INCREMENT PRIMARY KEY,
        Rocket_Name VARCHAR(255)
    )
    """

    cursor.execute(newtable)

    # Save database changes
    connection.commit()

    print("Rockets Table Created Successfully!")

except Error as e:
    print("Error Occurred:", e)

finally:
    # Close cursor
    if cursor is not None:
        cursor.close()

    # Close database connection
    if connection is not None and connection.is_connected():
        connection.close()

    print("MySQL Connection is Closed!")

    
