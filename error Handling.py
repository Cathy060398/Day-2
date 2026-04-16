import pandas as pd
from numpy.ma.core import append
from sqlalchemy import create_engine, except_
import logging

logging.basicConfig(level=logging.INFO)

try:
    logging.info("ETL Pipeline started")
    #Extract
    logging.info("Step 1: Extract started")
    df=pd.read_csv("employee.csv")
    logging.info(f"Total records extracted: {len(df)}")

    #Transform
    logging.info("Step 2: Data cleaning started")
    df["salary"]=df["salary"].fillna(0)
    logging.info(f"Null salary count: {df['salary'].isnull().sum()}")
    #Load
    logging.info("Data Loading Started")
    engine=create_engine("postgresql+psycopg2://postgres:postgres@localhost:5432/ETL Load")
    df.to_sql("emp_error",engine,if_exists="replace",index=False)

    logging.info("ETL executed successfully")


except FileNotFoundError:
    logging.error("File Not Found")
except Exception as e:(
    logging.error(f"ETL failed due to error:{e}"))