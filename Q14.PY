print("Gagan jha")
print("E.no.-03217702024")
print()

t1 = (1, 2, 3.5, 4)
print(all(isinstance(i, (int, float)) for i in t1))
t1, t2 = (1, 2, 3), (4, 5, 6)
t1, t2 = t2, t1
print(t1, t2)
t = ('Python', 'is', 'fun')
print(' '.join(t))
nums = (3, 6, 2, 9, 1)
print(max(nums), min(nums))
t = (1, 2, (3, 4, 5), (6, 7))
print(t[2][1])
t = (1, 2, 3, 2, 4, 2)
print(t.count(2))
t = (5, 2, 8, 1)
print(sorted(t))
t = (1, "abc", 3.5, 4, [5, 6])
print(sum(i for i in t if isinstance(i, int)))
emp = (101, "John", "Developer", "AI Project")
print(emp[3])
n = int(input("Enter number of elements: "))
nums = tuple(int(input("Enter number: ")) for _ in range(n))
primes = tuple(x for x in nums if all(x % i for i in range(2, int(x**0.5)+1)) and x > 1)
print("Prime tuple:", primes)
print("All prime:", len(primes)==len(nums))
t1, t2 = (1,2),(3,4)
print(t1+t2)
t = (1,2,3)
print(t*3)
t = (10,20,30)
a,b,c = t
print(a,b,c)
t = (10,25,7,30,15)
first = second = float('-inf')
for i in t:
    if i > first:
        second, first = first, i
    elif first > i > second:
        second = i
print("Second largest:", second)
