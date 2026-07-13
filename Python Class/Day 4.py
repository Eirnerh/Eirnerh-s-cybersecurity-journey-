import random
selection = ['rock','paper',['scissors']]
computer = random.choice(selection)
user = input("Enter your selection")
if user not in selection:
    print("invalid selection.")
elif user == 'rock' and computer == 'scissors':
    print("you won, computer chose", computer)
elif user == 'paper' and computer =='rock':
    print("you won, computer chose", computer)
elif user == 'scissors' and computer == 'paper':
    print("you won, computer chose", computer)
else:
    print("you lost,computer chose", computer)