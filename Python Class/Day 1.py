#  1 Variable --> is simply a box that stores or carries information
#  2 We create a variable using the assignment operator (=)
#  3
#  4 Rules to follo when creating a variable
#  5-----------------------------------------------------------------
#  6 1. A variable cannot be created starting with a number
#    2. variables cannot be created using spaces or caught having space , instead an underscore is used
#    3 Variables are case sensitive
#    4 We do not need special characters when creating a variable
#    5 We do not use key reserve words to creat a variable (e.g if, elif, for while.....etc)
#    = is called an assignment operator
# )number= 5
# print(number)
number2 = 50
type(number2)
number1 = 32
print(number1)



info = "coding is fun"
info1 = 'HAPPY WEDNESDAY'
print(info.upper()) # --> Uppercase
print(info1.lower()) # --> Lowercase
print(info1.capitalize()) #---> First letter uppercase
print(info.title()) # ----> First letter of each word uppercase
print(info.split()) # ---> Split each word
print(info.strip()) # --> Remove unecessary spaces
print(info1.replace("WEDNESDAY" , "THURSDAY"))



ip = "192.148.2.1"
port = "22"
target = ip + ":" + port
print(target)

type(port)# variable and variable
protocol = "https"
domain = "apple.com" 

url = protocol + "://"+ domain
print(url)Action = "going" 
Place = "school"

# Fstring method
sentence = f"I am {Action} to {Place}"
print(sentence)
print(f"my name is {Name} and i am from {State} state")# String Formatting -----> injecting variables into strings
#Format method
# F- string method


# Format method
Name = "Blessing"
State = "Anambra"

statement = "My name is {Name} and i am from {State} state."
print(statement.format(Name=Name, State=State))
Action = "going" 
Place = "school"# --> Comment
# Multi line string (''',"""")
Information =""""
Personal Information
Name: Joy
Age: 16
Nationality: Nigeria
Occupation: Student
"""
print(Information)
Ofure_is_male = False
type(Ofure_is_male)
height = 6.4
type(height)