n=input("Enter a character : ")

if n.isupper():
    print("Uppercase")
elif n.islower():
    print("Lowercase")
elif n.isdigit():
    print("Digit")
else :
    print("Special Character")