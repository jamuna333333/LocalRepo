number = int(input("Enter a number to find product of all digits of the number : "))
product = 1
while number > 0:
    digit = number % 10
    product *= digit
    number //= 10
print(product)