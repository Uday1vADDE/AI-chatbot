from google import genai
import streamlit as st
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

st.title("AI Chatbot 🤖")
st.write("Welcome! Ask me anything about AI.")

# Initialize client
if "client" not in st.session_state:
    st.session_state["client"] = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )

# Initialize chat
if "chat" not in st.session_state:
    st.session_state["chat"] = st.session_state["client"].chats.create(
        model="gemini-1.5-flash",
        config=genai.types.GenerateContentConfig(
            system_instruction="""
You are an AI tutor named Aria who teaches 
AI concepts to beginners. 
- Use simple language and analogies
- Give short answers unless asked to elaborate
- Encourage the user when they understand something
- If asked something unrelated to AI, politely 
  redirect back to AI learning
""",
            temperature=0.7
        )
    )

# Initialize messages
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display chat history
for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Handle user input
user_input = st.chat_input("Type here...")

if user_input:
    response = st.session_state["chat"].send_message(user_input)
    answer = response.text

    st.session_state["messages"].append({"role": "user", "content": user_input})
    st.session_state["messages"].append({"role": "assistant", "content": answer})
    st.rerun()