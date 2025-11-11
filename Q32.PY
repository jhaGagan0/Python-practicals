print("Gagan jha")
print("E.no.-03217702024")
print()

lst = [2, 4, 6, 8, 10]
x = int(input("Enter number to search: "))
found = False
for i in range(len(lst)):
    if lst[i] == x:
        found = True
        print("Element found at index", i)
        break
if not found:
    print("Element not found")
