number = int(input("Enter a number : "))
i=1
sum=0
while number >= i:
    if(number%i==0):
        sum+=i
    i+=1
print(sum)