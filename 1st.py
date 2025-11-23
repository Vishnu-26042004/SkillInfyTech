# ai_chatbot.py
import random
import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Define intents
intents = {
    "admissions": {
        "examples": [
            "How can I apply for admission?",
            "What is the admission process?",
            "When will admissions start?",
            "What are the eligibility criteria?"
        ],
        "responses": [
            "You can apply for admissions through our official college website under the 'Admissions' section.",
            "Admissions usually open in June. Visit the admission portal for details."
        ]
    },
    "exams": {
        "examples": [
            "When are semester exams?",
            "What is the exam schedule?",
            "Where can I download my hall ticket?",
            "When will results be announced?"
        ],
        "responses": [
            "Exam timetables are available on the student portal.",
            "Results are announced within one month after exams."
        ]
    },
    "facilities": {
        "examples": [
            "Tell me about hostel facilities.",
            "Is there a library on campus?",
            "What are sports facilities available?",
            "Is there Wi-Fi on campus?"
        ],
        "responses": [
            "Yes, our campus has hostel, library, sports complex, and high-speed Wi-Fi facilities.",
            "You can check the 'Campus Life' section on the college website for all facilities."
        ]
    },
    "fallback": {
        "responses": [
            "I'm sorry, could you please rephrase that?",
            "I didn’t quite get that. Can you try asking in a different way?"
        ]
    }
}

# Prepare training data
training_sentences, labels = [], []
for intent, data in intents.items():
    if intent != "fallback":
        for example in data["examples"]:
            training_sentences.append(example)
            labels.append(intent)

# Vectorize and train model
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(training_sentences)
clf = LogisticRegression()
clf.fit(X, labels)

# Chat function
def chatbot_response(text):
    X_test = vectorizer.transform([text])
    intent = clf.predict(X_test)[0]
    confidence = max(clf.predict_proba(X_test)[0])
    
    if confidence < 0.5:
        return random.choice(intents["fallback"]["responses"])
    else:
        return random.choice(intents[intent]["responses"])

# Run chatbot
print("🤖 College Helpdesk Chatbot (type 'exit' to quit)")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Chatbot: Goodbye! Have a nice day! 👋")
        break
    response = chatbot_response(user_input)
    print("Chatbot:", response)