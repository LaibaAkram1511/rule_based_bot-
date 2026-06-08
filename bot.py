import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo
import random
import time

st.set_page_config(
    page_title="Smart Rule-Based AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: gray;
    font-size: 16px;
}
.footer {
    text-align: center;
    color: gray;
    font-size: 13px;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>🤖 Smart Rule-Based AI Chatbot</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Built with Python, Streamlit, and If-Else Logic</div>", unsafe_allow_html=True)
st.divider()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        ("Bot", "Hello! I am your Smart Rule-Based AI Chatbot. Type 'help' to see what I can do. 😊")
    ]

if "username" not in st.session_state:
    st.session_state.username = ""

if "chat_ended" not in st.session_state:
    st.session_state.chat_ended = False

greetings = [
    "Hello! 😊 How can I help you today?",
    "Hi there! Nice to see you.",
    "Hey! I am ready to chat with you.",
    "Assalamualaikum! How can I assist you today?"
]

jokes = [
    "Why did the computer get cold? Because it left its Windows open! 😂",
    "Why do programmers prefer dark mode? Because light attracts bugs! 😄",
    "I told my computer I needed a break, and it said: No problem, I’ll go to sleep. 😴",
    "Why was the Python developer calm? Because they knew how to handle exceptions. 😎"
]

fallbacks = [
    "I did not understand that yet. Try typing 'help' to see available commands.",
    "Hmm, I am rule-based, so I only understand predefined commands. Type 'help' for options.",
    "I am still learning through rules. Try asking about AI, Python, time, date, or project info."
]

def get_bot_response(user_input):
    user = user_input.lower().strip()

    if user == "":
        return "Please type something."

    elif user in ["hi", "hello", "hey", "salam", "assalamualaikum"]:
        return random.choice(greetings)

    elif "my name is" in user:
        name = user_input.lower().replace("my name is", "").strip().title()
        st.session_state.username = name
        return f"Nice to meet you, {name}! 😊 I will remember your name during this chat."

    elif user in ["what is my name", "do you know my name"]:
        if st.session_state.username:
            return f"Your name is {st.session_state.username}."
        else:
            return "I don't know your name yet. Type: My name is Laiba"

    elif user in ["how are you", "how are you?"]:
        return "I am doing great! I am a rule-based bot, but I try to respond smartly using predefined logic. 😊"

    elif user in ["what is your name", "who are you", "your name"]:
        return "I am a Smart Rule-Based AI Chatbot created by Laiba Akram."

    elif user in ["who created you", "creator", "developer"]:
        return "I was created by Laiba Akram as an internship project using Python and Streamlit."

    elif user in ["what can you do", "features"]:
        return "I can greet users, remember your name, tell date/time, explain AI concepts, share jokes, show project info, and keep chat history."

    elif user in ["project info", "about project", "project details"]:
        return "This project is a rule-based AI chatbot. It uses if-else conditions to respond to predefined inputs and demonstrates basic AI decision-making logic."

    elif user in ["internship", "internship project", "about internship"]:
        return "This internship project demonstrates control flow, decision-making logic, loops, and basic AI concepts through a simple chatbot system."

    elif user in ["what is python", "python"]:
        return "Python is a beginner-friendly programming language used in AI, data science, automation, web development, and chatbot creation."

    elif user in ["what is streamlit", "streamlit"]:
        return "Streamlit is a Python framework used to create interactive web applications with very simple code."

    elif user in ["time", "current time", "what time is it"]:
        return f"The current time is {datetime.now(ZoneInfo("Asia/Karachi")).strftime('%I:%M:%S %p')}."

    elif user in ["date", "today date", "what is the date"]:
        return f"Today's date is {datetime.now(ZoneInfo("Asia/Karachi")).strftime('%d %B %Y')}."

    elif user in ["tell me a joke", "joke", "make me laugh"]:
        return random.choice(jokes)

    elif user in ["what is ai", "ai", "artificial intelligence"]:
        return "AI means Artificial Intelligence. It allows machines to perform tasks that usually need human intelligence."

    elif user in ["what is machine learning", "machine learning", "ml"]:
        return "Machine Learning is a branch of AI where computers learn patterns from data and make predictions."

    elif user in ["what is chatbot", "chatbot"]:
        return "A chatbot is a computer program that communicates with users through text or voice."

    elif user in ["rule based chatbot", "what is rule based chatbot"]:
        return "A rule-based chatbot follows predefined rules and gives responses using conditions like if-else statements."

    elif user in ["control flow", "what is control flow"]:
        return "Control flow means the order in which program instructions are executed using conditions, loops, and decisions."

    elif user in ["if else", "what is if else"]:
        return "If-else is a decision-making structure that runs different code based on different conditions."

    elif user in ["loop", "loops", "what is loop"]:
        return "A loop is used to repeat a block of code. In chatbot logic, loops help keep the conversation running."

    elif user in ["help", "commands"]:
        return """
You can try these commands:

- hi / hello / salam
- my name is Laiba
- what is my name
- what is your name
- who created you
- what can you do
- project info
- internship project
- python
- streamlit
- time
- date
- what is AI
- what is machine learning
- what is chatbot
- rule based chatbot
- control flow
- if else
- loop
- tell me a joke
- clear
- bye / exit / quit
"""

    elif user in ["bye", "exit", "quit"]:
        st.session_state.chat_ended = True
        return "Goodbye! Chat ended. Click Restart Chat from sidebar to start again. 👋"

    else:
        return random.choice(fallbacks)

def type_response(text):
    placeholder = st.empty()
    typed_text = ""

    for char in text:
        typed_text += char
        placeholder.write(typed_text)
        time.sleep(0.01)

st.sidebar.markdown("## 📌 Project Dashboard")

st.sidebar.info("""
🤖 **Smart Rule-Based AI Chatbot**

👩‍💻 **Created By:** Laiba Akram

🐍 **Language:** Python

⚡ **Framework:** Streamlit

🧠 **Logic:** If-Else Decision Making

🎯 **Project Type:** Internship Project
""")

st.sidebar.divider()

st.sidebar.markdown("### ⚡ Quick Commands")

quick_commands = {
    "👋 Hello": "hello",
    "🤖 Project Info": "project info",
    "🐍 Python": "python",
    "🧠 AI": "what is ai",
    "⏰ Time": "time",
    "📅 Date": "date",
    "😂 Joke": "tell me a joke",
    "❓ Help": "help"
}

for label, command in quick_commands.items():
    if st.sidebar.button(label):
        st.session_state.chat_history.append(("You", command))
        bot_response = get_bot_response(command)
        st.session_state.chat_history.append(("Bot", bot_response))
        st.rerun()

st.sidebar.divider()

if st.sidebar.button("🧹 Clear Chat"):
    st.session_state.chat_history = [
        ("Bot", "Chat cleared! Type 'help' to start again. 😊")
    ]
    st.session_state.chat_ended = False
    st.rerun()

if st.sidebar.button("🔄 Restart Chat"):
    st.session_state.chat_history = [
        ("Bot", "Welcome back! I am ready to chat again. 😊")
    ]
    st.session_state.username = ""
    st.session_state.chat_ended = False
    st.rerun()

chat_text = "\n".join(
    [f"{sender}: {message}" for sender, message in st.session_state.chat_history]
)

st.sidebar.download_button(
    label="⬇️ Download Chat History",
    data=chat_text,
    file_name="chat_history.txt",
    mime="text/plain"
)

st.sidebar.success("This chatbot uses only predefined rules and if-else logic.")

for sender, message in st.session_state.chat_history:
    if sender == "You":
        with st.chat_message("user"):
            st.write(message)
    else:
        with st.chat_message("assistant"):
            st.write(message)

if st.session_state.chat_ended:
    st.warning("Chat has ended. Click Restart Chat from sidebar to start again.")
else:
    user_input = st.chat_input("Type your message here...")

    if user_input:
        if user_input.lower().strip() == "clear":
            st.session_state.chat_history = [
                ("Bot", "Chat cleared! Type 'help' to start again. 😊")
            ]
            st.rerun()

        st.session_state.chat_history.append(("You", user_input))

        with st.chat_message("user"):
            st.write(user_input)

        bot_response = get_bot_response(user_input)

        with st.chat_message("assistant"):
            type_response(bot_response)

        st.session_state.chat_history.append(("Bot", bot_response))

st.markdown("""
<div class='footer'>
Made with ❤️ by Laiba Akram | Rule-Based AI Chatbot Internship Project
</div>
""", unsafe_allow_html=True)