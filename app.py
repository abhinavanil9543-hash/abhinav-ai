import google.generativeai as genai

# 1. Setup your API key
api_key = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=api_key)

# 2. Choose the AI model (gemini-1.5-flash is fast and efficient)
model = genai.GenerativeModel('gemini-2.5-flash')

# 3. Start a continuous chat session
# This keeps track of the conversation history automatically
chat = model.start_chat(history=[])

print("=================================================")
print("🤖 My Custom AI Chatbot is online!")
print("Type 'quit', 'exit', or 'stop' to end the chat.")
print("=================================================\n")

# 4. Create the chat loop
while True:
    # Get user input
    user_input = input("You: ")
    
    # Check if the user wants to exit
    if user_input.lower() in ['quit', 'exit', 'stop']:
        print("AI: Goodbye! Have a great day.")
        break
        
    # Send the message to the model and get the response
    try:
        response = chat.send_message(user_input)
        print(f"\nAI: {response.text}\n")
    except Exception as e:
        print(f"\n[Error communicating with the AI: {e}]\n")
