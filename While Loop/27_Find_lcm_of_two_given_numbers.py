num1=int(input("Enter a number : "))
num2=int(input("Enter a number : "))

def lcm_iterative(a,b):
    greater=max(a,b)
    while True :
        if(greater%a==0 and greater%b==0):
            return greater
        greater+=1

print(lcm_iterative(num1, num2))