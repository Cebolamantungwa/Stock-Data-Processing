import sqlalchemy
from sqlalchemy import create_engine
import pandas as pd

# filepath
file_path ="C:/Users/deshin123/OneDrive/Documents/Data Projects/DataProcessor/Silver/Stock.csv"

# reading file
df = pd.read_csv(file_path)

# SQL SERVER CONFIG

server = "CEBOLOZAKHA"          
database = "StockDb"

# Windows Authentication
connection_string = (
    f"mssql+pyodbc://{server}/{database}?"
    "driver=ODBC Driver 17 for SQL Server&trusted_connection=yes"
)


# CREATE SQLALCHEMY ENGINE

try:
    engine = sqlalchemy.create_engine(connection_string)
    print("SQLAlchemy engine created successfully.")
except Exception as e:
    print(f"Error creating SQLAlchemy engine: {e}")
    raise

# CREATE SQLALCHEMY ENGINE

connection_string = (
    f"mssql+pyodbc://{server}/{database}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)

# LOAD DATA INTO SQL SERVER

table_name = "StockPrice"

try:
    df.to_sql(name=table_name, schema='dbo', con=engine, if_exists='append', index=False)

    print(f"Data successfully loaded into SQL table '{table_name}'.")
except Exception as e:
    print(f"Error loading data to SQL Server: {e}")
    raise