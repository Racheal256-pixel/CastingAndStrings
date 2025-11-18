#A string is a sequence of characters enclosed in single quotes (') or double quotes (").
name = "Gorret"
greeting = 'Hello'
print(name) # Output: Gorret
print(greeting) # Output: Hello

#1. Single-line strings
#s1 = 'Python'
#s2 = "Python"

#Raw strings (ignore escape sequences):
path = r"C:\Users\Gorret\Documents"
print(path) # Output: C:\Users\Gorret\Documents

#Strings can be treated like arrays of characters.
word = "Python"
print(word[0]) # Output: P (first character)
print(word[-1]) # Output: n (last character)

# Slicing
print(word[0:4]) # Output: Pyth (characters from index 0 to 3)
print(word[2:]) # Output: thon (from index 2 to end)
print(word[:3]) # Output: Pyt (from start to index 2)



#Practice Questions

 # 1. Print the first and last character of "Programming".
print(word[0])           #Output: P
print(word[-1])          #Output: g

 # 2. Extract the substring "gram" from "Programming" using slicing.
word="Programming"
print(word[3:7])                   #Output: gram

# 3. Reverse the string "Python" using slicing.
word="Python"
print(word[::-1])


# Practice Questions 2
# 1. Concatenate "Python" and "Rocks" with a space in between.
message = "python"
print(message + " " + "Rocks") # Python Rocks


# 2. Combine "Data" and "Science" into a single string.
text1 = "Data"
text2 = "Science"
result = text1 + text2
print(result)  # DataScience


# Practice Questions 3
# 1. Print your name and age using f-strings.
name = "Winnie"
age = 21
print(f"My name is {name} and I am {age} years old.")

# 2. Use format() to print "I love Python" with a variable storing "Python".
text = "Python"
print("I love {}".format(text))

# 3. Use % formatting to display "Score: 95%" with a variable score = 95.
score = 95
print("Score: %d%%" % score)
# . Why do we write %%?
# %d is replaced by 95 and no % at the end but %% show 95% on the output/(%% → becomes a single %)
# A single % in Python formatting is special it is used for placeholders (%d, %s, etc.).
# So, to print an actual % symbol, you must do it by writing %%.
# name = "Cathy"
# age = 30
# print("My name is %s and I am %d years old." % (name, age))


# Practice Questions 4
# 1. Convert "python" to "PYTHON".
text = "python"
print(text.upper()) # PYTHON

# 2. Remove extra spaces from " Data Science ".
text = " Data Science "
print(text.strip())

# 3. Replace "Java" with "Python" in "I love Java".
text = "I love Java"
print(text.replace("Java", "Python")) #I love python

# 4. Split "apple,banana,cherry" into a list.
fruits = "apple,banana,cherry"
print(fruits.split(",")) #"apple", "banana", "cherry"

# 5. Join ["Python", "is", "fun"] with spaces to form a sentence.
words = ["Python", "is", "fun"]
print(" ".join(words)) #Python is fun


# Practice Questions5
# 1. Print "Hello" and "Python" on two separate lines.
print("Hello\nWorld")

# 2. Print a path "C:\newfolder\test" correctly using escape characters.
print(r"C:\\newfolder\\test")

# Practice Questions
# 1. Change "Python" to "Pyxhon" by creating a new string.

word = "Python"
new_word = word[:2] + "x" + word[3:]
print(new_word)  # Pyxhon
# |p | y | t | h | o | n |
# |0 | 1 | 2 | 3 | 4 | 5 |


# 2. Try changing a character directly and note the error.
# word = "Python"
# word[2] = "x"
# TypeError: 'str' object does not support item assignment
# Explanation:

# Strings in Python cannot be moved.
# You must always create a new string instead of editing an existing one. just like the  "x" above

