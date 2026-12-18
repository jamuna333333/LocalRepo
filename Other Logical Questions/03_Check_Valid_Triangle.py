a = int(input("Enter first side : "))
b = int(input("Enter second side : "))
c = int(input("Enter third side : "))

if a>0 and b>0 and c>0 and a+b>c and b+c>a and a+c>b:
    print("Valid")
else : print("Not valid")


# All should be greater than 0 and sum of two sides should be greater than the third side