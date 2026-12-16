number_of_terms = int(input("Enter number of terms : "))
first_term = int(input("Enter first number : "))
common_difference = int(input("Enter common difference : "))

# for i in range(first_term, number_of_terms*common_difference, common_difference):
#     print(i, end=" ")

for i in range(number_of_terms):
    print(first_term, end=" ")
    first_term+=common_difference