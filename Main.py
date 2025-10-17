"""
9) Save the player's game data (e.g., name, decisions, outcome) to a file in JSON format using the json module """
import re
import json
import time
import os
from typing import Dict, Any, List


def gameState() -> Dict[str, Any]:
    return {
        "player_name": "",
        "decisions": [],  # List[str]
        "outcome": [],  # set at the end
        "inventory": [],
    }


# regex for name input
NAME_RE = re.compile(r"[A-Za-z]{2,20}$")


def display_title():
    print("Loading")
    dramEffect(5)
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


# -------IO and UX helpers--------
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

#----Start Story Sequence----
def startSequence(state, name):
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
    print(f"Old Man: Hello there {name}" + "! Glad to see you are awake!")
    dramEffect(3)
    print("The man stares at you intently with a happy grin on his face, he awaits your response.")
    contBasic()
    dramEffect(4)
    print(f"{name}: I have so many questions. How did I get here? Who are you? Who am I?")
    print("How do you know my name? How long were you watching me sleep in that dark corner?")
    contBasic()
    dramEffect(3)
    print(f"Old Man: Haha! How can I not know the great {name}! You have things to do! Leave this place now and head west!")
    contBasic()
    startSequencePick(state) #pick items sequence
    print(f"Old Man: Interesting choices {name}. Now go on!")
    contBasic()
    startSequenceBye(state, name) #goodbye sequence


def startSequencePick(state):
    dramEffect(4)
    print("But first you must choose two of these three items!")
    contBasic()
    dramEffect(3)
    print("You see a Sword")
    dramEffect(3)
    print("Pen and Paper")
    dramEffect(3)
    print("and a Sack of Onions")
    dramEffect(3)

    items = {"1": "Sword", "2": "Pen and Paper", "3": "Sack of Onions"}

    chosen_items = []

    print("Old Man: Hurry there's no time to waste!")
    for num, nameC in items.items():
        print(f"({num}) {nameC}")

    #pick twice
    while len(chosen_items) < 2:
        choice = input(f"\nPick item {len(chosen_items) + 1}: ")

        if choice not in items:
            print("Invalid choice. Try again.")
            continue

        item_name = items[choice]

        if item_name in chosen_items:
            print("You already picked that item. Choose another one.")
            continue

        # record choice
        chosen_items.append(item_name)
        state["decisions"].append(f"Chose {item_name}")
        state["inventory"].append(item_name)

        print(f"You picked the {item_name}!")

    print("\nYou now have:")
    for item in state["inventory"]:
        print(f"- {item}")

def startSequenceBye(state, name):
    print("Choose a response:")
    responses = {"1": "Thank the Old Man", "2": "Write a thank you note", "3": "Offer the man an Onion", "4": "Threaten the man", "5": "Leave"}
    choice = ""
    while choice not in responses:
        for num, nameC in responses.items():
            print(f"({num}) {nameC}")
        choice = input()

        if choice not in responses:
            print("Invalid choice.")
            continue
        if choice == "1":
            dramEffect(2)
            print(f"{name}: Thank you Old Man. I'll be on my way.")
            dramEffect(1)
            print("You wave goodbye")
            dramEffect(2)
            print("He waves and heads back inside the dank cave")

            state["decisions"].append("Waved goodbye")
            state["outcome"].append("Left the Old Man on good terms")
        elif choice == "2":
            if "Pen and Paper" in state["inventory"]:
                dramEffect(2)
                print("You walk over to a tree and begin to scribble a thank you letter to the Old Man.")
                dramEffect(2)
                print("The Old Man watches you like a hawk wondering what the hell you are doing.")
                contBasic()
                dramEffect(4)
                print("You finished the letter and hand it to the Old Man. He reads it.")
                dramEffect(4)
                contBasic()
                print("Sigh... I appreciate the thought, but you're wasting my paper! It took me weeks to make that sheet! Now go on!")

                state["decisions"].append("Waste of paper")
                state["outcome"].append("Left the Old Man on neutral terms")
        elif choice == "3":
            dramEffect(3)
            if "Sack of Onions" in state["inventory"]:
                print(f"{name}: Here Old Man take an Onion for your troubles.")
                contBasic()
                dramEffect(2)
                print(f"Old Man: Well thank you {name}. Be sure not to tell the King.")
                dramEffect(2)
                print("You can tell the Old Man appreciates the gesture.")

                state["decisions"].append("Layered goodbye")
                state["outcome"].append("Left the Old Man on great terms")
        elif choice == "4":
            if "Sword" in state["inventory"]:
                print(f"{name}: Old Man... I'm tired of your attitude. If you don't answer my questions I'll...")
                dramEffect(1)
                contBasic()
                print(f"Old Man: I can't believe this, especially coming from you, {name}. People these days...")
                dramEffect(3)
                print("The Old Man scurries off into the woods...")

                state["decisions"].append("Sharp goodbye")
                state["outcome"].append("Left the Old Man on terrible terms")
        else:
            print("You leave without saying goodbye. How rude.")

            state["decisions"].append("Rude goodbye")
            state["outcome"].append("Left the Old Man on bad terms")

def interludeSequenceOne(state, name):


def main():
    gameActive = True
    inGame = True
    while gameActive:
        while inGame:
            state = gameState()
            state["player_name"] = display_title()
            name = state["player_name"]  # for easy reference in dialogue
            # save name to JSON here maybe make a function to save strings to JSON
            print(f"Welcome {name}")
            print("Let your story begin")
            dramEffect(5)
            startSequence(state, name)  # talk with the Old Man
            contBasic()
            interludeSequenceOne(state, name)


            print("The game has finished, would you like to play again?")
            inGame = yesNoCheck()
        return 0


if __name__ == "__main__":
    main()
