
# AI Chatbot 🤖
A conversational AI chatbot built with Google Gemini and Streamlit.
This was my first AI project where I learned how to make API calls, 
manage chat memory and build a web interface using only Python.

---

## What it does
You type a message, the AI responds. Simple as that.
But under the hood there's a lot happening — API calls, memory 
management, prompt engineering and a web interface all working together.

The chatbot has a personality — her name is **Aria**, an AI tutor 
who teaches AI concepts to beginners in simple language. She stays 
focused on AI topics and redirects you back if you go off topic.

---

## Tech Stack
- **Google Gemini** (gemini-1.5-flash) — the AI brain
- **Streamlit** — turns Python into a web app
- **python-dotenv** — keeps API keys safe

---

## How it Works
1. User types a message in the chat input
2. Message gets sent to Gemini API along with full chat history
3. Gemini responds as Aria the AI tutor
4. Response displays as a chat bubble on screen

### Why Two Memory Systems?
- `chat` object → sends full conversation history to Gemini so it remembers context
- `messages` list → stores messages to display chat bubbles on screen

Both are stored in `session_state` so they survive Streamlit's reruns.

---

## Key Concepts Used
- **API Calling** — sending requests to Gemini and getting responses
- **System Instructions** — giving Aria her personality and rules
- **Temperature** — set to 0.7 for natural varied responses
- **Session State** — remembering data between Streamlit reruns
- **Environment Variables** — hiding API keys using .env file

---

## Run Locally

**Step 1 — Clone the repo**
```bash
git clone https://github.com/Uday1vADDE/AI-chatbot.git
cd AI-chatbot
```

**Step 2 — Install dependencies**
```bash
pip install -r requirements.txt
```

**Step 3 — Create .env file**
GEMINI_API_KEY=your-gemini-api-key-here

**Step 4 — Run the app**
```bash
streamlit run chatbot.py
```

---

## What I Learned
- How LLMs work and how to make API calls
- Why session_state is needed in Streamlit
- How system instructions shape AI behavior
- How temperature affects response variety
- How to keep API keys secure using .env files

## Note
This runs locally only. Deployment coming soon!
Get your free Gemini API key at: https://aistudio.google.com
