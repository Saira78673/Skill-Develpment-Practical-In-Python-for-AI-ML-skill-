# Slide practice set
# ............Lab task 1 ..........
# Defining a Function 
# def gree_student(name):
#     print("Wellcome to Ai Class", name)
    
# # Calling the function
# gree_student("Saira")
# gree_student("Saleem")

# ..........Lab task 2 ............

# # Global varriable
# message ="I am a Global varriable"

# def test_scope():
#     # Local variable (only exists inside this function)
#     message = "I am a Local variable"
#     print("Inside the function:",message)

# test_scope()
# print("Outside the function:",message)
# ..........Task 3 lambda Expression.............
# A lambda funcation that add 10 to the number passed in as an argument

# add_ten = lambda a:a+10
# print("Lambda Result:" , add_ten(5))
# # A lambda  function that multiplies two arguments 

# mul = lambda a, b:a*b
# print(" Lambda Multiplication:", mul(5,6))

# ................Task 4 Map and filter.............
numbers = [1 ,2 ,3 ,4, 5 , 6]

#  map: squaring every number in the list
sq_numbers = list(map(lambda x:x**2,numbers))
print("Map (squared):",sq_numbers)

# Filter: extracting only numbers greater then 3
filter_numbers =list(filter(lambda x:x>3,numbers))
print("filter(Greater then 3):",filter_numbers )

# # /////////// My dream in coding language////////////////////////
# #  Global Varriable 
# saira = " I am the future Css Army officer Inshallah"

# def css_officer():
#     # Local varriable
#     saira = "I can fulfuil dream of became an PMA candidate Inshallah"
#     print("Inside a funcation cuz i am local varriabel:",saira)

# css_officer()
# print("Global varibale outside the funcation:" ,saira)