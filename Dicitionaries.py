 
#                                                     # Part 3: Data and functions
#                                                     # 
   
# #------------------------------                     Topic 9: Dictionaries  ----------------------------------
# #       A dictionary stores key: value pairs. Look things up by key instead of by position.
   

student = {"name": "Ali", "age": 21, "courses": ["math", "cs"]}
print(student["name"])                                                      # Ali
print(student.get("phone"))                                                 # None (no crash if missing)
print(student.get("phone", "n/a"))                                          # n/a (custom default)


student["age"] = 22                                                         # update
student["city"] = "Lahore"                                                  # add
del student["city"]                                                         # remove

for key, value in student.items():
    print(key, "->", value)
print(student.keys())
print(student.values())

print("name" in student)                                                    # True (checks keys)

# Counting with a dictionary

counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)                                                              # {'b': 1, 'a': 3, 'n': 2}   
    
    
# -----------  Task 9.1: Create a dictionary of 4 countries and their capitals. Ask the user for a country and print its capital, or "Unknown" if it is not there.    

countries_capital = {
    "afghanistan" : "Kabul", 
    "pakistan"    : "Islamabad",
    "bangladesh"  : "Dhaka",
    "turkey"      : "Istanbul",
    "indonesia"   : "Jakarta"
    }
country_name = input("Enter Country: ").lower()
if country_name in countries_capital:
    print(countries_capital[country_name])
else:
    print("Unknown, Not here!")     

# ---------------------------

country_name = input("Enter Country: ").lower()

print(countries_capital.get(country_name, "Unknown"))

# ---------     Task 9.2: Count how many times each word appears in the sentence "the cat and the hat and the bat" (hint: .split() ). -----


counts = {}
for st in "the cat and the hat and the bat".split() :
    counts[st] = counts.get(st, 0) +1
print(counts)

#---------------
    
sentence = "the cat and the hat and the bat"

words = sentence.split()

counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1

print(counts)
