n=int(input("Enter a number : "))
print("Sum of fibonacci series : ")
f1=0
f2=1
sum=f1+f2
for i in range(3, n+1):
    f1, f2= f2, f1+f2
    sum+=f2
print(sum)