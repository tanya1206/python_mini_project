import re
import random
import string

def check_password(password):
    strength = 0
    remarks = []

    if len(password) >= 8:
        strength += 1
    else:
        remarks.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        remarks.append("Add uppercase letter")

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        remarks.append("Add lowercase letter")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        remarks.append("Add a number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        remarks.append("Add special character")

    if strength <= 2:
        level = "❌ Weak"
    elif strength <= 4:
        level = "⚠️ Medium"
    else:
        level = "✅ Strong"

    print("\nStrength:", level)
    print("Score:", strength, "/5")

    if remarks:
        print("\nSuggestions:")
        for r in remarks:
            print("-", r)


def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    print("\n🔐 Generated Password:", password)


while True:
    print("\n🔐 Password Tool")
    print("1. Check Password Strength")
    print("2. Generate Password")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        pwd = input("Enter password: ")
        check_password(pwd)

    elif choice == "2":
        length = int(input("Enter length: "))
        generate_password(length)

    elif choice == "3":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice")