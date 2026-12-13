import random
choices = ('rock','paper','scissor')
print("It is a rock,paper and sessor game.")
choice1 = input("Enter your choice:")
if choice1 not in choices:
    print("invalid choice!")
    exit()
choice2 = random.choice(choices)
print(f"you chose {choice1}")
print(f"computer chose {choice2}")
if choice1 == 'rock':
    print("🪨")
elif choice1 == 'scissor':
    print("✂️")
elif choice1 == 'paper':
    print("📄")
else:
    print("get lost!")
    exit()
if (choice1 == "rock" and choice2 == "scissor") or (choice1 == "scissor" and choice2 == "paper") or (choice1 == "p" and choice2 == "r"):
    print("you won the game!")

elif (choice2 == "paper" and choice1 == "rock" ) or (choice2 == "rock" and choice2 == "scissor") or (choice2 == "scissor" and choice1 == "paper"):
    print("computer won the game!")