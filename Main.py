"""-----------------------------------------------------------
  Author:       Danell Nuebling
  Class:        CS 113
  Date:         10/18/25
  Assignment1:  Developing a Python Program
  -----------------------------------------------------------"""

import re
import json
import time
from typing import Dict, Any


def gameState() -> Dict[str, Any]:
    return {
        "player_name": "",  # name given by player
        "decisions": [],  # player decisions, for example "Chose sword"
        "outcome": [],  # outcomes of events
        "inventory": [],  # inventory of player
    }


# write state to a JSON
def saveGame(state, filename="save.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


# regex for name input, upper and lower case letters, 2 - 20 characters
NAME_RE = re.compile(r"[A-Za-z]{2,20}$")


# title sequence with name input
def display_title():
    print("Loading")
    dramEffect(5)
    print("\n--------Decisions---------")
    print("---Interactive Text Game---\n")
    print("Instructions: Enter the number of your desired choice on screen to make your decision.")
    nameConfirmed = False
    while (nameConfirmed == False):
        playerName = input("Please enter your character's name: ").strip()
        if not NAME_RE.fullmatch(playerName):  # regex
            print("Invalid name. Try again.")
            continue
        print("\nYour name is " + playerName + "." "\nConfirm?")
        nameConfirmed = yesNoCheck()

    return playerName


# -------IO and UX helpers--------
# simple input validation for yes no questions, returns true if yes
def yesNoCheck():
    print("(1) Yes or (Any) No")
    confCheck = input().strip().lower()
    return confCheck in ("y", "yes", "1")


# pauses with dots for dramatic effect
def dramEffect(halfSeconds):
    for i in range(halfSeconds):
        time.sleep(.5)
        print(".")


# wait for player input to continue dialogue/story
def contBasic():
    input("Press Enter to continue...")
    print("\033[A\033[K", end="")  # moves cursor up, clears that line


# ----Start Story Sequence----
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
    print(
        f"Old Man: Haha! How can I not know the great {name}! You have things to do! Leave this place now and head west!")

    contBasic()
    startSequencePick(state, name)  # pick items sequence

    contBasic()
    startSequenceBye(state, name)  # goodbye sequence


# pick item before leaving cave
def startSequencePick(state, name):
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
    # print the choices on new line
    for num, nameC in items.items():
        print(f"({num}) {nameC}")

    # pick twice
    while len(chosen_items) < 2:
        choice = input(f"\nPick item {len(chosen_items) + 1}: ")

        # input validation
        if choice not in items:
            print("Invalid choice. Try again.")
            continue

        item_name = items[choice]

        # picked the same item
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
    print(f"Old Man: Interesting choices {name}. Now go on!")


# leaving the Old Man for good
def startSequenceBye(state, name):
    print("Choose a response:")
    responses = {"1": "Thank the Old Man", "2": "Write a thank you note", "3": "Offer the man an Onion",
                 "4": "Threaten the man", "5": "Leave"}
    choice = ""
    # print the choices on new line
    while choice not in responses:
        for num, nameC in responses.items():
            print(f"({num}) {nameC}")
        choice = input()

        # input validation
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
                print("You finish the letter and hand it to the Old Man. He reads it.")
                dramEffect(4)
                contBasic()
                print(
                    "Old Man: Sigh... I appreciate the thought, but you're wasting my paper! It took me weeks to make that sheet! Now go on!")

                state["decisions"].append("Waste of paper")
                state["outcome"].append("Left the Old Man on neutral terms")
            else:
                print("You left behind the pen and paper.")
                choice = ""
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
            else:
                print("You have no Onion to offer.")
                choice = ""
        elif choice == "4":
            if "Sword" in state["inventory"]:
                print(f"{name}: Old Man... I'm tired of your attitude. If you don't answer my questions I'll...")
                dramEffect(1)
                contBasic()
                print(f"Old Man: I can't believe this, especially coming from you, {name}. People these days...")
                dramEffect(3)
                print("The Old Man scurries off into the woods...")

                state["decisions"].append("Mean goodbye")
                state["outcome"].append("Left the Old Man on terrible terms")
            else:
                print("The man is Old, but he still has that sword you left behind.")
                choice = ""
        else:
            print("You leave without saying goodbye. How rude.")

            state["decisions"].append("Rude goodbye")
            state["outcome"].append("Left the Old Man on bad terms")


# road outside the cave
def interludeSequenceOne(state, name):
    dramEffect(5)
    print("As you follow the road away from the cave, you come across a fork.")
    dramEffect(3)
    print("Which way do you choose?")
    responses = {"1": "Head west, like the Old Man said.", "2": "Head east and ignore the Old Man.",
                 "3": "Sit down and rest for awhile."}
    choice = ""
    while choice not in responses:
        for num, nameC in responses.items():
            print(f"({num}) {nameC}")
        choice = input()

        if choice not in responses:
            print("Invalid choice.")
            continue
        if choice == "1":
            dramEffect(3)
            print("TO BE CONTINUED")
            dramEffect(3)

            state["decisions"].append("Chose west")
            state["outcome"].append("Followed the Old Man's directions and headed west")
        elif choice == "2":
            dramEffect(3)
            print(
                "The moment you decide to head east and ignore the Old Man's directions you hear a ruffle in the bushes.")
            dramEffect(3)
            print("Before you know it an arrow has struck you in the chest.")
            dramEffect(3)
            contBasic()
            print(f"The story of {name} has come to an end...")
            dramEffect(3)

            state["decisions"].append("Chose east")
            state["outcome"].append("I didn't listen to the Old Man now I'm dead!")
        else:
            print("You sat down and rested for awhile.")
            dramEffect(3)
            choice = ""

            state["decisions"].append("Took a little rest")


def main():
    gameActive = True
    while gameActive:
        state = gameState()
        state["player_name"] = display_title()
        name = state["player_name"]  # for easy reference in dialogue
        print(f"Welcome {name}")
        print("Let your story begin")
        dramEffect(5)
        startSequence(state, name)  # Talk with the Old Man
        contBasic()
        interludeSequenceOne(state, name)  # A fork in the road
        contBasic()

        saveGame(state)
        print("The game has finished, would you like to play again?")
        if not yesNoCheck():
            break
    return 0


if __name__ == "__main__":
    main()
