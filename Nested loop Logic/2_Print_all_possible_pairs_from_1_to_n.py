number = int(input("Enter a number to find all possible pairs from 1 to n: "))
for i in range(1, number+1):
    print("All possible combinations for number ", i)
    for j in range(1, number+1):
        print((i,j))
    print()
