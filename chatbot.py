def chatbot():

    print("================================")
    print("   Welcome to Python Chatbot")
    print("================================")
    print("Type 'bye' to exit")

    while True:

        user = input("\nYou: ").lower().strip()

        if user == "hello":
            print("Bot: Hi! How can I help you?")

        elif user == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user == "good morning":
            print("Bot: Good morning! Have a nice day.")

        elif user == "good night":
            print("Bot: Good night! Sweet dreams.")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "what is your name":
            print("Bot: I'm Python Bot.")

        elif user == "what can you do":
            print("Bot: I can answer simple questions.")

        elif user == "what is python":
            print("Bot: Python is a programming language.")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "how old are you":
            print("Bot: I'm just a computer program.")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand.")


chatbot()
