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


# -------              Task 2.1: Create variables for a product: name, price, quantity and in_stock. 
#                              Print each value with its type, for example Laptop <class 'str'>.     ------------------

# name = "GTA 6 dvds"            # str
# print(name, type(name))
# price = 99.99                  # float
# print(price, type(price))
# quantity = 15                   # int
# print(quantity, type(quantity))
# in_stock = True                # bool
# print(in_stock, type(in_stock))  

# -----             Task 2.2:  Predict, then check: what does int("3.9") do? What does int(3.9) do? Why do they differ? --------------


# print(int("3.9"))               # ValueError: Why? Because "3.9" is a string containing a decimal number. 
#                                                Python's int() cannot directly convert a decimal-formatted string into an integer.

# print(int(3.9))                   #  it was a float with '3.9' , so we converted it to an int '3'






































