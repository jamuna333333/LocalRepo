number = int(input("Enter a number to find if it is a palindrome or not : "))
original = number
reversed_number = 0
while number > 0 :
    digit = number % 10
    reversed_number = (reversed_number*10)+ digit
    number //= 10

if(original == reversed_number):
    print("Yes, it is a palindrome")
else :
    print("No, it is not a palindrome")