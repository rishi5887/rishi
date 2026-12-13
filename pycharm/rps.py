import random
Name = input("Enter your name:\n--")
choices = ["rock","paper","scissors"]
player_choice = input("Enter your choice(rock,paper,scissors):\n--")
computer_choice = random.choice(choices)
print(f"computer chose:{computer_choice}\n")

if player_choice == computer_choice:
    print("TIE!")
elif (player_choice , computer_choice) in [
     ('paper','rock'),
    ('scissors','paper'),
    ('rock','scissors'),
]:
    print(f"{Name} wins!")

else:
    print("computer wins!")