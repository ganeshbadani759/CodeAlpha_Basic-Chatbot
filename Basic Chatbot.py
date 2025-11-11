def basic_chatbot(): 
    print("=" * 50)
    print("Welcome to the Basic Chatbot!")
    print("Type 'bye' to exit")
    print("=" * 50)
    while True:
        user_input = input("\nYou: ").strip().lower()

        if user_input in ["bye"]:
            print("Bot: Goodbye! Have a great day!")
            break
        
        elif user_input in ["hello", "hi"]:
            print("Bot: Hi! How can I help you?")
        
        elif user_input in ["how are you"]:
            print("Bot: I'm fine, thanks! How about you?")
        
        elif user_input in ["what's your name"]:
            print("Bot: I'm a simple chatbot created in Python!")
        
        elif user_input in ["what can you do"]:
            print("Bot: I can chat with you! Try saying hello, asking how I am, or say bye to exit.")
        
        else:
            print("Bot: I'm sorry, I don't understand that. Can you try rephrasing?")

        if __name__ == "__main__":
             basic_chatbot()
