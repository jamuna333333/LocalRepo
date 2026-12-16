sum=0
while True:
    number=int(input("Enter number : "))
    sum+=number
    if(sum>100):
        print(f"Sum is {sum}\nBreaking Loop......")
        break
    print(sum)