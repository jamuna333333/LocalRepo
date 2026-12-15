# Square root optimization
number = int(input("Enter a number to find if it is a prime number or not : "))
i = 2

while i*i <= number and number%i!=0:
    i+=1

if(number>1 and i*i>number):
    print(number, " is a prime number")
else : print(number, " is not a prime numer")