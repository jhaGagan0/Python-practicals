print("Gagan jha")
print("E.no.-03217702024")
print()

import pickle
employees = [{"id": 1, "name": "Gagan"}, {"id": 2, "name": "Ravi"}]
with open("emp.dat", "wb") as f:
    pickle.dump(employees, f)
with open("emp.dat", "rb") as f:
    data = pickle.load(f)
eid = int(input("Enter employee id: "))
found = False
for e in data:
    if e["id"] == eid:
        print("Record found:", e)
        found = True
        break
if not found:
    print("Record not found")
