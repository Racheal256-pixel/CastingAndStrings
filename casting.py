#CASTING
#Type casting is the process of converting a value from one data type to another.
 



#In Python, casting can be implicit (automatic) or explicit (manual) using built-in functions.
#Convert integer into floats
#Example
num_int = 10 # int
num_float = 3.5 # float
result = num_int + num_float
print(result) # Output: 13.5
print(type(result)) # Output: <class 'float'>


#What is the type of the result when you add an integer 7 to a float 2.3?
num_int=7
num_float=2.3
results = num_int + num_float
print(results)
print(type(results))

#Try this code and predict the output:
x = 4
y = 5.0
z = x + y
print(z, type(z))




#Explicit casting

#Converting strings to integers
num_str = "100"
num_int = int(num_str)
print(num_int + 10) # Output: 110


#convert integer into a float

#Convert the integer 12 to a float and multiply by 3.5. What is the result?
x = 5
y = float(x)
print(y) # Output: 5.0
print(type(y))

num=float(12)
print(num)
print(num*3.5)


#Convert Float to Integer
num=int(9.98)
print(num)

#Convert 7.89 into an integer. What is the result?
num=int(7.89)
print(num)
print(type(num))

#If x = 12.0, convert it to int. Does the value change?
x=12.0
y=int(12.0)
print(y)
print(type(y))    # Yes the value changes


#Convert String to Float
num = "12.5"
num_float = float(num)
print(num_float * 2) # Output: 25.0


#Convert "7.2" to a float and add 2.8. What is the result?
num= "7.2"
num_float = float(num)
result = num_float     #The output is 10
print(result + 2.8)

#Convert "10" to float and multiply by 3. What is the output?
num="10"
num_float=float(num)        #The output is 30.0
results=(num_float)
print(results*3)


#Convert to Boolean
print(bool([]))             #The output is false
print(bool([0]))            #The output is true

#Predict the result:
x = ""
y = bool(x)                 # Output is false
print(y)

#Convert "0" to boolean. What is the result?
print(bool(0))     # Output is false

# 3. Convert False to integer and float. Show outputs.
x = int(False)
f = float(False)

#Ask the user for two numbers as input, convert them to integers, add them, and
#display the result.
# Ask the user for two numbers
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
# Convert the inputs to integers
num1 = int(num1)
num2 = int(num2)
# Add the numbers
result = num1 + num2
# Display the result
print("The sum is:", result)


#Ask the user for their age as a string input, convert to integer, and print a message:
# Ask the user for their age as a string
age_str = input("Enter your age: ")
# Convert the string to an integer
age = int(age_str)
# Print a message
print("You are", age, "years old.")



#Convert a float 12.75 to integer, string, and boolean. Print the value and type for
#each conversion.
# Original float
num = 12.75

# Convert to integer
int_num = int(num)
print("Integer:", int_num, "| Type:", type(int_num))

# Convert to string
str_num = str(num)
print("String:", str_num, "| Type:", type(str_num))

# Convert to boolean
bool_num = bool(num)
print("Boolean:", bool_num, "| Type:", type(bool_num))