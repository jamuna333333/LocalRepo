num=int(input("Enter a number : "))
for i in range(1, num+1):
    binary=0
    number = i
    while number>0:
        if number%2==1:
            binary+=1
        number//=2
    if binary%2==0:
        print(i, end=" ")