# Square root optimization
number = int(input("Enter a number to find if it is a prime number or not : "))
i=2

while i * i <= number and number % i != 0:
    i=+1


if number > 1 and i * i > number :
    print("Prime number")
else : 
    print("Not a prime number")