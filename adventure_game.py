# Adventure Game - A text-based adventure where players explore locations, make choices, and find treasure

def start_game():
    """
    Displays the game introduction and gets the player's name.
    Provides the initial choice between exploring a forest or entering a cave.
    """
    print("\n" + "=" * 60)
    print("🏆 TREASURE QUEST: THE LEGENDARY ADVENTURE 🏆")
    print("=" * 60)
    print("\nWelcome, brave explorer!")
    print("You are about to embark on an epic journey to find")
    print("the legendary treasure hidden in an ancient land.")
    print("Make wise choices, and the treasure shall be yours!")
    print("-" * 60)
    
    # Get the player's name and store it in a variable
    player_name = input("\nWhat is your name, adventurer? ")
    print(f"\nGreetings, {player_name}! Your quest begins now...")
    
    # Provide initial choice using a list of valid options
    valid_choices = ["1", "2"]
    
    print("\nYou stand at a crossroads. Two paths lie before you:")
    print("1. A dark forest shrouded in mystery")
    print("2. A mysterious cave echoing with strange sounds")
    
    while True:
        choice = input("\nWhich path do you choose? (1 or 2): ")
        if choice in valid_choices:
            break
        print("Invalid choice. Please enter 1 or 2.")
    
    # Use conditional to direct player to chosen path
    if choice == "1":
        return forest_path(player_name)
    else:
        return cave_path(player_name)


def forest_path(player_name):
    """
    Describes the forest scenario and provides choices.
    Uses if-else structure to handle different outcomes.
    """
    print("\n" + "-" * 60)
    print("🌲 THE DARK FOREST 🌲")
    print("-" * 60)
    print(f"\n{player_name}, you venture into the dark forest.")
    print("Tall trees block out the sunlight, and the air is thick with fog.")
    print("As you walk deeper, you hear the sound of rushing water nearby.")
    print("You also notice a tall tree that might offer a better view.")
    
    print("\nWhat do you do?")
    print("1. Follow the river downstream")
    print("2. Climb the tall tree to scout the area")
    
    valid_choices = ["1", "2"]
    
    while True:
        choice = input("\nYour choice (1 or 2): ")
        if choice in valid_choices:
            break
        print("Invalid choice. Please enter 1 or 2.")
    
    # Handle player choices with if-else structure
    if choice == "1":
        print("\n" + "-" * 60)
        print("🌊 FOLLOWING THE RIVER")
        print("-" * 60)
        print(f"\n{player_name}, you follow the river downstream.")
        print("The sound of water grows louder until you reach a waterfall.")
        print("Behind the waterfall, you discover a hidden cave!")
        print("Inside, you find the LEGENDARY TREASURE! 💎")
        print("\n🎉 CONGRATULATIONS! You have won the game! 🎉")
        return "win"
    else:
        print("\n" + "-" * 60)
        print("🌳 CLIMBING THE TREE")
        print("-" * 60)
        print(f"\n{player_name}, you climb the tall tree.")
        print("From the top, you spot a clearing in the distance.")
        print("But suddenly, a branch breaks beneath you!")
        print("You fall and twist your ankle badly.")
        print("\n💀 GAME OVER: Your adventure ends here.")
        return "lose"


def cave_path(player_name):
    """
    Describes the cave scenario and provides choices.
    Uses conditionals to determine different outcomes.
    """
    print("\n" + "-" * 60)
    print("🦇 THE MYSTERIOUS CAVE 🦇")
    print("-" * 60)
    print(f"\n{player_name}, you enter the mysterious cave.")
    print("The entrance is dark, and you can barely see ahead.")
    print("You notice some dry branches that could be used as a torch.")
    print("The cave seems to go deeper into the mountain.")
    
    print("\nWhat do you do?")
    print("1. Light a torch using the dry branches")
    print("2. Proceed into the darkness without light")
    
    valid_choices = ["1", "2"]
    
    while True:
        choice = input("\nYour choice (1 or 2): ")
        if choice in valid_choices:
            break
        print("Invalid choice. Please enter 1 or 2.")
    
    # Use conditionals to determine the outcome
    if choice == "1":
        print("\n" + "-" * 60)
        print("🔥 LIGHTING THE TORCH")
        print("-" * 60)
        print(f"\n{player_name}, you light a torch with the branches.")
        print("The flickering light reveals ancient writings on the walls.")
        print("Following the symbols, you navigate through the cave safely.")
        print("At the end, you discover a treasure chamber!")
        print("You have found the LEGENDARY TREASURE! 💎")
        print("\n🎉 CONGRATULATIONS! You have won the game! 🎉")
        return "win"
    else:
        print("\n" + "-" * 60)
        print("🌑 INTO THE DARKNESS")
        print("-" * 60)
        print(f"\n{player_name}, you bravely walk into the darkness.")
        print("Without light, you stumble over rocks and lose your way.")
        print("You fall into a deep pit trap!")
        print("\n💀 GAME OVER: Your adventure ends here.")
        return "lose"


def main():
    """
    Main game loop that runs the adventure and provides restart option.
    """
    print("\n" + "=" * 60)
    print("     WELCOME TO THE ADVENTURE GAME!")
    print("=" * 60)
    
    # Game loop - runs until player chooses to quit
    while True:
        # Start the game and get the result
        result = start_game()
        
        # Display final message based on result
        print("\n" + "=" * 60)
        if result == "win":
            print("🏆 You have proven yourself a true treasure hunter!")
        else:
            print("📜 Not all adventures end in glory...")
        print("=" * 60)
        
        # Provide option to restart the game
        print("\nWould you like to play again?")
        print("1. Yes, restart the adventure!")
        print("2. No, exit the game")
        
        restart_choice = input("\nYour choice (1 or 2): ")
        
        if restart_choice != "1":
            print("\n" + "=" * 60)
            print("Thank you for playing TREASURE QUEST!")
            print("May your future adventures be legendary!")
            print("=" * 60 + "\n")
            break
        
        print("\n🔄 Restarting your adventure...\n")


# Run the game when the script is executed
if __name__ == "__main__":
    main()
