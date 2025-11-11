print("Gagan jha")
print("E.no.-03217702024")
print()

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll)

s = Student("Gagan", 101)
s.display()
