print("Prime numbers between 1 to 100")
number=1
while number<=100:
    i=2
    while i*i<=number and number%i!=0:
        i+=1
    if(i*i>number and number>1): print(number)
    number+=1
