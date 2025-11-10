def chatbot_response(user_input):
    user_input = user_input.lower()

    # Greetings
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I assist you today?"
    elif "how are you" in user_input:
        return "I'm fine! Thanks for asking."

    # FAQs
    elif "your name" in user_input:
        return "I am a Rule-Based Chatbot."
    elif "what can you do" in user_input:
        return "I can respond to simple text messages using rule-based logic."

    # Goodbye
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day."

    # Default response
    else:
        return "I am not sure how to respond to that."

# Chat Loop
print("Chatbot is running. Type 'bye' to exit.\n")
while True:
    user_message = input("You: ")
    reply = chatbot_response(user_message)
    print("Bot:", reply)
    if "bye" in user_message.lower():
        break
