number = int(input("Enter a number : "))
for i in range(1, number + 1):
    fact=1
    for j in range(1, i+1):
        fact*=j
    print(i," = ", fact)
