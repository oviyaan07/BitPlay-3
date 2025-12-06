def swapnum(a,b):
    print(f"before swapping a={a} and b={b}")
    a=a^b
    b=a^b
    a=a^b
    print(f"after swaping a={a} and b={b}")


def swapnumber(a,b):
    print(f"before swapping a={a} and b={b}")
    a=a+b
    b=a-b
    a=a-b
    print(f"after swapping a={a} and b={b}")
num1=int(input("enter a number "))
num2=int(input("enter a number "))
swapnumber(num1,num2)