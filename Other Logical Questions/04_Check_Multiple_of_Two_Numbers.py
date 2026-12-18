num1=int(input("Enter first number : "))
num2= int(input("Enter second number : "))

if(num1>=num2 and num1%num2==0):
    print(f"{num1} is a multiple of {num2}")
elif(num2>num1 and num2%num1==0 ):
    print(f"{num2} is a multiple of {num1}")
else : print(f"{num1} and {num2} are not multiple of each other")