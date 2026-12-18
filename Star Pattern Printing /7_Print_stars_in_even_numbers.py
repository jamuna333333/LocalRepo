# * * 
# * * * * 
# * * * * * * 
# * * * * * * * * 
# * * * * * * * * * * 

n=int(input("Enter n : "))

for i in range(1, n):
    for j in range(i*2):
        print("*", end=" ")
    print()

