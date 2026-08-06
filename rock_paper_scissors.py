player_one = input("Player #1, enter your name: ")
player_two = input("Player #2, enter your name: ")

player_one_score = 0
player_two_score = 0
tie_score = 0

print(f"\nWelcome {player_one} and {player_two}!")

replay = "yes"

while replay == "yes":

    print(f"\n{player_one}, choose:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    player_one_choice = int(input("Select [1-3]: "))

    while player_one_choice not in [1, 2, 3]:
        print("Not a valid choice.")
        player_one_choice = int(input("Select [1-3]: "))

    print(f"\n{player_two}, choose:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    player_two_choice = int(input("Select [1-3]: "))

    while player_two_choice not in [1, 2, 3]:
        print("Not a valid choice.")
        player_two_choice = int(input("Select [1-3]: "))

    if player_one_choice == player_two_choice:
        print("\nIt's a tie!")
        tie_score += 1

    elif (
        (player_one_choice == 1 and player_two_choice == 3) or
        (player_one_choice == 2 and player_two_choice == 1) or
        (player_one_choice == 3 and player_two_choice == 2)
    ):
        print(f"\n{player_one} wins!")
        player_one_score += 1

    else:
        print(f"\n{player_two} wins!")
        player_two_score += 1

    replay = input("\nDo you want to play again? (yes/no): ").lower()

print("\nFinal Results")
print(f"{player_one}: {player_one_score} wins")
print(f"{player_two}: {player_two_score} wins")
print(f"Ties: {tie_score}")
print("Thanks for playing!")