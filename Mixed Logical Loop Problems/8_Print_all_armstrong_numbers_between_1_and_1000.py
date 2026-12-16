for i in range(1,1001):
    length=len(str(i))
    amstrong = 0
    num=i
    while num>0:
        amstrong=amstrong+((num%10)**length)
        num//=10
    if(amstrong==i):
        print(i)