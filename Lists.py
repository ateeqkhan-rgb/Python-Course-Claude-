# ---------------------------------                    Topic 7: Lists                    --------------------------------

#   A list is an ordered, changeable collection. Items are numbered from 0.

fruits = ["apple", "banana", "cherry"]
print(fruits[0])                                                   # apple

print(fruits[-1])                                                  # cherry (last)

print(fruits[0:2])                                                 # ['apple', 'banana'] (slicing) didn't include index 2

print(len(fruits))                                                 # 3  0, 1, 2 are the indexes of the list

fruits.append("mango")                                             # add to end to the end of the list

fruits.insert(1, "kiwi")                                           # add at position 1 because we have mention it

fruits.remove("banana")                                            # remove by value 

last = fruits.pop()                                                # Removes the last item from the list. Returns the removed item as a result. If the list is empty, it raises an IndexError. 

# fruits[0] = "green apple"                                          # change an item apple to green apple

nums = [5, 2, 9, 1]
nums.sort()                                                        # changes the list: [1, 2, 5, 9] sort it in order.

print(sorted(nums, reverse = True))                                # new list: [9, 5, 2, 1] sort it in reverse order.

print(sum(nums), min(nums), max(nums))                             # sum(nums) — adds all numbers in the list. (17)
                                                                   # min(nums) — finds the smallest number.     (1)
                                                                   # max(nums) — finds the largest number.     (9)

for index, fruit in enumerate(fruits):                             # enumerate() returns both the index(position) and the value(item itself).
    print(index, fruit)
if "kiwi" in fruits:
    print("We have kiwi")

# ----       Task 7.1: Given [4, 8, 15, 16, 23, 42] , print the largest number, the average, and the list reversed (hint: [::-1] ).----------


nums = [4, 8, 15, 16, 23, 42]
print(f"The Largest NUmber is: {max(nums)}")

average = sum(nums) / len(nums)
print(f"The Average is: {average}")

# reverseed_nums = nums[::-1]
# print(f"The Reversed List is: {reverseed_nums}")
                 # OR
print(f"The Sorted List (Reverse) is: {sorted(nums, reverse = True)}")

# ----------         Task 7.2: Ask the user for 5 numbers (using a loop), store them in a list and print only the even ones. --------------

numbers = []

for i in range(5):
    number = int(input("Enter a number: "))
    numbers.append(number)

for number in numbers:
    if number % 2 == 0:
        print(f"The Even Numbers are: {number}")
        
