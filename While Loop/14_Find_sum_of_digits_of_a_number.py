number = int(input("Enter a number to get sum of it's digits : "))
sum = 0
while number > 0:
    digit = number % 10
    sum += digit
    number //= 10
print(sum)