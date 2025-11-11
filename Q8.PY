print("Gagan jha")
print("E.no.-03217702024")
print()

def modify(lst):
    lst = lst.copy()
    lst.append(99)
    print("Inside function:", lst)

a = [1, 2, 3]
modify(a)
print("Outside function:", a)
