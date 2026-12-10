                                            # Part 2: Control flow and collections
                                            


    # ----------------------------------------   Topic 5: Conditions (if / elif / else) --------------------------------

score = int(input("Score: "))
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
    
print(f"Grade: {grade}")

# One-line version (ternary)
status = "pass" if score >= 50 else "fail"                      # Combining checks

age = 20
if 18 <= age <= 65:                                             # chained comparison means "age is between 18 and 65 inclusive"
    print("Working age")

name = ""
if not name:                                                    # empty string is falsy
    print("Name is required")


# ----           Task 5.1: Ask for a number and print whether it is positive, negative or zero. --------------

number = float(input("Enter a number: "))

if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# -------      Task 5.2: Ask for a year and print whether it is a leap year. Rule: divisible by 4, exceptcenturies, which must be divisible by 400. ------

year = int(input("Enter a year: "))

if year % 400 == 0:                                                            # divisible 400 and divisible by 4 means leap year. 
    print(f"{year} is a Leap Year. ")
elif year % 100 == 0:
    print(f"{year} is not a Leap Year. ")                                      # divisible by 100 means not leap year.     
elif year % 4 == 0:
    print(f"{year} is a Leap Year. ")
else:
    print(f"{year} is not a Leap Year. ")
