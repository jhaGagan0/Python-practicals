print("Gagan jha")
print("E.no.-03217702024")
print()

# submodule.py
def show_submodule():
    print("This is submodule inside subpackage")

# main.py
from subpackage.submodule import show_submodule
show_submodule()
