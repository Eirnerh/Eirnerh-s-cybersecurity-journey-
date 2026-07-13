# Data type Conversion ----> conversion of a value from one data point to another
#TYPES
# implicit --> this automatically assigns the value to the right data type
# Explicit ---> The user converts the datatype for a variable

# Implicit
x = 50
type(x)
#explicit
y = 200
z = "500"
print((y)+int(z))
# input function ----> used to collect data from a user in a program
name = input("Enter your name").strip()
print(name)
pin = int(input("Enter Your pin: "))
print(pin)
# Operators are special symbols that perfom operations in a profram
""""
Arithmetric Operators
Addition ---> (+)
Subtraction ---> (-)
Multiplication ---> (*)
Division -----> (/)
Floor Division ----> (//)
Exponential ----> (**)
Modulus ---> (%)
"""
num = 70
num1 = 60
print (f"{num}+{num1}={num +num1}")
print (f"{num}-{num1}={num -num1}")
print (f"{num}*{num1}={num *num1}")
print (f"{num}/{num}={num /num1}")
print (f"{num}//{num1}={num //num1}")
print (f"{num}**{num1}={num **num1}")
print (f"{num}%{num1}={num %num1}")
70+60=130
70-60=10
70*60=4200
70/70=1.1666666666666667
70//60=1
70**60=508021860739623365322188197652216501772434524836001000000000000000000000000000000000000000000000000000000000000
70%60=10
 # Assignment Operator --->  (=)
 """"
 Comparism Operators 
 Greater than (>)
 Less Than (<)
 Greater than or equal to (>=)
 Less than or equal to (<=)
 Not equal to (!=)
 """
 Num = 62
 Num1= 60
 print(f'{Num}>{Num1} = {Num > Num1}')
 print(f'{Num}<{Num1} = {Num < Num1}')
 print(f'{Num}=={Num1} = {Num == Num1}')
 print(f'{Num}>={Num1} = {Num >+ Num1}')
 print(f'{Num}<={Num1} = {Num <= Num1}')
 print(f'{Num}!={Num1} = {Num != Num1}')
62>60 = True
62<60 = False
62==60 = False
62>=60 = True
62<=60 = False
62!=60 = True
# Logical Operators ---> (and,or,not)
word = True
word1 = False
print(word and word1)
print(word or word1)
print(not word)
print(not word1)
False
True
False
True
# Membership Operators -----> Check if an item exists --> (in, not in)
place ='Nyanya'
print ('N'in place)
print ('a' not in place)
True
False
# Identity operator ----> (is,is not)
WORD ="Early"
WORD1 = 'Late'
print(WORD is WORD1)
print(WORD is not WORD1)
False
True
name = input("Enter name:")
role = input("Enter role:")
shift =input("Enter Shift:")

print('====Welcome to your cyber dashboard====')
print(f"user: {name}")
print(f"role: {role}")
print(f"shift: {shift}")
====Welcome to your cyber dashboard====
user: Ene
role: Admin
shift: Afternoon

