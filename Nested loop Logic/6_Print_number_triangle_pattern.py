rows = int(input("Enter a number to print number triangle pattern : "))
for i in range(1,rows+1):
    for j in range (1, i+1):
        print(j, end=" ")
    print()