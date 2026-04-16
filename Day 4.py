import pandas as pd
import logging
from pandas.core.groupby import groupby

df=pd.read_csv("employee.csv")

invalid_salary=df[df["salary"]<=20000]
if not invalid_salary.empty:
    print("Business rule violation detected")
    print(invalid_salary)

logging.basicConfig(level=logging.INFO)

if invalid_salary.empty:
    print("All records passed validation")
else:
    logging.warning("Invalid salary record present")

# print(df)
#
# avg_salary_city=df.groupby("city").salary.mean()
# print(avg_salary_city)
#
# count_emp_city=df.groupby("city").id.count()
# print(count_emp_city)
#
# mul_agg=df.groupby("city").agg(
#     max_salary=("salary","max"),
#     count_emp=("id","sum"),
#     min_salary=("salary","min"),
#     mean_salary=("salary","mean")
# )
#
# print(mul_agg)

