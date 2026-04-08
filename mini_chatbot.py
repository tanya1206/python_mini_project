print("🤖 Chatbot (type 'bye' to exit)")

while True:
    user = input("You:").lower()
    
    if user == "hi" or user == "hello":
        print("Bot: Hello! 😊")
        
    elif "how are you" in user:
        print("Bot: I'm fine, thanks! How about you?")
        
    elif "your name" in user:
        print("Bot: I'm your Python chatbot 🤖")
        
    elif "sad" in user:
        print("Bot: Don't worry, everything will be okay ❤️")
        
    elif "happy" in user:
        print("Bot: that's great to hear! 😄")
        
    elif "bye" in user:
        print("Bot: Goodbye! 👋")
        break
    
    else:
        print("Bot: i don't understand that 😅")