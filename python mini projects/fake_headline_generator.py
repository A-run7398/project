#1 import the random module

import random

#2 - create subjects

subjects = [
    "virat kholi",
    "a mumbai cat",
    "nirmala sitharaman",
    "auto rickshaw",
    "shahrukh khan",
    "a cricket match"
]

actions = [
    "launches",
    "cancles",
    "dance with",
    "eats",
    "declares",
    "orders",
    "celebrates"
]

places = [
    "at red fort",
    "in mumbai",
    "on the streets",
    "at the local park",
    "in a crowded market",
    "near the train station",
    "at the beach"

]

#3 start the headline generation loop


while True:
    subjects = random.choice(subjects)
    actions = random.choice(actions)
    places = random.choice(places)

    headline = f"Breaking News: {subjects} {actions} {places}!"
    print("\n" + headline)

    user_input = input("\nDo you want to generate another headline? (yes/no): ").strip().lower()
    if user_input != "yes":
        break
#4 print goodbye message
print("\nThank you for using the Fake Headline Generator!")
