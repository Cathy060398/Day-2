import pandas as pd
from sqlalchemy import create_engine

engine=create_engine("postgresql+psycopg2://postgres:postgres@localhost:5432/ETL Load")

def extract():
    return pd.read_csv("employee.csv")
def transform(df):
    df["salary"]=df["salary"].fillna(0)
    return df
def load(df):
    df.to_sql("employee",engine,if_exists="replace",index=False)
    return df

df=extract()
df=transform(df)
df=load(df)