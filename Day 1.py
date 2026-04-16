
employees = [
    {"id": 1, "name": "Ravi", "salary": 30000, "city": "Chennai"},
    {"id": 2, "name": "Anita", "salary": 60000, "city": "Bangalore"},
    {"id": 3, "name": "Suresh", "salary": 55000, "city": "Chennai"},
    {"id": 4, "name": "Meena", "salary": 45000, "city": "Hyderabad"},
    {"id": 5, "name": "Reena", "salary": 0, "city": "Hyderabad"}
]

for emp in employees:
    if emp["salary"] > 40000 :
        print(emp["name"],emp["salary"])
    if emp["salary"] <= 0 :
        print (emp["salary"],"Invalid salary")