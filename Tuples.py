# -------------------------------                          Topic 8: Tuples                   --------------------------------

# A tuple is like a list that cannot be changed after creation. Use it for fixed groups of values, like coordinates

point = (3, 7)
print(point[0])                                                         # 3
point[0] = 5                                                            # point[0] = 5 # error: tuples are immutable/unchangeable 

x, y = point                                                            # unpacking
print(x, y)

a, b = 1, 2
a, b = b, a                                                             # swap two variables in one line

first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)                                              # 1 ,[2, 3, 4], 5 (*middle collects all the values in the middle into list)

single = (5,)                                                           # The comma tells Python that this is a tuple. without coma it's int


# -----------        Task 8.1: Make a tuple with the days of the week. Print the weekend days using slicing ------------

days_of_week = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
print(f"Weekend Days are: {days_of_week[5:7]}") 

# -------------------       Task 8.2: Swap two numbers entered by the user without a temporary variable.-------------------------

num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

num1, num2 = num2, num1
print(f"After Swapping: First Number: {num1}, Second Number: {num2}")
