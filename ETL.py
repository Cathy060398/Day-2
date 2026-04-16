import pandas as pd
import logging

#Extract
df =pd.read_csv("employee.csv")
print(df)

#Clean
df["salary"]=df["salary"].fillna(0)
print(df)

#validate
invalid=df[df["salary"]<=0]
if not invalid.empty:
    print("Invalid Records detected")
    print(invalid)

#logging
logging.basicConfig(level=logging.INFO)

if invalid.empty:
    logging.info("All Records passed validation ")
else:
    logging.warning("Records Detected")


#Transform
city_summary=df.groupby("city").agg(
    Total_Count=("id","count"),
    max_salary=("salary","max"),
    min_salary=("salary","min")
)
print(city_summary)

#Load

city_summary.to_csv("Updated.csv")

print("ETL pipeline executed successfully")