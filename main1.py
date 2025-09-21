def add(x,y):
    return x + y
def sub(x,y):
    return x - y
def multiply(x,y):
    return x * y
def division(x,y):
    return x / y
print("please select the operations. \na. add \nb.sub \nc. multiply \nd. division")
choice = str(input("enter your choice "))
p = int(input("enter a number "))
q = int(input("enter a number "))
if choice == "a":
    print(add(p,q))
elif choice == "b":
    print(sub(p,q))
elif choice == "c":
    print(multiply(p,q))
elif choice == "d":
    print(division(p,q))  
else:
    print("invalid input")      