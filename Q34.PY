print("Gagan jha")
print("E.no.-03217702024")
print()

filename = "sample.txt"
with open(filename, 'r') as f:
    text = f.read()
words = text.split()
print("Total words:", len(words))
