number_of_terms = int(input("Enter number of terms : "))
common_ratio = int(input("Enter common ratio : "))
first_term = int(input("Enter first term : "))
value=first_term

for i in range(number_of_terms):
    print(first_term, end=" ")
    first_term*=common_ratio

