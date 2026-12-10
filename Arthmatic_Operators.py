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
