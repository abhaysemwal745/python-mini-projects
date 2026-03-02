import random
import string

length = int(input("Enter the length of password:"))

q1 = (input("Do you want alphabets in your password (y/n): ")).lower()
q2 = (input("Do you want special characters in your password (y/n): ")).lower()
q3 = (input("Do you want digits in your password (y/n): ")).lower()


choiceString = ""
if q1 == "y":
    choiceString += string.ascii_letters
if q2 == "y":
    choiceString += string.punctuation
if q3 == "y":
    choiceString += string.digits

if not choiceString:
    print("\nYou must select atleast one character type.\n")
    exit()


password = ""
for _ in range(length):
    pass_choice = random.choice(choiceString)
    password += pass_choice


print(f"\nPassword: {password}\n")
