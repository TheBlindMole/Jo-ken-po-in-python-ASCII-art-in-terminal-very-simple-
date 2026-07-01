import random

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

user_input = input("Hello, welcome to the jo-ken-poh game. You need to choose one of them please: 0. Scissor 1. Rock 2. Paper ")

if user_input.isdigit() and int(user_input) in [0, 1, 2]:
    user_choice = int(user_input)
    computer_choice = random.randint(0, 2)
    print(f"computer chose {computer_choice}")

    if user_choice == 0 and computer_choice == 2:
        print("You win!")
    elif computer_choice == 0 and user_choice == 2:
        print("You lose!")
    elif computer_choice > user_choice:
        print("You lose!")
    elif user_choice > computer_choice:
        print("You win!")
    elif computer_choice == user_choice:
        print("it's a draw!")
else:
    print("You typed a invalid number. You lose! ")