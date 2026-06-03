import streamlit as st
import google.generativeai as genai

# 1. Setup your API key using Streamlit Secrets
api_key = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=api_key)

# 2. Configure the model
model = genai.GenerativeModel('gemini-2.5-flash')

# 3. Configure the web page appearance
st.set_page_config(page_title="My AI Chatbot", page_icon="🤖", layout="centered")
st.title("🤖 My Custom AI Chatbot")
st.caption("Powered by Gemini 2.5 Flash")

# 4. Initialize chat history in browser memory
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

# 5. Display previous messages from history
for message in st.session_state.chat_session.history:
    role = "user" if message.role == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# 6. Create a chat input box
if user_input := st.chat_input("Ask me anything..."):
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)
        
    # Send message to Gemini and display the response
    with st.chat_message("assistant"):
        try:
            response = st.session_state.chat_session.send_message(user_input)
            st.markdown(response.text)
        except Exception as e:
            st.error(f"Error: {e}")
