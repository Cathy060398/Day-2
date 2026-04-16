import pandas as pd
from sqlalchemy import create_engine,text
import logging

engine=create_engine("postgresql+psycopg2://postgres:postgres@localhost:5432/ETL Load")

#Read
df=pd.read_csv("employee.csv")
#Clean
df["salary"]=df["salary"].fillna(0)
#Transform
Employee_Data=df.groupby("city").agg(
    avg_salary=("salary","mean"),
    emp_count=("id","count")
).reset_index()
print(Employee_Data)

#To avoid redundant load we can truncate bcs each run create an redundant entry in DB
with engine.connect() as conn:
    conn.execute(text("TRUNCATE TABLE city_salary_summary"))
    conn.commit()
logging.basicConfig(level=logging.INFO)

# Example: simulate loading only records with id > 4
incremental_data=df[df["id"] > 4]
print(incremental_data)
logging.info("ETL job started")

#Load DB
Employee_Data.to_sql("city_salary_summary",
                     engine,
                     if_exists="append",
                     index=False)

logging.info("ETL Loaded Data")
print("Data Loaded successfully into postgresql")

