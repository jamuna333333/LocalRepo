for i in range(1,1001):
    perfect=0
    for j in range(1,i):
        if(i%j==0):
            perfect+=j
    if(perfect==i): print(i)