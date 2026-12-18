# Personal Introduction Program
# This program asks the user a few questions and prints a friendly welcome.

print("===================================")
print("       PERSONAL INTRODUCTION")
print("===================================")

name = input("What is your name? ").strip()
age_text = input("How old are you? ").strip()
hobby = input("What is your favorite hobby? ").strip()
city = input("Which city do you live in? ").strip()

# Validate the age so that the program does not accept text or a negative number.
while not age_text.isdigit():
    print("Please enter your age using numbers only.")
    age_text = input("How old are you? ").strip()

age = int(age_text)

print("\n-----------------------------------")
print(f"🎉 Welcome, {name}! 🎉")
print(f"You are {age} years old.")
print(f"You enjoy {hobby}.")
print(f"You live in {city}.")
print("Nice to meet you. Have a wonderful day!")
print("-----------------------------------")
