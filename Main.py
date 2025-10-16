"""
3) Ask the player to enter their name or a code name and validate the input using a regular expression; using the re module.

4) Present the user with choices using if/elif/else statements.

5) Use at least two additional functions, aside from main() and display_title(), to control sections of the story.

6) Store the player's decisions in a list.

7) Use a loop to allow the player to replay the game.

8) Include at least one while or for loop and one dictionary to map outcomes.

9) Save the player's game data (e.g., name, decisions, outcome) to a file in JSON format using the json module """
import re


def display_title():
    print("\n--------Decisions---------")
    print("---Interactive Text Game---\n")
    print("Instructions: Enter the number of your desired choice on screen to make your decision.")
    nameConfirmed = False
    while (nameConfirmed == False):
        playerName = input("Please enter your characters name: ") #need to use regex to validate only letters
        print("\nYour name is " + playerName + "." "\nConfirm? (1) Yes or (0) No")
        confCheck = input()
        if (confCheck.lower() == "yes" or confCheck == "1"):
            #save name to json here
            nameConfirmed = True
        else:
            nameConfirmed = False
    return playerName
def yesNoCheck():



def main():
    gameActive = True
    gameState = True
    while (gameActive):
        while (gameState):
            playerName = display_title()
            print("Welcome " + playerName)
            print("The game has finished, would you like to play again? (1) Yes or (0) No")


if __name__ == "__main__":
    main()
