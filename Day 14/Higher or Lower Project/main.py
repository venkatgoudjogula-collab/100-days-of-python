from art import logo
from art import vs
from game_data import data
import random




person_a,person_b=random.sample(data,2)

score=0
game_over=False
while not game_over:
    print(logo)
    print(
        f"Compare A: {person_a['name']}, "
        f"a {person_a['description']}, "
        f"from {person_a['country']}."
    )

    print(vs)

    print(
        f"Against B: {person_b['name']}, "
        f"a {person_b['description']}, "
        f"from {person_b['country']}."
    )

    guess = input("Who has more followers? Type 'A' or 'B':").upper()


    #finding followers_count
    follower_a=person_a['follower_count']
    follower_b=person_b['follower_count']
    print(follower_a)
    print(follower_b)

    correct_answer=""
    #determine correct answer
    if follower_a>follower_b:
        correct_answer="A"

    else:
        correct_answer="B"


    if guess==correct_answer:
        score += 1
        print(f"You've right! current score:{score}")

        #winner stays as A
        if correct_answer=="B":
            person_a=person_b
        #Get new B
        person_b=random.choice(data)
        while person_a==person_b:
            person_b=random.choice(data)
    else:

        print(f"Sorry,that's wrong. Final score: {score}")
        game_over=True



