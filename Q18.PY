print("Gagan jha")
print("E.no.-03217702024")
print()

def add(a,b): return a+b
def sub(a,b): return a-b
def mul(a,b): return a*b
def div(a,b): return a/b
print("1.Add 2.Subtract 3.Multiply 4.Divide")
ch=int(input("Enter choice: "))
a=int(input("Enter a: "))
b=int(input("Enter b: "))
if ch==1: print(add(a,b))
elif ch==2: print(sub(a,b))
elif ch==3: print(mul(a,b))
elif ch==4: print(div(a,b))
else: print("Invalid")
