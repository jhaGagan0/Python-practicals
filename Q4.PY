print("Gagan jha")
print("E.no.-03217702024")
print()

n = int(input("Enter number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
