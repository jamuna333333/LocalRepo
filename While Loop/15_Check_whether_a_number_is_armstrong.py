number = int(input("Enter a number to check if it is an amstrong number or not : "))
length=len(str(number))
original = number
is_amstrong = 0
while number > 0:
    digit = number % 10
    is_amstrong = is_amstrong + digit ** length
    number //= 10
if (original==is_amstrong):
    print("It is an amstrong number") 
else :
    print("It is not an amstrong number")