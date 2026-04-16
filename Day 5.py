import pandas as pd

df=pd.read_csv("employee.csv")

#rank employee by salary

# rank_salary=df.groupby("salary").rank(method="dense",ascending=False)
# print(rank_salary)


df["salary_rank"] = df["salary"].rank(method="dense", ascending=False)
print(df)

df["city_rank"]=df.groupby("city")["salary"].rank(method="dense",ascending=False)
print(df)