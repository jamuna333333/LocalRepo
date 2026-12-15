number = int(input("Enter a number : "))
odd_numbers_sum=0
even_numbers_sum=0
while number>0:
    if(number%2==0):
        even_numbers_sum+=number
    else:
        odd_numbers_sum+=number
    number-=1
print("Even numbers sum : ", even_numbers_sum)
print("Odd numbers sum : ", odd_numbers_sum)