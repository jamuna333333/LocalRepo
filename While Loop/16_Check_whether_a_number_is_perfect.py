number = int(input("Enter a number to find if it is a perfect number or not : "))
i = 1
perfect_number = 0
while number > i:
    if(number % i == 0):
        perfect_number+=i
    i+=1
if(perfect_number==number):
    print("Perfect number")
else : print("Not a perfect number")
