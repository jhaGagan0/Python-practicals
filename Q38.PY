print("Gagan jha")
print("E.no.-03217702024")
print()

# module-1.py
def show_module():
    print("This is module-1")

# module-2.py
def show_module():
    print("This is module-2")

# main.py
from module_1 import show_module as m1
from module_2 import show_module as m2
m1()
m2()
