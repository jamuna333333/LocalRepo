
num1 = int(input("Enter a number : "))
num2 = int(input("Enter a number : "))

def gcd_euclidean(a, b):
    a, b= abs(a), abs(b)
    while b!=0:
        a, b= b, a % b
    return a

print(gcd_euclidean(num1,num2))