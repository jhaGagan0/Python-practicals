print("Gagan jha")
print("E.no.-03217702024")
print()

def chunks(lst, n):
    for i in range(0, len(lst), n):
        yield lst[i:i+n]
lst = [1, 2, 3, 4, 5, 6, 7]
n = int(input("Enter chunk size: "))
print("Chunks:", list(chunks(lst, n)))
