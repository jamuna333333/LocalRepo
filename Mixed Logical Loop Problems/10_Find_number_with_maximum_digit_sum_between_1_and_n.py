n = int(input("Enter a number : "))

max_sum=0
max_number = 0

for i in range(1,n+1) : 
    num=i
    digit_sum=0

    while num>0:
        digit_sum+=num%10
        num//=10

    if digit_sum>max_sum:
        max_sum=digit_sum
        max_number=i

print("Number with maximum digit sum:", max_number)
print("Maximum digit sum:", max_sum)
