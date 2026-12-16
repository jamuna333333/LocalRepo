print("Enter a negative number to stop loop when it is found : ")
while True:
    num = int(input("Enter a number : "))
    if num<0:
        print("Negative number found\nBreaking loop....")
        break