import pandas as pd

df=pd.read_csv("employee.csv")
##df["salary"]=df["salary"].fillna(0)
##print(df)

invalid_salary=df[df["salary"]== 20]
if not invalid_salary.empty:
    print("Record found")
    print(invalid_salary)