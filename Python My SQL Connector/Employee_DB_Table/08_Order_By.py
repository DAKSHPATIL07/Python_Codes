
# Import MySQL Connector
import mysql.connector
from mysql.connector import Error

try:
    # Connect Python with MySQL database
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_mysql_password",
        database="EmployeeDB"
    )

    print("Database Connected Successfully!")

    # Create cursor to execute SQL queries
    cursor = connection.cursor()

    # SQL query to display employee details
    # ORDER BY Salary ASC sorts employees from lowest salary to highest salary
    query = """
    SELECT EmployeeID, FirstName, LastName, Salary
    FROM Employees
    ORDER BY Salary ASC
    """

    # Execute ORDER BY query
    cursor.execute(query)

    # Fetch all records
    myresult = cursor.fetchall()

    # Display employee details
    print("\nEmployee Details (Salary: Low to High)")
    print("-" * 50)

    # Loop through and print each record
    for data in myresult:
        print(data)

    # Close cursor
    cursor.close()

except Error as e:
    # Display database errors
    print("Error:", e)

finally:
    # Check whether connection is active
    if 'connection' in locals() and connection.is_connected():

        # Close database connection
        connection.close()
        print("\nDatabase Connection Closed!")

        
