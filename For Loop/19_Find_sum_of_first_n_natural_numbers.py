number = int(input("Enter a number to find sum of first n natural numbers : ")) 
sum=0
for i in range(1, number+1):
    sum+=i
print(sum)