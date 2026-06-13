import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images=[rock,paper,scissors]

user_choice=int(input("What do you choose? Type 0 for rock,1 for paper,2 for scissors  \n"))
#0,1 or 2
print(f"Your choice is {user_choice}")
if user_choice>=0 and user_choice<=2:
    print(game_images[user_choice])


computer_choice=random.randint(0,2)
print(f"computer_choice is: {computer_choice}")
print(game_images[computer_choice])

#comparison
if user_choice==0 and computer_choice==2:
    print("You win!")
elif user_choice==2 and computer_choice==0:
    print("You lose")
elif user_choice<computer_choice:
    print("You Lose")
elif  user_choice==computer_choice:
    print("It's a Draw")
elif user_choice>computer_choice:
    print("You Win!")
else:
    print("Invalid choice")

