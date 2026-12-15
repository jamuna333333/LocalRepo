print("Enter 2 numbers : ")
while True:
    print("---------MENU---------")
    print("Enter 1 for addition \nEnter 2 for subtraction \nEnter 3 for multiplication \nEnter 4 for division \nEnter 5 to exit")
    choice = int(input("Enter your choice : "))
    match choice :
            case 1:
                print("Enter 2 numbers : ")
                num1 = int(input())
                num2 = int(input())
                print("Sum=", num1+num2)
              
               
            case 2:
                print("Enter 2 numbers : ")
                num1 = int(input())
                num2 = int(input())
                print("Difference", num1-num2)
              
            case 3:
                print("Enter 2 numbers : ")
                num1 = int(input())
                num2 = int(input())
                print("Product=", num1*num2)
             
            
            
            case 4:
                print("Enter 2 numbers : ")
                num1 = int(input())
                num2 = int(input())
                print("Quotient=",num1/num2)
                
            case 5: 
                print("exiting the code")
                break

            case _:
              print("Enter valid operation choice ")
