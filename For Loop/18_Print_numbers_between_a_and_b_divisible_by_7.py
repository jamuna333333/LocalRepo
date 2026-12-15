print("Enter a number to find numbers between a and b divisible by 7 : ")
num1=int(input())
num2=int(input())
for i in range(num1, num2+1):
    if(i%7==0):
        print(i)