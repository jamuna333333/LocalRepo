number = int(input("Enter a number to find it's factorial : "))
fact = 1
while number > 0:
    fact *= number
    number-=1
print(fact)