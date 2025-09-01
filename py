!pip install textblob
from textblob import TextBlob
import random
from textblob import TextBlob
import random

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        return "Positive 😊"
    elif polarity < 0:
        suggestions = [
            "Take a deep breath, everything will be okay.",
            "How about listening to your favorite song?",
            "Try taking a short walk to refresh your mind."
        ]
        suggestion = random.choice(suggestions)
        return f"Negative 😞\nSuggestion: {suggestion}"
    else:
        suggestions = [
            "Maybe watch a funny video to lighten up!",
            "Take a small break and have a snack.",
            "How about reading something inspiring?"
        ]
        suggestion = random.choice(suggestions)
        return f"Neutral 😐\nSuggestion: {suggestion}"

if __name__ == "__main__":
    print("Sentiment Analysis CLI")
    print("Type 'exit' to quit.\n")
    while True:
        user_input = input("Enter text to analyze: ")
        if user_input.lower() == 'exit':
            print("Exiting Sentiment Analysis CLI.")
            break
        result = analyze_sentiment(user_input)
        print(f"Sentiment: {result}\n")

