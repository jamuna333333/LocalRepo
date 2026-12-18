n=int(input("Enter a number : "))
num=int(input("Enter a number that should be printed in each row : "))

for i in range(n):
    for j in range(i+1):
        print(num, end=" ")
    print()