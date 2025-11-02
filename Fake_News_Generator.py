
import random


subjects = [
    "Shah Rukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai Car"
    "A Group of Monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from delhi",
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "Declares war on",
    "Order",
    "celeberates",
]

places_or_things = [
    "at Red Fort",
    "in Mumbai Local Train",
    "a plate of kachori"
    "inside parliament"
    "at Ganga Ghat"
]

while True:
    subject = random.choice(subjects)
    actions = random.choice(actions)
    places_or_things = random.choice(places_or_things)

    headline = f"Breaking NEWS: {subject} {actions} {places_or_things}! "
    print("\n" + headline)

    user_input = input("Generate another headline? (yes/no):").strip()
    if user_input == "no":
        break

# print goodbye message
print("\nThank you for using the Fake News Headlines Generator. Have a fun day ")
