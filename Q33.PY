print("Gagan jha")
print("E.no.-03217702024")
print()

class Person:
    def __init__(self, name):
        self.name = name
    def display(self):
        print("Name:", self.name)

class Student(Person):
    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll
    def show(self):
        self.display()
        print("Roll:", self.roll)

s = Student("Gagan", 101)
s.show()
