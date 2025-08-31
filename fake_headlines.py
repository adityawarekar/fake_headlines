#import the random modeule
import random

#2 - create subjects
subjects = [
    "Shahrukh khna",
    "Virat kholi",
    "Deep zade",
    "Ms dhoni",
    "Pm modi"
    "A Group of Monkeys",
    "Chief Minster Deva Bhau",
    "A mumbai Cat"
]

actions = [
    "launches",
    "cancles",
    "dance with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at Red fort",
    "in Mumbai Local Train",
    "a plate of samosa",
    "at Ganga Ghat",
    "during IPL Match",
    "at India Gate"
]

#3 start the headline generatiiion loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)
    
    headline = f" BREAKING NEWS: {subject} {action} {places_or_thing} "
    print("\n" + headline)
    
    user_input = input("\nDo you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

#print goodbye message
print("\nThanks  for using the Fake News Headline Generator. Have a fun day")    
    