import random
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

if length <= 0:
    print("Please enter a valid password length!")

else:
    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("Generated Password:", password)

print("Thank you for using Password Generator!")