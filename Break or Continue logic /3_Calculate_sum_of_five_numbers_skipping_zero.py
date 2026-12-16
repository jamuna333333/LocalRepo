print("Enter 5 numbers to calculate sum of it skipping zero")
sum=0
for i in range(5):
    num=int(input(f" Enter number : "))
    if(num==0):
        continue
    sum+=num
print(sum)