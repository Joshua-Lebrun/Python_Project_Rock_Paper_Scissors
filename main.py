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

game_over = False

while not game_over:
    #User's Choice
    users_hand = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

    if users_hand == 0:
        print("0")
        print(rock)

    elif users_hand == 1:
        print("1")
        print(paper)

    elif users_hand == 2:
        print ("2")
        print(scissors)

    else:
        print("Invalid Entry. Try again.")

    #Computer's Choice
    import random

    computers_hand = random.randint(0,2)
    print(f"The computer chose {computers_hand}")

    if computers_hand == 0:
        print(rock)
        if users_hand == 0:
            print("Draw")
        if users_hand == 1:
            print("You Win")
        if users_hand == 2:
            print("You Lose")

    elif computers_hand == 1:
        print(paper)
        if users_hand == 0:
            print("You Lose")
        if users_hand == 1:
            print("Draw")
        if users_hand == 2:
            print("You Win")

    else:
        print(scissors)
        if users_hand == 0:
            print("You Win")
        if users_hand == 1:
            print("You Lose")
        if users_hand == 2:
            print("Draw")

