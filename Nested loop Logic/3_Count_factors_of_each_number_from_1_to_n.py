number = int(input("Enter a number to count factors from 1 to n : "))
for i in range(1, number+1):
    print("Number of factors of number ", i)
    count=0
    for j in range(1,i+1):
        if(i%j==0):
            count+=1
    print(count)
    print()
