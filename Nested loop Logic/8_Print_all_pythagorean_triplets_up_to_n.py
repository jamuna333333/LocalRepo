n = int(input("Enter a number to print all pythogorean triplets up to n : "))
print()
print("Printing all pythogorean triplets up to n : ")

for i in range(1, n+1):
    for j in range(i+1, n+1):
        for k in range(j+1, n+1):
            if i**2 + j**2 == k**2:
                print(i,j,k)