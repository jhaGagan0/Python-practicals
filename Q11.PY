print("Gagan jha")
print("E.no.-03217702024")
print()

lst = [1, 2, 3, 4, 5]
k = int(input("Enter positions: "))
k %= len(lst)
print("Rotated list:", lst[-k:] + lst[:-k])
