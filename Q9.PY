print("Gagan jha")
print("E.no.-03217702024")
print()

def binary_search(lst, low, high, x):
    if high >= low:
        mid = (low + high) // 2
        if lst[mid] == x:
            return mid
        elif lst[mid] > x:
            return binary_search(lst, low, mid - 1, x)
        else:
            return binary_search(lst, mid + 1, high, x)
    else:
        return -1

lst = sorted([2, 4, 6, 8, 10, 12])
x = int(input("Enter number to search: "))
result = binary_search(lst, 0, len(lst) - 1, x)
if result != -1:
    print("Found at index:", result)
else:
    print("Not found")
