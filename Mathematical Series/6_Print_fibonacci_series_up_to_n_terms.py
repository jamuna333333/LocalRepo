input=int(input("Enter number : "))
f1=0
f2=1
print("Fibonacci Series of ",input)
print(f"{f1}\n{f2}")
for i in range(3, input+1):
    f3=f1+f2
    print(f3)
    f1,f2=f2,f3