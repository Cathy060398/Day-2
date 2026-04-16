import pandas as pd
from sqlalchemy import create_engine,text
import logging

engine=create_engine("postgresql+psycopg2://postgres:postgres@localhost:5432/ETL Load")

#Read
df=pd.read_csv("employee.csv")
#Clean
df["salary"]=df["salary"].fillna(0)
logging.basicConfig(level=logging.INFO)
logging.info("ETL job started")

#Incremental Data
# Example: simulate loading only records with id > 4
incremental_data = df[df["id"] > 1]

existing_id_query="SELECT id from employee_incremental"
existing_id=pd.read_sql(existing_id_query,engine)
if not existing_id.empty:
    final_df=incremental_data[~incremental_data["id"].isin(existing_id["id"])]
    final_df.to_sql("employee_incremental",engine,if_exists="append",index=False)
    print("Incremented Data in DB")
else:
    logging.warning("No Data to update")

logging.info("ETL Loaded Data")
print("Data Loaded successfully into postgresql")

