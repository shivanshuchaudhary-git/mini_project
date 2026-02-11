import random





user_input = int(input("What do you choose ? choose 0 for Rock  and 2 for Scissors and 1 for Paper\n"))
if user_input == 0:
    print( '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
''')
elif user_input == 1:
    print('''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
''')
elif user_input == 2:
    print('''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
''' )

else:
    print("You choose a wrong input . Game Over ! ")

computer_choice = random.randint(0,2)
if computer_choice == 0:
    print(f"Computer choose {computer_choice}:")
    print('''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
''')
elif computer_choice == 1:
    print(f"Computer choose {computer_choice}:")
    print(''' 
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
''')
else:
    print(f"Computer choose {computer_choice}:")
    print('''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
''')
if user_input == computer_choice:
    print("It's a tie!")

elif user_input == 0 and computer_choice == 1:
    print("You Lose")

elif user_input == 1 and computer_choice == 0:
    print("You Win")

elif user_input == 2 and computer_choice == 0:
    print("You Lose")

elif user_input == 0 and computer_choice == 2:
    print("You Win")

elif user_input == 1 and computer_choice == 2:
    print("You Lose")

elif user_input == 2 and computer_choice == 1:
    print("You Win")

else:
    print("can't understand ! ")


