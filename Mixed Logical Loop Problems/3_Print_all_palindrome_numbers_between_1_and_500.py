for i in range(1,501):
    num=i
    palindrome = 0
    while num>0:
        palindrome=palindrome*10 + (num%10)
        num//=10
    if(palindrome == i):
        print(i)