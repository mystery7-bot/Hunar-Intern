def chatbot():
    print("=" * 50)
    print("Welcome to Simple Bot!(Type 'exit' to quit)")
    print("=" * 50)
    while True:
        user_input=input("\nYou :").strip().lower()
        if user_input in ["exit","quit","bye","goodbye"]:
            print("Chatbot: Goodbye! Have a great day ahead.")
            break
        elif user_input in ["hi","hello","hey"]:
            print("Chatbot: Hello there! How can I assist you today?")
        elif "how are you" in user_input:
            print("Chatbot: I'm just a computer program,but I'm doing great! How about you?")
        elif "weather" in user_input:
            print("Chatbot: It's look like a bright and sunny day today!Perfect for going outside.")
        elif "help" in user_input:
            print("Chatbot: You can ask me about weather,say hi, or ask me how i am doing")
        elif "who are you" in user_input:
            print("Chatbot: I am simplebot , an if-else rule based Python chatbot!")
        else:
            print("Chatbot: I'm aorry , i don't have a rule set for that query yet.")

if __name__=="__main__":
    chatbot()