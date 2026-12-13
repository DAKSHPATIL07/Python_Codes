from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "mysql+pymysql://root:your_mysql_password@localhost"

engine = create_engine(DATABASE_URL)

# Create database if it does not exist
with engine.connect() as connection:
    connection.execute(text("CREATE DATABASE IF NOT EXISTS employeedb"))
    connection.commit()
    print("Database Created Successfully!")


# Connect to employeedb
DATABASE_URL = "mysql+pymysql://root:your_mysql_password@localhost/employeedb"

engine = create_engine(DATABASE_URL)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base = declarative_base()

print("Connected Database: employeedb")