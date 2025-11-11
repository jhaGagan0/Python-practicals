print("Gagan jha")
print("E.no.-03217702024")
print()

def add(x, y):
    return x + y

def multiply(x, y):
    return x * y

def palindrome(x):
    s = str(x)
    return s == s[::-1]

def reverse(x):
    s = str(x)
    return s[::-1]

def combine(a, b, mode):
    if mode == "list":
        return [a, b]
    elif mode == "tuple":
        return (a, b)
    elif mode == "dict":
        return {a: b}
    else:
        return None

print("1.Add 2.Multiply 3.Palindrome 4.Reverse 5.Combine")
ch = int(input("Enter choice: "))

if ch in (1, 2):
    x = input("Enter first value: ")
    y = input("Enter second value: ")
    if ch == 1:
        print("Result:", add(x, y))
    else:
        print("Result:", multiply(x, y))
elif ch == 3:
    s = input("Enter string or number: ")
    print("Palindrome:", palindrome(s))
elif ch == 4:
    s = input("Enter string or number: ")
    print("Reversed:", reverse(s))
elif ch == 5:
    a = input("Enter first value: ")
    b = input("Enter second value: ")
    m = input("Enter mode (list/tuple/dict): ")
    print("Combined:", combine(a, b, m))
else:
    print("Invalid choice")
