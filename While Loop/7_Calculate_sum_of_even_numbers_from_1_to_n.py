number = int(input("Enter a number to calculate sum of even numbers from 1 to n : "))
sum = 0
while (number > 0):
    if(number % 2 == 0):
        sum+=number
    number-=1
print(sum)