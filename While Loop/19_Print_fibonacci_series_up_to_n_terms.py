number = int(input("Enter a number to print it's fibonacci series : "))
f1=0
f2=1
print()
print("Fibonacci Series of ", number)
print(f1)
print(f2)
while number > 2 :
    f3=f1+f2
    print(f3)
    f1=f2
    f2=f3
    number-=1