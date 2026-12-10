   #--------------------------------------------------- Topic 4: Input and f-strings  -------------------------------------------


# name = input("Your name: ")
# age = int(input("Your age: "))
# print(f"Hello {name}! Next year you will be {age + 1}.")

# price = 1234.5678
# print(f"Price: {price:.2f}")                                 # Print  Price: 1234.57
# print(f"Big: {1234567:,}")                                   # Print  Big: 1,234,567
# print(f"{'left':<10}")                                       # < left alignment(will print 10 spaces to the left side)
# print(f"{'right':>10}")                                      # > right alignment(will print 10 spaces to the right side)
# print(f"{'Hi':^10}")                              # ^ center alignment(Python places Hi in the center, with 4 spaces on the left and 4 spaces on the right. )

#--           Task 4.1: Ask for the user's name and birth year, then print a sentence with their name and approximate age. -------

# name = input("Enter your Name: ")
# date_of_birth = int(input("Enter your DOB: "))
# current_year = 2026 
# print(f"Hi My Name is {name} and I'm {2026 - date_of_birth} years Old.")

#--     Task 4.2: Ask for two numbers and print their sum, difference, product and quotient (2decimals) each on its own line using f-strings. ----

# num1 =float(input("Enter First Number: "))
# num2 = float(input("Enter second Number: "))
# print(f"Sum: {num1 + num2 :.2f}")
# print(f"Difference(-): {num1 - num2 :.2f}")
# print(f"Production(*):{num1 * num2 :.2f}")
# print(f"Quotient(/): {num1 / num2 :.2f}")
