
import re
import random
from datetime import datetime


# Predefined chatbot responses
intents = {
    "greeting": {
        "patterns": [r"\bhello\b", r"\bhi\b", r"\bhey\b"],
        "responses": [
            "Hello! How can I help you?",
            "Hi there! Nice to meet you.",
            "Hey! What can I do for you?"
        ]
    },

    "how_are_you": {
        "patterns": [r"how are you", r"how are you doing"],
        "responses": [
            "I'm doing great! Thanks for asking.",
            "I'm fine. How can I help you?"
        ]
    },

    "name": {
        "patterns": [r"your name", r"who are you"],
        "responses": [
            "I'm a Python-based rule-based chatbot.",
            "You can call me CodBot!"
        ]
    },

    "ai": {
        "patterns": [r"what is ai", r"artificial intelligence"],
        "responses": [
            "Artificial Intelligence enables machines to perform "
            "tasks that typically require human intelligence."
        ]
    },

    "python": {
        "patterns": [r"what is python", r"about python"],
        "responses": [
            "Python is a popular programming language used in "
            "AI, machine learning, automation and web development."
        ]
    },

    "thanks": {
        "patterns": [r"\bthanks\b", r"\bthank you\b"],
        "responses": [
            "You're welcome!",
            "Happy to help!"
        ]
    },
    
    "farewell": {
        "patterns": [r"\bbye\b", r"\bgoodbye\b", r"\bexit\b", r"\bquit\b"],
        "responses": [
            "Goodbye! Have a great day.",
            "See you again!",
            "Take care. Thanks for chatting!"       
        ]
    }
}


def get_response(user_input):

    message = user_input.lower().strip()

    for intent in intents.values():

        for pattern in intent["patterns"]:

            if re.search(pattern, message):
                return random.choice(intent["responses"])

    if "time" in message:
        return "Current time: " + datetime.now().strftime("%I:%M %p")

    if "date" in message:
        return "Today's date: " + datetime.now().strftime("%d-%m-%Y")

    return "Sorry, I didn't understand that. Could you rephrase?"


def start_chatbot():

    print("=" * 40)
    print("       WELCOME TO CODBOT")
    print("=" * 40)

    print("Type 'exit' to end the conversation.")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower().strip() in ["exit", "quit", "bye"]:
            print("CodBot: Goodbye! Have a great day.")
            break

        response = get_response(user_input)

        print("CodBot:", response)


if __name__ == "__main__":
    start_chatbot()
