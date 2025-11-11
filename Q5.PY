print("Gagan jha")
print("E.no.-03217702024")
print()

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

n = int(input("Enter n: "))
count = 0
num = 2
total = 0
while count < n:
    if is_prime(num):
        total += num
        count += 1
    num += 1
print("Sum of first", n, "prime numbers:", total)
