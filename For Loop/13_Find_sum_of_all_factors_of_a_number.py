number = int(input("Enter a number to find the sum of all factors of the number : "))
sum=0
for i in range(1, number+1):
    if(number%i==0):
        sum+=i
print("Sum of all factors of the number : ", sum)