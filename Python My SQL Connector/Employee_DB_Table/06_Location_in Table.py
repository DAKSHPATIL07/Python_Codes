# Import MySQL Connector to connect Python with MySQL
import mysql.connector

# Import Error to handle database errors
from mysql.connector import Error

try:
    # Connect Python with MySQL database
    connection = mysql.connector.connect(
        host="localhost",       # MySQL server address
        user="root",            # MySQL username
        password="your_mysql_password",     # MySQL password
        database="EmployeeDB"   # Database name
    )

    # Display connection message
    print("Database Connected Successfully!")

    # Create cursor to execute SQL queries
    cursor = connection.cursor()

    # Write SQL query to select only Delhi location
    query = "SELECT Location FROM Departments WHERE Location = 'Delhi'"

    # Execute the SQL query
    cursor.execute(query)

    # Fetch all records returned by the query
    myresult = cursor.fetchall()

    # Loop through each record
    for data in myresult:

        # Display the location
        print(data)

    # Close the cursor
    cursor.close()

except Error as e:
    # Display error if any database problem occurs
    print("Error:", e)

finally:
    # Check whether database connection exists and is active
    if 'connection' in locals() and connection.is_connected():

        # Close the database connection
        connection.close()

        # Display connection closed message
        print("Database Connection Closed!")

        