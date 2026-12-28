base=int(input("enter the base:"))
exp=int(input("enter the exponent:"))
result=1
for i in range(exp):
    result=result*base
    print("power=",result)
