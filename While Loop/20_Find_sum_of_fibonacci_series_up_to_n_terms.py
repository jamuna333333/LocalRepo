number = int(input("Enter a number to get the sum of the fibonacci series : "))
f1=0
f2=1
sum=f1+f2
while number > 2 :
    f3=f1+f2
    sum+=f3
    f1=f2
    f2=f3
    number-=1
print(sum)