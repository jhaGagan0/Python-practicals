print("Gagan jha")
print("E.no.-03217702024")
print()

import csv
with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Name", "Roll", "Marks"])
    w.writerow(["Gagan", 101, 89])
    w.writerow(["Ravi", 102, 76])

with open("students.csv", "r") as f:
    for row in csv.reader(f):
        print(row)
