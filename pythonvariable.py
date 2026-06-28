# variable example 

x = 5
y = 10
z = x + y
print("The value of z is:", z)
# variable reassignment
x = 20
print("The new value of x is:", x)
# variable types
name = "Alice"
age = 30
is_student = True
print("Name:", name)
print("Age:", age)


print("Is student:", is_student)
# variable naming rules
# valid variable names

my_variable = 100
myVariable = 200


# invalid variable names
# 1variable = 300  # starts with a number           
# my-variable = 400  # contains a hyphen
# my variable = 500  # contains a space
# variable scope
def my_function():
    local_variable = "I am local to the function"
    print(local_variable)
my_function()
# print(local_variable)  # This will raise an error because local_variable is not defined outside the function
    