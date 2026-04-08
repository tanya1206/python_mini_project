import random
import string

print("🔐 Random Password Generator")

length = int(input("Enter password length: "))

# Combine all characters
characters = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = ""
for i in range(length):
    password += random.choice(characters)

print("Your password is:", password)