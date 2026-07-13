 # Loops enables a programmer to perform repeated actions.

word = "Helloworld"
print(word[0])
print(word[1])
print(word[2])
print(word[3])
print(word[4])
print(word[5])
print(word[6])
print(word[7])
print(word[8])
print(word[9])
H
e
l
l
o
w
o
r
l
d
for letter in word:
    print(letter)
H
e
l
l
o
w
o
r
l
d
colors = ['Blue','Green','Black','White','Yellow','Grey']
for i in colors:
    print(i)
Blue
Green
Black
White
Yellow
Grey
for i in range(11):
    print("Cybersecurity")
Cybersecurity
Cybersecurity
Cybersecurity
Cybersecurity
Cybersecurity
Cybersecurity
Cybersecurity
Cybersecurity
Cybersecurity
Cybersecurity
Cybersecurity
for r in range(12):
    print(f"{r}+ 5000 = {r * 50000}")
0+ 5000 = 0
1+ 5000 = 50000
2+ 5000 = 100000
3+ 5000 = 150000
4+ 5000 = 200000
5+ 5000 = 250000
6+ 5000 = 300000
7+ 5000 = 350000
8+ 5000 = 400000
9+ 5000 = 450000
10+ 5000 = 500000
11+ 5000 = 550000
import hashlib

name = "juliet"
Password = "3241"
Age = 27
is_account_active = True

hashed_password =hashlib.sha52(password.encode()).hexdigest()
print(hashed_password)

print(f"username:{username}")
# continuation for the loop
colors = ['Blue','Green','Black','White','Yellow','Grey']
for  item in colors:
    print(item, "is beatiful")
 Blue is beatiful
Green is beatiful
Black is beatiful
White is beatiful
Yellow is beatiful
Grey is beatiful
# student average calculator
students = int(input("Enter number for students: "))
total = 0
scores =[]
for i in range(students):
    score = float(input("Enter score: "))
    scores.append(score)
    total += score
average =total/students

print('Average Score',average)

for s in scores:
    print(s) 
  Average Score 75.0
70.0
60.0
80.0
90.0
 # While loop : 
# While loop runs when the conditions is true and stops when a condition is met.

count = 0
while count <= 10:
 print(count)
 count += 1
0
1
2
3
4
5
6
7
8
9
10
# Battery warning
battery = 0
while battery <=14:
    print("battery low",battery)
    battery += 2
battery low 0
battery low 2
battery low 4
battery low 6
battery low 8
battery low 10
battery low 12
battery low 14
# Password checker
password = "Password123"
attempts_left = 3
user_input =''
while user_input !=password and attempts_left > 0:
    user_input = input("Enter your password: ")
    attempts_left -= 1
    if user_input == password:
        print("Access Granted")
    elif attempts_left > 0:
        print(f"Wrong Password! you have {attempts_left} attempts left")  
    else:
        print("Access denied! you have been locked out")      
       Wrong Password! you have 2 attempts left
       Wrong Password! you have 1 attempts left
       Access Granted
 