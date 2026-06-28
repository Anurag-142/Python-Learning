# Python Conditions and If statements
# Python supports the usual logical conditions from mathematics:
# Equals: a == b
# Not Equals: a != b
# Less than: a < b
# Less than or equal to: a <= b 
# Greater than: a > b
# Greater than or equal to: a >= b  
# These conditions can be used in several ways, most commonly in "if statements" and loops. An "if statement" is written by using the if keyword.
a = 33  
b = 200
if b > a:
  print("b is greater than a")
# Elif
# The elif keyword is pythons way of saying "if the previous conditions were not true, then try this condition".
a = 33  
b = 33
if b > a:
  print("b is greater than a")  
  
elif a == b:
  print("a and b are equal")    
# Else
# The else keyword catches anything which isn't caught by the preceding conditions.
a = 200
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")
else:
  print("a is greater than b")
  
# Multiple Statements in If Block  
  age = 20
if age >= 18:
  print("You are an adult")
  print("You can vote")
  print("You have full legal rights")
  
  # Using Variables in Conditions
a = 33
b = 200 
if b > a:
  print("b is greater than a")
  
  is_logged_in = True
if is_logged_in:
  print("Welcome back!")
  
  # Python Logical Operators
# Logical operators are used to combine conditional statements:
# and - Returns True if both statements are true    
# or - Returns True if one of the statements is true
# not - Reverse the result, returns False if the result is true
a = 200
b = 33  
c = 500
if a > b and c > a:
  print("Both conditions are true")
if a > b or a > c:
  print("At least one of the conditions is true")
if not a > b:
  print("a is not greater than b")  
    
# Nested If Statements  
x = 41
if x > 10:  
  print("Above ten,")  
  if x > 20:
    print("and also above 20!")
  else:
    print("but not above 20.")  
    
    # The pass Statement
# if statements cannot be empty, but if you for some reason have an if statement with no content, put in the pass statement to avoid getting an error.
a = 33
b = 200 
if b > a:
  pass  
