print("Gagan jha")
print("E.no.-03217702024")
print()

list1 = [1, 2, 3]
list2 = [3, 4, 5]
combined = list(set(list1 + list2))
print("Combined:", combined)
nums = [10, 20, 4, 45, 99]
print("Second largest:", sorted(list(set(nums)))[-2])
rev = []
for i in range(len(nums)-1, -1, -1):
    rev.append(nums[i])
print("Reversed:", rev)
x = int(input("Enter number to search: "))
print("Found" if x in nums else "Not found")
nested = [[1, 2], [3, 4, [5, 6]], 7]
flat = []
def flatten(lst):
    for i in lst:
        if isinstance(i, list):
            flatten(i)
        else:
            flat.append(i)
flatten(nested)
print("Flattened:", flat)
