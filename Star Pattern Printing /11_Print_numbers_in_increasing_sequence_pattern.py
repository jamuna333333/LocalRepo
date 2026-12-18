# 1
# 12
# 123
# 1234

n = int(input("Enter a number : "))
for i in range(n):
    for j in range(i+1):
        print(j+1, end=" ")
    print()