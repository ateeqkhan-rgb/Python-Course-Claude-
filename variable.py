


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
