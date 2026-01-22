#Calculator program
def Add(x=0, y=3):
    return x+y
def Subtract(x=4,y=5):
    return x-y
def Multiply(x=12,y=5):
    return x*y
def Division(x=100,y=5):
    if(b==0):
        return "Cannot be divided"
    else:
        return x/y
def calculator():
    print("---Calculator---")
    print("1. Addition")
    print("2. Subtractor")
    print("3. Multiplication")
    print("4. Division")
    
number=input("User choice: ")
num1=float(input("enter first number= "))
num2=float(input('enter 2nd number= '))

if number=="1":
    result=Add(num1,num2)
elif number=="2":
    result=Subtract(num1,num2)
elif number=="3":
    result=Multiply(num1,num2)
elif number=="4":
    result=Division(num1,num2)
else:
    result="Invalid"
print("Result= ",result)

calculator()
        