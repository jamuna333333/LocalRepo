count = 0
while True:
    number = int(input("Enter a number : "))
    if(number>0):
        count+=1
    elif(number<0):
        break
    else:
        pass
print("Total positive numbers entered : ", count)