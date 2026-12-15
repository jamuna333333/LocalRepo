rows = int(input("Enter number of rows : "))
f1, f2=0,1
for i in range(1, rows+1):
    for j in range(i):
        print(f1, end=" ")
        f1, f2= f2, f1+f2
    print()
