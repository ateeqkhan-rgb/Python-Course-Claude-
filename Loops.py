# ------------                              Topic 6: Loops (for, while, break, continue)   --------------------------------


# "for"             repeats once per item.
# "while"           repeats as long as a condition is true.

for i in range(5):                                          # 0, 1, 2, 3, 4 prints every NO till 5 but not including 5
    print(i)
for n in range(1, 11, 2):                                   # start, stop (excluded/difference of 2 ), step -> 1 3 5 7 9
    print(n)
for letter in "cat":                                        # C, a, t  on different lines.                   
    print(letter)
    
total = 0
while total < 10:
    total += 3                                              # add 3 to 0 andkeep adiing 3 until total is less than 10
    print(total)                                            # 0, 3, 6, 9, stops at 12 because 12>10



for n in range(1, 20):
    if n % 2 == 0:
        continue                                           # continue means skip the current iteration(2,4,8) and move to the next. 
    if n > 9:
        break                                              # break means stop the loop at 9 that's we didn't go past 8 in continue loop.
    print(n)                                                # 1 3 5 7 9

# A loop that asks until the answer is valid
while True:
    answer = input("Type yes: ")                            # as long as you don't type "yes", it will keep asking for input.
    if answer == "yes":                                     # even upper case Yes or YES will not work.  
        break

# ---- NOTE:The most common bug is an endless while loop, because nothing inside changes the condition. Press Ctrl+C to stop a stuck program


# ------                 Task 6.1: Print the multiplication table of a number the user enters (1 to 10). -----------------

number = int(input("Enter a Number (1 to 10): "))

if number < 1 or number > 10:
    print("Please enter a number between 1 and 10.")
else:
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")

# ------             Task 6.2: Print the sum of all numbers from 1 to 100 using a loop, then check it with the formula n * (n + 1) // 2 ------- 

sum = 0;

for i in range (1 ,  101):
    sum += i

n= 100
formula = n * (n + 1) // 2

print(f"Sum Using Loop: {sum}")
print(f"Sum Using Formula: {formula}")

# ------ Task 6.3: Print a right triangle of stars with 5 rows (hint: print("*" * row) ). -------------------

for row in range(1 , 6):
    print("*" * row)
