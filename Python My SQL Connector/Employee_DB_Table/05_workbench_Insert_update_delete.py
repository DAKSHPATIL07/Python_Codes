import mysql.connector
from mysql.connector import Error

try:
    # Connect Python to MySQL database
    con = mysql.connector.connect(
        host="localhost",       # MySQL server address
        user="root",             # MySQL username
        password="your_mysql_password",      # MySQL password
        database="EmployeeDB"    # Database name
    )

    # Create cursor to execute SQL queries
    cur = con.cursor()

    print("Database Connected Successfully!")

    # 1. INSERT QUERY
    # Insert new department into Departments table
    insert_query = """
    INSERT INTO Departments (DepartmentName, Location)
    VALUES (%s, %s)
    """
    # Execute insert query with values
    cur.execute(insert_query, ("Testing", "Mumbai"))

    # Save changes permanently in database
    con.commit()

    print("Department Inserted Successfully!")

    # 2. UPDATE QUERY
    # Update salary of employee whose EmployeeID is 1
    update_query = """
    UPDATE Employees
    SET Salary = %s
    WHERE EmployeeID = %s
    """

    # Execute update query with new salary and employee ID
    cur.execute(update_query, (85000, 1))

    # Save updated data
    con.commit()

    print("Employee Salary Updated Successfully!")

 # 3. DELETE QUERY
    # Delete department named Testing
    delete_query = """
    DELETE FROM Departments
    WHERE DepartmentName = %s
    """

    # Execute delete query
    cur.execute(delete_query, ("Testing",))

    # Save deletion permanently
    con.commit()

    print("Department Deleted Successfully!")

    # 4. DISPLAY EMPLOYEE DATA
    # Select all records from Employees table
    cur.execute("SELECT * FROM Employees")

    print("\nEmployee Records:")

    # Fetch and display all employee records
    for row in cur.fetchall():
        print(row)

    # Close cursor after completing queries
    cur.close()

except Error as e:
    # Display error if any MySQL problem occurs
    print("MySQL Error:", e)

finally:
    # Check whether connection exists and is active
    if 'con' in locals() and con.is_connected():

        # Close database connection
        con.close()

        print("\nConnection Closed!")




