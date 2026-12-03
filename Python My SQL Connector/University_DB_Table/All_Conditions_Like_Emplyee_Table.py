
import mysql.connector
from mysql.connector import Error

try:
    # Connect Python to MySQL database
    connection = mysql.connector.connect(
        host="localhost",          # MySQL server name
        user="root",               # MySQL username
        password="your_mysql_password",        # MySQL password
        database="university_db"   # Database name
    )

    if connection.is_connected():  # Check database connection
        print("Database Connected Successfully!")

    cursor = connection.cursor()   # Create cursor to execute SQL queries

    while True:                    # Repeat menu until user exits

        print("\n UNIVERSITY DATABASE ")
        print("1. Show All Tables")
        print("2. Show All Databases")
        print("3. Execute SQL Query")
        print("4. Insert Student Details")
        print("5. Update Student Details")
        print("6. Find Students by City")
        print("7. Display Students Using ORDER BY")
        print("8. Display Student Course Details Using JOIN")
        print("9. Display All Data from All Tables")
        print("10. Exit")

        choice = input("\nEnter Your Choice: ")  # Accept user's choice

        # Q1. Write a Python program to display all tables in the University Database.
        if choice == "1":

            cursor.execute("SHOW TABLES")  # Execute query to show tables

            print("\nTables in University Database:")

            for table in cursor.fetchall():  # Fetch all table names
                print(table)                 # Display table names

        # Q2. Write a Python program to display all databases available in MySQL.
        elif choice == "2":

            cursor.execute("SHOW DATABASES")  # Execute query to show databases

            print("\nAvailable Databases:")

            for database in cursor.fetchall():  # Fetch all database names
                print(database)                 # Display database names

        # Q3. Write a Python program to accept an SQL query from the user and execute it.
        elif choice == "3":

            query = input("\nEnter SQL Query: ")  # Accept SQL query from user

            cursor.execute(query)  # Execute entered SQL query

            if cursor.description:  # Check whether query returns data

                print("\nQuery Result:")

                for data in cursor.fetchall():  # Fetch all query results
                    print(data)                 # Display query results

            else:
                connection.commit()  # Save INSERT, UPDATE or DELETE changes
                print("Query Executed Successfully!")
                print("Rows Affected:", cursor.rowcount)  # Display affected rows

        # Q4. Write a Python program to insert student details into the Student table.
        elif choice == "4":

            student_id = int(input("Enter Student ID: "))  # Accept student ID
            student_name = input("Enter Student Name: ")   # Accept student name
            gender = input("Enter Gender (male/female): ") # Accept gender
            city = input("Enter City: ")                   # Accept city
            dep_id = int(input("Enter Department ID: "))   # Accept department ID
            year = int(input("Enter Admission Year: "))    # Accept admission year

            query = """
            INSERT INTO Student
            (student_id, student_name, gender, city, dep_id, admission_year)
            VALUES (%s, %s, %s, %s, %s, %s)
            """  # SQL query to insert student details

            values = (student_id, student_name, gender, city, dep_id, year)
            # Store user-entered values in a tuple

            cursor.execute(query, values)  # Execute INSERT query
            connection.commit()             # Save inserted record

            print("Student Inserted Successfully!")

        # Q5. Write a Python program to update the city of a student using student ID.
        elif choice == "5":

            student_id = int(input("Enter Student ID: "))  # Accept student ID
            city = input("Enter New City: ")               # Accept new city

            query = """
            UPDATE Student
            SET city = %s
            WHERE student_id = %s
            """  # SQL query to update student city

            values = (city, student_id)  # Store new city and student ID

            cursor.execute(query, values)  # Execute UPDATE query
            connection.commit()             # Save updated record

            if cursor.rowcount > 0:  # Check whether any row was changed
                print("Student Details Updated Successfully!")
            else:
                print("Student Not Found or No Changes Made!")

        # Q6. Write a Python program to find students according to their city.
        elif choice == "6":

            city = input("Enter City Name: ")  # Accept city name from user

            query = """
            SELECT student_id, student_name, city
            FROM Student
            WHERE city = %s
            """  # SQL query to find students by city

            cursor.execute(query, (city,))  # Execute query with city value

            result = cursor.fetchall()  # Fetch matching student records

            print("\nStudent ID | Student Name | City")

            for data in result:  # Read each matching student record
                print(data)      # Display student details

            if not result:       # Check whether no records were found
                print("No Students Found!")

        # Q7. Write a Python program to display student details in ascending order using ORDER BY.
        elif choice == "7":

            query = """
            SELECT student_id, student_name, city
            FROM Student
            ORDER BY student_name ASC
            """  # SQL query to arrange students alphabetically

            cursor.execute(query)  # Execute ORDER BY query

            print("\nStudents in Alphabetical Order:")

            for data in cursor.fetchall():  # Fetch sorted student records
                print(data)                 # Display sorted records

        # Q8. Write a Python program to display student name, course name and marks using JOIN.
        elif choice == "8":

            query = """
            SELECT s.student_name, c.course_name, e.marks
            FROM Student s
            JOIN Enrollments e
            ON s.student_id = e.student_id
            JOIN Courses c
            ON e.course_id = c.course_id
            """  # SQL query to join Student, Enrollments and Courses tables

            cursor.execute(query)  # Execute JOIN query

            print("\nStudent Name | Course Name | Marks")
            print("-" * 50)       # Print a separator line

            for data in cursor.fetchall():  # Fetch joined records
                print(data)                 # Display student, course and marks

        # Q9. Write a Python program to display all records from all tables.
        elif choice == "9":

            tables = ["Department", "Student", "Courses", "Enrollments"]
            # Store all table names in a list

            for table in tables:

                print("\nData from", table, "Table")
                print("-" * 50)

                cursor.execute("SELECT * FROM " + table)
                # Execute SELECT query for each table

                for data in cursor.fetchall():
                    print(data)  # Display all records

        # Q10. Write a Python program to exit from the University Database menu.
        elif choice == "10":

            print("Thank You!")  # Display exit message
            break                # Stop the while loop

        else:
            print("Invalid Choice! Please Enter 1 to 10.")  # Handle wrong choice

    cursor.close()  # Close cursor after completing operations

except Error as e:
    print("MySQL Error:", e)  # Display MySQL errors

except ValueError:
    print("Please Enter Valid Input!")  # Handle invalid integer input

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()  # Close database connection
        print("\nDatabase Connection Closed!")
