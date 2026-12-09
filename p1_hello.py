                                                    # Part 1: Foundations
                                                    # 

    #------------------------------------- Topic 1 -- Output, comments and running code --------------------------------------------- 

# This is a comment
# print("Hello, world!")                # simply print  "Hello, world!"

# print("I am learning", "Python")      # several values, joined by a space

# print("Line one \nLine two")         # \n means new line  

# print("a", "b", "c", sep="-")         # a-b-c

# print("Loading", end="...")           # stay on the same line

# print("done")

# ---              Task 1.1: Print your name, your city and your favourite food on three separate lines. 
#                         Then print them again on one line separated by '|' using sep.                   ----------------------

# print ("My Name is: Ateeq Khan")
# print ("My City is: Karachi")
# print ("My Favourite Food is: Chicken Steak")
# print("My Name is: Ateeq Khan", "My City is: Karachi", "My Favourite Food is: Chicken Steak", sep=" | ")


    #------------------------------------- Topic 2 -- Variables and Data types ---------------------------------------------

# name = "Ayesha"        # str   (text)
# age = 25               # int   (whole number)
# height = 1.68          # float (decimal number)
# is_student = True      # bool  (True or False)
# nothing = None         # NoneType (means "no value")

# print(type(age))       # <class 'int'>

# # Converting between types

# print(int("42") + 1)   # 43                     #because "42" is a string, we convert it to an integer before adding 1
# print(str(7) + "8")    # 78                     #because 7 is an integer, we convert it to a string before concatenating with "8"
# print(float("3.5"))    # 3.5                    #because "3.5" is a string, we convert it to a float
# print(bool(0), bool("hi"))   # False True       #because 0 is considered False, while any non-empty string is considered True


# ---                  Task 2.1: Create variables for a product: name, price, quantity and in_stock. 
#                              Print each value with its type, for example Laptop <class 'str'>.     ------------------

# name = "GTA 6 dvds"            # str
# print(name, type(name))
# price = 99.99                  # float
# print(price, type(price))
# quantity = 15                   # int
# print(quantity, type(quantity))
# in_stock = True                # bool
# print(in_stock, type(in_stock))  

# ---                  Task 2.2:  Predict, then check: what does int("3.9") do? What does int(3.9) do? Why do they differ? --------------


# print(int("3.9"))               # ValueError: Why? Because "3.9" is a string containing a decimal number. 
#                                                Python's int() cannot directly convert a decimal-formatted string into an integer.

# print(int(3.9))                   #  it was a float with '3.9' , so we converted it to an int '3'



    #----------------------------------------------------- Topic 3: Operators ------------------------------------------- 
    

# a, b = 17, 5
# print(a + b, a - b, a * b)                          # 22, 12, 85
# print(a / b)                                        # 3.4 (always a float)
# print(a // b)                                       # 3 (floor division)
# print(a % b)                                        # 2 (remainder)
# print(a ** 2)                                       # 289 (power)

# # Shortcuts
# count = 10
# count += 5                                          # same as count = count + 5

# # Comparison gives True/False
# print(a > b, a == b, a != b)                        # True, False, True

# # Logical operator And , Or , not

# print(a > 10 and b < 3) # False                     both values must be True for the result to be True
# print(a > 10 or b < 3) # True                       one value must be True for the result to be True
# print(not a > 10) # False                           tells Python to reverse the result of the comparison, so it becomes False instead of True

# ---                  Task 3.1: Given seconds = 98765 , use // and % to print it as days, hours, minutes and seconds. -------------

# seconds = 98765     
# days = seconds // 86400                                 # 86400 sec in a single day. Answer 1 why Answer 1 because 86400 fits in 98765 only once. (98765 - 86400 = 12365 remaining seconds.) 
# hours = (seconds % 86400)// 3600                        # 3600 sec in a single hour. Answer 3 why Answer 3 because 3600 fits in 12365 three times. (12365 - 10800(3600*3)the reamining sec is 1565<3600.)
# minutes = (seconds % 86400 % 3600)// 60                 # First remove complete day in sec. Then remove complete hours in sec. Divide the remaining seconds by 60. Answer 26
# seconds = seconds % 60                                  # Remaining seconds. Answer 5 because 1565 - 1560(60*26) = 5 remaining seconds.

# print(f"{days} days, {hours} hours, {minutes} minutes, {seconds} seconds",)

# # ---                  Task 3.2: Print whether the number 144 is divisible by both 3 and 4. ------------------

# number = 144                                                    # divide by 3 and 4, if the remainder is 0 then it is divisible.
# print(number % 3 == 0 and number % 4 == 0)                      # we used == because we are required to check if the remainder is equal to 0 or not. 
#                                                                 # If it is equal to 0 then it is divisible by both 3 and 4. The answer is True because 144 is divisible by both 3 and 4.  
#                                                                 # and operator gives us True because both conditions are True.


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


#--- Mini Project 1: 
#---               Tip splitter: Write a program that asks for a bill amount, a tip percentage and the number of people,then prints the total and each person's share

# -----           Tip Spiltter Mini Project
# import math


# bill_amount = float(input("enter the Bill Amount: "))
# tip_percentage = float (input("Enter Tip Percentage: "))
# people =int(input("Enter the Number of People: "))

# tip_amount = bill_amount *tip_percentage / 100
# total_amount = bill_amount + tip_amount
# share = total_amount / people 
 
# print(f"The Tip Amount is: {tip_amount:.2f}")
# print(f"The Total Amount is: {total_amount:.2f}")
# print(f"Each Person's Share is: {math.ceil(share)}") 



                                                    # Part 2: Control flow and collections
                                                    # 


    # ----------------------------------------   Topic 5: Conditions (if / elif / else) --------------------------------

# score = int(input("Score: "))
# if score >= 90:
#     grade = "A"
# elif score >= 80:
#     grade = "B"
# elif score >= 70:
#     grade = "C"
# else:
#     grade = "F"
    
# print(f"Grade: {grade}")

# # One-line version (ternary)
# status = "pass" if score >= 50 else "fail"                      # Combining checks

# age = 20
# if 18 <= age <= 65:                                             # chained comparison means "age is between 18 and 65 inclusive"
#     print("Working age")

# name = ""
# if not name:                                                    # empty string is falsy
#     print("Name is required")


#----           Task 5.1: Ask for a number and print whether it is positive, negative or zero. --------------

# number = float(input("Enter a number: "))

# if number > 0:
#     print("The number is positive.")
# elif number < 0:
#     print("The number is negative.")
# else:
#     print("The number is zero.")

#-------      Task 5.2: Ask for a year and print whether it is a leap year. Rule: divisible by 4, exceptcenturies, which must be divisible by 400. ------

# year = int(input("Enter a year: "))

# if year % 400 == 0:                                                            # divisible 400 and divisible by 4 means leap year. 
#     print(f"{year} is a Leap Year. ")
# elif year % 100 == 0:
#     print(f"{year} is not a Leap Year. ")                                      # divisible by 100 means not leap year.     
# elif year % 4 == 0:
#     print(f"{year} is a Leap Year. ")
# else:
#     print(f"{year} is not a Leap Year. ")


#------------                              Topic 6: Loops (for, while, break, continue)   --------------------------------


# "for" repeats once per item. 
# "while" repeats as long as a condition is true.

# for i in range(5):                                          # 0, 1, 2, 3, 4 prints every NO till 5 but not including 5
#     print(i)
# for n in range(1, 11, 2):                                   # start, stop (excluded/difference of 2 ), step -> 1 3 5 7 9
#     print(n)
# for letter in "cat":                                        # C, a, t  on different lines.                   
#     print(letter)
    
# total = 0
# while total < 10:
#     total += 3                                              # add 3 to 0 andkeep adiing 3 until total is less than 10
#     print(total)                                            # 0, 3, 6, 9, stops at 12 because 12>10



# for n in range(1, 20):
#     if n % 2 == 0:
#         continue                                           # continue means skip the current iteration(2,4,8) and move to the next. 
#     if n > 9:
#         break                                              # break means stop the loop at 9 that's we didn't go past 8 in continue loop.
#     print(n)                                                # 1 3 5 7 9

# # A loop that asks until the answer is valid
# while True:
#     answer = input("Type yes: ")                            # as long as you don't type "yes", it will keep asking for input.
#     if answer == "yes":                                     # even upper case Yes or YES will not work.  
#         break

#---- NOTE:The most common bug is an endless while loop, because nothing inside changes thecondition. Press Ctrl+C to stop a stuck program

#------                 Task 6.1: Print the multiplication table of a number the user enters (1 to 10). -----------------

# number = int(input("Enter a Number (1 to 10): "))

# if number < 1 or number > 10:
#     print("Please enter a number between 1 and 10.")
# else:
#     for i in range(1, 11):
#         print(f"{number} x {i} = {number * i}")

#------             Task 6.2: Print the sum of all numbers from 1 to 100 using a loop, then check it with the formula n * (n + 1) // 2 ------- 

# sum = 0;

# for i in range (1 ,  101):
#     sum += i

# n= 100
# formula = n * (n + 1) // 2

# print(f"Sum Using Loop: {sum}")
# print(f"Sum Using Formula: {formula}")

#-------     Task 6.3: Print a right triangle of stars with 5 rows (hint: print("*" * row) ). -------------------

# for row in range(1 , 6):
#     print("*" * row)


#---------------------------------                    Topic 6: Lists                    --------------------------------

#   A list is an ordered, changeable collection. Items are numbered from 0.

# fruits = ["apple", "banana", "cherry"]
# print(fruits[0])                                                   # apple

# print(fruits[-1])                                                  # cherry (last)

# print(fruits[0:2])                                                 # ['apple', 'banana'] (slicing) didn't include index 2

# print(len(fruits))                                                 # 3  0, 1, 2 are the indexes of the list

# fruits.append("mango")                                             # add to end to the end of the list

# fruits.insert(1, "kiwi")                                           # add at position 1 because we have mention it

# fruits.remove("banana")                                            # remove by value 

# last = fruits.pop()                                                # Removes the last item from the list. Returns the removed item as a result. If the list is empty, it raises an IndexError. 

# # fruits[0] = "green apple"                                          # change an item apple to green apple

# nums = [5, 2, 9, 1]
# nums.sort()                                                        # changes the list: [1, 2, 5, 9] sort it in order.

# print(sorted(nums, reverse = True))                                # new list: [9, 5, 2, 1] sort it in reverse order.

# print(sum(nums), min(nums), max(nums))                             # sum(nums) — adds all numbers in the list. (17)
#                                                                    # min(nums) — finds the smallest number.     (1)
#                                                                    # max(nums) — finds the largest number.     (9)

# for index, fruit in enumerate(fruits):                             # enumerate() returns both the index(position) and the value(item itself).
#     print(index, fruit)
# if "kiwi" in fruits:
#     print("We have kiwi")

#----       Task 7.1: Given [4, 8, 15, 16, 23, 42] , print the largest number, the average, and the list reversed (hint: [::-1] ).----------


# nums = [4, 8, 15, 16, 23, 42]
# print(f"The Largest NUmber is: {max(nums)}")

# average = sum(nums) / len(nums)
# print(f"The Average is: {average}")

# # reverseed_nums = nums[::-1]
# # print(f"The Reversed List is: {reverseed_nums}")
#                  # OR
# print(f"The Sorted List (Reverse) is: {sorted(nums, reverse = True)}")

#----------         Task 7.2: Ask the user for 5 numbers (using a loop), store them in a list and print only the even ones. --------------

# numbers = []

# for i in range(5):
#     number = int(input("Enter a number: "))
#     numbers.append(number)

# for number in numbers:
#     if number % 2 == 0:
#         print(f"The Even Numbers are: {number}")
        


#-------------------------------                          Topic 8: Tuples                   --------------------------------

# A tuple is like a list that cannot be changed after creation. Use it for fixed groups of values, like coordinates

# point = (3, 7)
# print(point[0])                                                         # 3
# point[0] = 5                                                            # point[0] = 5 # error: tuples are immutable/unchangeable 

# x, y = point                                                            # unpacking
# print(x, y)

# a, b = 1, 2
# a, b = b, a                                                             # swap two variables in one line

# first, *middle, last = [1, 2, 3, 4, 5]
# print(first, middle, last)                                              # 1 ,[2, 3, 4], 5 (*middle collects all the values in the middle into list)

# single = (5,)                                                           # The comma tells Python that this is a tuple. without coma it's int


#-----------        Task 8.1: Make a tuple with the days of the week. Print the weekend days using slicing ------------

# days_of_week = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
# print(f"Weekend Days are: {days_of_week[5:7]}") 

#-------------------       Task 8.2: Swap two numbers entered by the user without a temporary variable.-------------------------

# num1 = int(input("Enter First Number: "))
# num2 = int(input("Enter Second Number: "))

# num1, num2 = num2, num1
# print(f"After Swapping: First Number: {num1}, Second Number: {num2}")


#------------- Mini Project 2: 
#--------------                 Number guessing game

#---- The computer picks a secret number from 1 to 100. The player gets 7 tries and receives "too high" or "too low" hints. Afterwards the game shows the history of guesses.
# Challenge: After the game ends, ask "Play again? (y/n)" and wrap the whole game in a while loop. Second challenge: make the hint smarter by printing "very close" when the
#            guess is within 5 of the secret.


# import random

# play_again = "y"

# while play_again == "y":
    
#     secret_number = random.randint(1, 100)
#     guesses = []
    
#     max_tries = 7
#     won = False

#     print("\nWelcome to the Number Guessing Game!")
#     print("Guess a number between 1 and 100.")
#     print("You have 7 tries.")

#     while max_tries > 0:
#         guess = int(input("Enter Your Guess: "))
#         guesses.append(guess)
#         max_tries -= 1
    
#         if guess == secret_number:
#             print("Congrats You have Guessed it.")
#             won = True
#             break
    
#         if abs(guess - secret_number) <= 5:
#             print("Very Close!")

#         if guess > secret_number:
#             print("Too High!")

#         else:
#             print("Too Low!")
        
#         print("Tries Rremaining", max_tries)    

#     if not won:
#         print("Game Over")
#         print("The Secret Number was: ", secret_number)
    
#     print("Your Guessing History: ", guesses)   
    
#     play_again = input("Play again? (y/n): ").lower()

# print("Thanks for playing!")

     
    
#                                                     # Part 3: Data and functions
#                                                     # 
   
# #------------------------------                     Topic 9: Dictionaries  ----------------------------------
# #       A dictionary stores key: value pairs. Look things up by key instead of by position.
   

# student = {"name": "Ali", "age": 21, "courses": ["math", "cs"]}
# print(student["name"])                                                      # Ali
# print(student.get("phone"))                                                 # None (no crash if missing)
# print(student.get("phone", "n/a"))                                          # n/a (custom default)


# student["age"] = 22                                                         # update
# student["city"] = "Lahore"                                                  # add
# del student["city"]                                                         # remove

# for key, value in student.items():
#     print(key, "->", value)
# print(student.keys())
# print(student.values())

# print("name" in student)                                                    # True (checks keys)

# # Counting with a dictionary

# counts = {}
# for ch in "banana":
#     counts[ch] = counts.get(ch, 0) + 1
# print(counts)                                                              # {'b': 1, 'a': 3, 'n': 2}   
    
    
# -----------  Task 9.1: Create a dictionary of 4 countries and their capitals. Ask the user for a country and print its capital, or "Unknown" if it is not there.    

# countries_capital = {
#     "afghanistan" : "Kabul", 
#     "pakistan"    : "Islamabad",
#     "bangladesh"  : "Dhaka",
#     "turkey"      : "Istanbul",
#     "indonesia"   : "Jakarta"
#     }
# country_name = input("Enter Country: ").lower()
# if country_name in countries_capital:
#     print(countries_capital[country_name])
# else:
#     print("Unknown, Not here!")     
    # ---------------------------

# country_name = input("Enter Country: ").lower()

# print(countries_capital.get(country_name, "Unknown"))

# ---------     Task 9.2: Count how many times each word appears in the sentence "the cat and the hat and the bat" (hint: .split() ). -----


# counts = {}
# for st in "the cat and the hat and the bat".split() :
#     counts[st] = counts.get(st, 0) +1
# print(counts)
    #---------------
    
# sentence = "the cat and the hat and the bat"

# words = sentence.split()

# counts = {}

# for word in words:
#     counts[word] = counts.get(word, 0) + 1

# print(counts)

# ---------------------------------------                 Topic 10: Sets             ---------------------------------

#   A set is an unordered collection of unique items. It is perfect for removing duplicates and for membership tests.
#   Sets have no order and no indexing ( a[0] fails). Their Strength is Speed finding x even in Million of items.


# nums = [1, 2, 2, 3, 3, 3]
# unique = set(nums)
# print(unique)                                                   # {1, 2, 3} will Print every number one time

# a = {1, 2, 3, 4}
# b = {3, 4, 5} 

# print(a | b)                                                    # union {1, 2, 3, 4, 5} All unique elements from both sets removing duplicates
# print(a & b)                                                    # intersection {3, 4} 	Common elements from a & b
# print(a - b)                                                    # difference {1, 2}     Elements only in a , if it's (b-a) items only from b

# a.add(10)                                                       # would add 10 to set a

# a.discard(99)                                                   # discard() → removes an element if present; no error if missing.
# a.remove(99)                                                    # remove()  → removes an element if present; raises KeyError if missing.
# print(3 in a)                                                   # fast lookup True/False

# empty_set = set()                                               # {} would create an empty dictionary !


#------------------  Task 10.1: Given two lists of friends, print the friends they have in common and the total number of different friends.

# friends_list1 = {"Rizwan" , "Ibrahim" , "Hamza" , "Irfan" , "Rahmat"}
# friends_list2 = {"Irfan" , "Rizwan" , "Ibrahim" , "Kamran" , "Junaid" , "Bee"}

# # print(friends_list1 & friends_list2) 
# # print(friends_list1 | friends_list2)

# # ---------------
# common_friends = friends_list1 & friends_list2

# all_friends = friends_list1 | friends_list2

# print("Common Friends are :", common_friends)
# print("Total Different Friends are :", len(all_friends))


#---  Task 10.2: Remove duplicates from [5, 3, 5, 1, 3, 9] while keeping the original order (hint: loop and track what you have seen in a set).

# numbers = [5, 3, 5, 1, 3, 9]

# seen = set()                                                    # seen = set() creates an empty set to track numbers we've encountered.
# result = []                                                     # result = [] creates an empty list for unique numbers.

# for num in numbers:                                             # for num in numbers Checks each number.
#     if num not in seen:                                         # if num not in seen Checks whether we've encountered it before.
#         result.append(num)                                      # result.append(num) adds a new number to the result list.
#         seen.add(num)                                           # seen.add(num) Records that we've encountered it.
#                                                                 # (seen) tracks duplicates, while (result) stores unique numbers in original order.
# print(result)


# ----------------------------------        Topic 11: Strings in depth        -------------------------------------

# #      Strings are immutable sequences of characters, so many list ideas (indexing, slicing, looping) work on them


# text = " Hello, Python World "

# print(text.strip())                                                     # remove outer spaces

# print(text.lower(), text.upper())                                       # lower case or Upper Case
# print(text.strip().replace("World", "Everyone"))                        # replace the 'World' with "Everyone"

# print(text.split(","))                                                  # this is how this prints [' Hello', ' Python World ']
# print("-".join(["a", "b", "c"]))                                        # a-b-c puts '-' between abc

# word = "python"

# print(word[0], word[-1], word[1:4])                                     # p n yth
# print(word[::-1])                                                       # nohtyp

# print(word.capitalize(), word.title())                                  # works the same 'Python' , 'Python'                      

# print(word.startswith("py"), word.endswith("on"))                       # Boolean True , True

# print(word.find("th"), word.count("o"))                                 # th at index 2 , only 1 'o' in word python
# print("42".isdigit(), "abc".isalpha())                                  # 42 isdigit True, abc isalpha True , 
# print("42abc".isalnum())                                                # 42abc isalnum True "alphanumeric"

# print("Tab\tseparated", 'single quotes work too')                       # \t inserts a horizontal tab(4 spaces) between Tab and separated.

# multi = """This text                                                       
#     spans several lines"""                                               # ''',"""" are use to write Paragraphs in Python


#-----     Task 11.1: Check whether a word entered by the user is a palindrome (reads the same forwards and backwards), ignoring capital letters.

# word = input("Enter Your Word: ").lower()
# print(word)
# print(word[::-1])

# if word == word [::-1]:
#     print("The Word is Palindrome!")
# else:
#     print("Not a Palindrome Word!")    

#-----------                       Task 11.2: Count the vowels in a sentence the user types      -------------------------------

# vowels = "a,e,i,o,u"

# sentence = input("Enter Your Sentence: ")

# count = 0

# for letter in sentence :
#     if letter in vowels:
#         count += 1
# print("The Number of Vowels are: " , count)        


# ----------------------------------------              Topic 12: Functions      --------------------------------------------

#  A function is a named, reusable block of code. It takes inputs (parameters) and can give back an output (return value).

# def greet(name):
#     return f"Hello, {name}!"
# print(greet("Sara"))                                                    # Hello, Sara

# # Default and keyword arguments

# def power(base, exponent=2):
#     return base ** exponent

# print(power(5))                                                         # 25

# print(power(2, 10))                                                     # 1024

# print(power(exponent=3, base=2))                                        # 8 because 2 * 2 *2

# # Returning several values

# def min_max(numbers):
    
#     return min(numbers), max(numbers)

# low, high = min_max([4, 9, 1])

# # Any number of arguments

# def add_all(*numbers):
    
#     return sum(numbers)

# print(add_all(1, 2, 3, 4))                                                  # 10

# # Docstring: documentation inside the function

# def area(w, h):
#     """Return the area of a rectangle."""
#     return w * h

# # Lambda: tiny one-line function

# square = lambda x: x * x
# print(sorted(["bb", "a", "ccc"], key=lambda s: len(s)))


#---------       Task 12.1: Write is_even(n) that returns True or False . Use it to print all even numbers from 1 to 20.  ------------


is_even = int(input("Enter Number from 1 to 20: "))

number = []

for is_even in number:
    
    if number in is_even   % 2 == 0:
        number += 2
        print("An Even Number!", True)
    else:
         print("Not Even Number!", False)    

# pushing commit using vs code gui




































