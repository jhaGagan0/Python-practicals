print("Gagan jha")
print("E.no.-03217702024")
print()

source = "source.txt"
destination = "copy.txt"
with open(source, 'r') as f1, open(destination, 'w') as f2:
    f2.write(f1.read())
print("File copied successfully.")
