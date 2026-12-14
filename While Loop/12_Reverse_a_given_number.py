input = int(input("Enter a number to reverse it : "))
reversed_number = 0
while input > 0:
    digit = input % 10
    reversed_number = reversed_number * 10 + digit
    input //=10
print(reversed_number)