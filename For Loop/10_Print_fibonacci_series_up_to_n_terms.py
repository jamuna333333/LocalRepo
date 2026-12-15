number = int(input("Enter a nummber : "))
f1=0
f2=1
print()
print("Fibonacci Series of number ", number)
print(f1)
print(f2)
# for i in range(number, 2, -1):
for i in range(3, number+1):
    f3=f1+f2
    print(f3)
    f1=f2
    f2=f3