number = int(input("Enter a number to stop loop when it is found : "))
while True :
    num=int(input("Enter a number : "))
    if num == number :
        print("Breaking loop...")
        break