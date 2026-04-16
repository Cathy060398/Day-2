import csv

with open("employee.csv","r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["salary"] == "":
            print("Missing salary for", row["name"])
