# ----------------------------------        Topic 11: Strings in depth        -------------------------------------

# #      Strings are immutable sequences of characters, so many list ideas (indexing, slicing, looping) work on them


text = " Hello, Python World "

print(text.strip())                                                     # remove outer spaces

print(text.lower(), text.upper())                                       # lower case or Upper Case
print(text.strip().replace("World", "Everyone"))                        # replace the 'World' with "Everyone"

print(text.split(","))                                                  # this is how this prints [' Hello', ' Python World ']
print("-".join(["a", "b", "c"]))                                        # a-b-c puts '-' between abc

word = "python"

print(word[0], word[-1], word[1:4])                                     # p n yth
print(word[::-1])                                                       # nohtyp

print(word.capitalize(), word.title())                                  # works the same 'Python' , 'Python'                      

print(word.startswith("py"), word.endswith("on"))                       # Boolean True , True

print(word.find("th"), word.count("o"))                                 # th at index 2 , only 1 'o' in word python
print("42".isdigit(), "abc".isalpha())                                  # 42 isdigit True, abc isalpha True , 
print("42abc".isalnum())                                                # 42abc isalnum True "alphanumeric"

print("Tab\tseparated", 'single quotes work too')                       # \t inserts a horizontal tab(4 spaces) between Tab and separated.

multi = """This text                                                       
    spans several lines"""                                               # ''',"""" are use to write Paragraphs in Python


# -----     Task 11.1: Check whether a word entered by the user is a palindrome (reads the same forwards and backwards), ignoring capital letters.

word = input("Enter Your Word: ").lower()
print(word)
print(word[::-1])

if word == word [::-1]:
    print("The Word is Palindrome!")
else:
    print("Not a Palindrome Word!")    

#-----------                       Task 11.2: Count the vowels in a sentence the user types      -------------------------------

vowels = "a,e,i,o,u"

sentence = input("Enter Your Sentence: ")

count = 0

for letter in sentence :
    if letter in vowels:
        count += 1
print("The Number of Vowels are: " , count)        
