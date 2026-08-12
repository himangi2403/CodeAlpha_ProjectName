# Task 4
def get_bot_response(user_message):
    # Standardize input to lowercase for easier matching
    message = user_message.strip().lower()

    # Rule-based conditional responses
    if "hello" in message or "hi" in message:
        return "Hi there! How can I help you today?"
    elif "how are you" in message:
        return "I'm doing well, thank you for asking! How are you?"
    elif "thanks" in message or "thank you" in message:
        return "You're very welcome!"
    elif "name" in message:
        return "I am a simple Python chatbot created for this task."
    elif "bye" in message or "goodbye" in message:
        return "Goodbye! Have a great day ahead!"
    else:
        return "I'm sorry, I don't quite understand that yet. Can you try asking something else?"

def start_chatbot():
    print("--- Rule-Based Chatbot Activated ---")
    print("Type 'bye' at any time to exit the conversation.\n")
    while True:
        # Accept input from user
        user_input = input("You: ")
        # Get response from the bot
        bot_reply = get_bot_response(user_input)
        print(f"Bot: {bot_reply}")
        # Break the loop if user says goodbye
        if "bye" in user_input.lower() or "goodbye" in user_input.lower():
            break

# Start the chat session
start_chatbot()