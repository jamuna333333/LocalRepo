print("Enter numbers until one is divisible by 17 ")
while True:
    number = int(input())
    if(number%17==0): 
        print(number," divisible by 17\nExiting loop")
        break
    else : print(number, " not divisible by 17")