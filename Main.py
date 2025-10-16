"""
3) Ask the player to enter their name or a code name and validate the input using a regular expression; using the re module.

4) Present the user with choices using if/elif/else statements.

5) Use at least two additional functions, aside from main() and display_title(), to control sections of the story.

6) Store the player's decisions in a list.

7) Use a loop to allow the player to replay the game.

8) Include at least one while or for loop and one dictionary to map outcomes.

9) Save the player's game data (e.g., name, decisions, outcome) to a file in JSON format using the json module """
import re
import time
import os

NAME_RE = re.compile(r"[A-Za-z]{2,20}$")

def display_title():
    print("\n--------Decisions---------")
    print("---Interactive Text Game---\n")
    print("Instructions: Enter the number of your desired choice on screen to make your decision.")
    nameConfirmed = False
    while (nameConfirmed == False):
        playerName = input("Please enter your character's name: ").strip()
        if not NAME_RE.fullmatch(playerName):
            print("Invalid name. Try again.")
            continue
        print("\nYour name is " + playerName + "." "\nConfirm?")
        nameConfirmed = yesNoCheck()

    return playerName


def yesNoCheck():
    print("(1) Yes or (0) No")
    confCheck = input()
    if (confCheck.lower() == "yes" or confCheck == "1"):
        return True
    else:
        return False

def dramEffect(halfSeconds):
    for i in range(halfSeconds):
        time.sleep(.5)
        print(".")

def contBasic():
    input("Press Enter to continue...")
    print("\033[A\033[K", end="")  # moves cursor up, clears that line

def startSequence(playerName):
    print("Suddenly you are awoken. You breathe in thick, musty air, and hear water dripping from the ceiling.")
    contBasic()
    print("You rise, and look around. You are in a dark, dank cave, sitting on a makeshift cot.")
    contBasic()
    print("You have no idea how you got here. What year it is or who you are.")
    contBasic()
    dramEffect(3)
    print("As you look around the bare cave you can't shake the feeling you're being watched.")
    contBasic()
    dramEffect(5)
    print("You make out a figure in the shadows. As you approach he speaks.")
    contBasic()
    print("Old Man: Hello there " + playerName + "! Glad to see you are awake!")
    dramEffect(3)
    print("The man stares at you intently with a happy grin on his face, he awaits your response.")
    contBasic()
    dramEffect(4)
    print(playerName + ": I have so many questions, how did I get here? Who are you? Who am I?")
    print("How do you know my name? And how long were you watching me sleep in that dark corner?")
    contBasic()
    dramEffect(3)
    print("Old Man: How can I not know the great " + playerName + "! You have things to do! Leave this place and head west!")
    dramEffect(1)
    print("But first you must choose two of these three items!")
    contBasic()
    dramEffect(3)
    print("You see a Sword")
    dramEffect(3)
    print("Pen and Paper")
    dramEffect(3)
    print("and an Onion")
    dramEffect(3)

def main():
    gameActive = True
    inGame = True
    while gameActive:
        while inGame:
            playerName = display_title()
            # save name to JSON here maybe make a function to save strings to JSON
            print("Welcome " + playerName)
            print("Let your story begin")
            dramEffect(5)
            startSequence(playerName) #talk with the Old Man

            print("The game has finished, would you like to play again?")
            inGame = yesNoCheck()
        return 0


if __name__ == "__main__":
    main()
