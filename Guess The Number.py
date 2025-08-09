#This is a game where the primary objective is to guess what number will be generated.
#For each number that you guess correctly that will equal one point. First to 5 points wins.
#Maximum players is 2. Minimum 4.

import random
def random_number():
    return random.randint(1, 5)
while True:
    try:
        num_of_players = int(input("Enter number of players: "))
        if 2 <= num_of_players <=4:
            break
        else:
            print("\nMin Players:2 Max Players:4 ")
    except ValueError:
            print("\nPlease enter a number between 2 and 4")

round_count = 0

usernames = []
for i in range(num_of_players):
    name = input("Make a username: ").upper().strip()
    usernames.append(name)

while True:
    if num_of_players < 2 or num_of_players > 4:
        print("\nMin Players:2 Max Players:4 ")
        num_of_players = int(input("\nEnter number of players: "))
    else:
        print(f"\nYou are playing with {num_of_players} players! ")
        break

print("\nWelcome to GigaVon Game #1 \nTry to guess the random number between 1 and 5.\n"
      "Each correct guess is equal to one point! First to five point wins. Good Luck!")

max_points = 2
intial_player_score = [0 for _ in range(num_of_players)]

print(f"\nAll {num_of_players} players are starting with a score of {intial_player_score[0]}")
while True:
    round_count += 1
    answer = random_number()
    print(f"\nRound {round_count} Begins!")
    for player_idx in range(num_of_players):
        player_guess = int(input(f"\n{usernames[player_idx]} Enter your guess: "))
        if player_guess == answer:
            intial_player_score[player_idx] += 1
            print("\nGood job! you guessed the correct number!")
            print(f"You are now at {intial_player_score[player_idx]} points!")

        if intial_player_score[player_idx] >= max_points:
            print(f"\nCongratulations! {usernames[player_idx]} wins!")
            quit()

        if player_guess != answer:
            print("\nYou guessed incorrectly!")
            print(f"\n You still have {intial_player_score[player_idx]} points! lol.")
    print(f"\n\nThe correct answer was {answer}")