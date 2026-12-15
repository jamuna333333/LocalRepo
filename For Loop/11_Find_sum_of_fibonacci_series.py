number = int(input("Enter a number to find sum of fibonacci series of the number : "))
f1=0
f2=1
sum=f1+f2
for i in range(number, 2, -1):
    f3=f1+f2
    sum+=f3
    f1=f2
    f2=f3
print(sum)