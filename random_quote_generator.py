import random

quotes = [
    "Believe in yourself 💪",
    "Never give up 🚀",
    "Success takes time ⏳",
    "Work hard, dream big 🌟",
    "Stay consistent 🔥"
]

while True:
    input("\nPress Enter to get a quote...")
    
    print("", random.choice(quotes))
    
    again = input("Want another? (y/n):")
    if again.lower() != 'y':
        break