# ---------------------------------------                 Topic 10: Sets             ---------------------------------

#   A set is an unordered collection of unique items. It is perfect for removing duplicates and for membership tests.
#   Sets have no order and no indexing ( a[0] fails). Their Strength is Speed finding x even in Million of items.


nums = [1, 2, 2, 3, 3, 3]
unique = set(nums)
print(unique)                                                   # {1, 2, 3} will Print every number one time

a = {1, 2, 3, 4}
b = {3, 4, 5} 

print(a | b)                                                    # union {1, 2, 3, 4, 5} All unique elements from both sets removing duplicates
print(a & b)                                                    # intersection {3, 4} 	Common elements from a & b
print(a - b)                                                    # difference {1, 2}     Elements only in a , if it's (b-a) items only from b

a.add(10)                                                       # would add 10 to set a

a.discard(99)                                                   # discard() → removes an element if present; no error if missing.
a.remove(99)                                                    # remove()  → removes an element if present; raises KeyError if missing.
print(3 in a)                                                   # fast lookup True/False

empty_set = set()                                               # {} would create an empty dictionary !


# ------------------  Task 10.1: Given two lists of friends, print the friends they have in common and the total number of different friends.

friends_list1 = {"Rizwan" , "Ibrahim" , "Hamza" , "Irfan" , "Rahmat"}
friends_list2 = {"Irfan" , "Rizwan" , "Ibrahim" , "Kamran" , "Junaid" , "Bee"}

# print(friends_list1 & friends_list2) 
# print(friends_list1 | friends_list2)

# ---------------
common_friends = friends_list1 & friends_list2

all_friends = friends_list1 | friends_list2

print("Common Friends are :", common_friends)
print("Total Different Friends are :", len(all_friends))


#---  Task 10.2: Remove duplicates from [5, 3, 5, 1, 3, 9] while keeping the original order (hint: loop and track what you have seen in a set).

numbers = [5, 3, 5, 1, 3, 9]

seen = set()                                                    # seen = set() creates an empty set to track numbers we've encountered.
result = []                                                     # result = [] creates an empty list for unique numbers.

for num in numbers:                                             # for num in numbers Checks each number.
    if num not in seen:                                         # if num not in seen Checks whether we've encountered it before.
        result.append(num)                                      # result.append(num) adds a new number to the result list.
        seen.add(num)                                           # seen.add(num) Records that we've encountered it.
                                                                # (seen) tracks duplicates, while (result) stores unique numbers in original order.
print(result)
