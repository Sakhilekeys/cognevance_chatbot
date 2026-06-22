import re
import random

print("--- Initializing NLP Chatbot Framework ---")

# 1. Training Data: Defined conversational intents, patterns, and responses
conversational_data = {
    "greeting": {
        "patterns": [r"\bhi\b", r"\bhello\b", r"\bhey\b", r"\bgreetings\b"],
        "responses": ["Hello! How can I assist you with your AI learning today?", "Hey there! What are we building next?", "Greetings! How can I help?"]
    },
    "identity": {
        "patterns": [r"who are you", r"your name", r"what are you"],
        "responses": ["I am an intelligent NLP chatbot designed for your Cognevance assignment.", "You can call me your AI assistant!"]
    },
    "project_help": {
        "patterns": [r"level 3", r"predictive analytics", r"next project", r"tasks"],
        "responses": ["Level 3 is an advanced pipeline involving model training, evaluation, and deployment using Flask or FastAPI!", "We will tackle predictive analytics next!"]
    },
    "goodbye": {
        "patterns": [r"\bbye\b", r"goodbye", r"exit", r"quit"],
        "responses": ["Goodbye! Keep coding!", "See you later! Good luck with your submissions."]
    }
}

def match_intent(user_input):
    # Basic NLP: Lowercase and strip whitespace for uniform processing
    cleaned_input = user_input.lower().strip()
    
    # Intent recognition using regex pattern matching
    for intent, data in conversational_data.items():
        for pattern in data["patterns"]:
            if re.search(pattern, cleaned_input):
                return intent
    return "unknown"

def generate_response(intent):
    if intent == "unknown":
        return "I'm still learning! Could you rephrase that using different keywords?"
    return random.choice(conversational_data[intent]["responses"])

# 2. Simulate Chatbot Interface Processing Matrix
test_queries = [
    "Hello there!",
    "Who are you exactly?",
    "Can you give me info on the predictive analytics level 3 task?",
    "Goodbye for now!"
]

print("\n--- Running Interactive Conversation Tests ---")
for query in test_queries:
    matched = match_intent(query)
    reply = generate_response(matched)
    print(f"\nUser: {query}")
    print(f"Chatbot [Intent: {matched}]: {reply}")