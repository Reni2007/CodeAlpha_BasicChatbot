# ==========================================
# CodeAlpha Internship - Task 4
# Basic Rule-Based Chatbot
# Author: Reni Jose
# ==========================================

def chatbot():
    print("=" * 50)
    print("        Welcome to CodeAlpha ChatBot")
    print("=" * 50)
    print("Type 'bye' anytime to end the chat.\n")

    while True:
        user = input("You: ").lower().strip()

        if user == "hello" or user == "hi" or user == "hey":
            print("Bot: Hello! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm doing great. Thanks for asking!")

        elif user == "what is your name":
            print("Bot: My name is CodeAlpha Bot.")

        elif user == "who created you":
            print("Bot: I was created using Python for the CodeAlpha Internship.")

        elif user == "what can you do":
            print("Bot: I can answer simple questions and chat with you.")

        elif user == "python":
            print("Bot: Python is a popular and beginner-friendly programming language.")

        elif user == "thank you" or user == "thanks":
            print("Bot: You're welcome!")

        elif user == "good morning":
            print("Bot: Good morning! Have a wonderful day.")

        elif user == "good evening":
            print("Bot: Good evening! Hope you had a great day.")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that. Please try another question.")

print("Starting ChatBot...\n")
chatbot()