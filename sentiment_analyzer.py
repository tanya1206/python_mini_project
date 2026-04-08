text = input("Enter a sentence :").lower()

positive_words = ["good", "happy", "love", "great", "awesome"]
negative_words = ["bad", "sad", "hate", "angry", "worst"]

positive_score = 0
negative_score = 0

for word in positive_words:
    if word in text:
        positive_score += 1
        
for word in negative_words:
    if word in text:
        negative_score += 1
        
if positive_score > negative_score:
    print("😊 Positive Sentiment")
elif negative_score > positive_score:
    print("😡 Negative Sentiment")
else:
    print("😐 Neutral Sentiment")