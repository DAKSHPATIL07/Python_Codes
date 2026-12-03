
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

    # JOIN query to display employee names and project names
    query = ("""
        SELECT E.FirstName, E.LastName, P.ProjectName
        FROM Employees E
        JOIN Employee_Project EP
        ON E.EmployeeID = EP.EmployeeID
        JOIN Projects P
        ON EP.ProjectID = P.ProjectID;
    """)

    # Execute JOIN query
    cursor.execute(query)

    # Fetch all records from database
    myresult = cursor.fetchall()

    # Display employee and project details
    print("\nFirst Name | Last Name | Project Name")
    print("-" * 50)

    for data in myresult:
        print(data)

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
