rows = int(input("Enter rows : "))
columns = int(input("Enter columns : "))

matrix = []

for i in range(rows):
    row = []
    print("Enter elements of row : ", i+1) 
    for j in range(columns):
        element=int(input())
        row.append(element)
    matrix.append(row)

print()
print("Printing matrix : ")
for i in range(rows):
    for j in range(columns):
        print(matrix[i][j], end=" ")
    print()

print()
print("Sum of each row : ")
for i in range(rows):
    sum=0
    for j in range(columns):
        sum+=matrix[i][j]
    print("Row ", i+1, " sum = ", sum)

print()
print("Sum of each column")
for j in range (columns):
    sum=0
    for i in range(rows):
        sum+=matrix[i][j]
    print("Column ", j+1, " sum = ", sum)