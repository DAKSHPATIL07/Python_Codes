import os
import mysql.connector
from mysql.connector import Error

try:
    # Connect to MySQL database
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_mysql_password",
        database="employeedb"
    )

    if con.is_connected():
        print("Database Connected Successfully!")

    # Create cursor
    cur = con.cursor()

    # Enter SQL query
    query = input("\nEnter Your SQL Query: ")

    # Execute query
    cur.execute(query)

    # Display result for SELECT queries
    if cur.description:
        columns = [col[0] for col in cur.description]

        print("\n" + " | ".join(columns))
        print("-" * 60)

        for row in cur.fetchall():
            print(" | ".join(str(value) for value in row))

    else:
        # Save INSERT, UPDATE and DELETE changes
        con.commit()
        print("Query Executed Successfully!")
        print("Rows Affected:", cur.rowcount)

    # Close cursor
    cur.close()

except Error as e:
    print("Error:", e)

finally:
    # Close database connection
    if 'con' in locals() and con.is_connected():
        con.close()
        print("\nDatabase Connection Closed!")

        