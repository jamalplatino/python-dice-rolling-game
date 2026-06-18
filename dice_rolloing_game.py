import random

def roll_dice():
    while True:
        command = input("Would you like to roll the dice (Y/N/X): ").lower()
        
        if command == 'y':
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            print(f"{dice1}, {dice2}")
        elif command == 'n':
            print("You skipped your turn")
        elif command == 'x':
            print("End of game")
            break
        else:
            print("Wrong choice, enter Y, N, or X")

roll_dice()