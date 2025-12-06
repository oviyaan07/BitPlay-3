def divbit(divident,divisor):
    sign=(-1 if((divident<0)^(divisor<0))else 1)
    divident=abs(divident)
    divisor=abs(divisor)
    quotientnum=0
    tempnum=0
    for i in range(31,-1,-1):
        if tempnum+(divisor<<i)<=divident:
            tempnum=tempnum+(divisor<<i)
            quotientnum=quotientnum|(1<<i)
    if sign==-1:
        quotientnum=-quotientnum
    return quotientnum
num1=int(input("enter the divident"))
num2=int(input("enter the divisor"))
q=divbit(num1,num2)
print(f"the result of {num1} by {num2} is {q}")