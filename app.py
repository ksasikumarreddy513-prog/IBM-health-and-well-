import streamlit as st
import sqlite3
from datetime import datetime
import random

# -------------------------------
# Database Setup
# -------------------------------
conn = sqlite3.connect("chatbot.db", check_same_thread=False)
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS chat (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    bot TEXT,
    mood TEXT,
    time TEXT
)
''')

# ✅ ADD THIS PART
try:
    c.execute("ALTER TABLE chat ADD COLUMN mood TEXT")
except:
    pass

conn.commit()

# -------------------------------
# UI
# -------------------------------
st.set_page_config(page_title="AI Mental Health Assistant", page_icon="🧠")

st.title("🧠 AI Mental Health Assistant")
st.write("Talk freely, I'm here to support you 💙")

# -------------------------------
# Session State
# -------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------
# Human-like Response Function
# -------------------------------
def get_response(user_input):
    text = user_input.lower()

    if any(word in text for word in ["stress", "tension", "pressure", "exam"]):
        mood = "Stressed 😟"
        responses = [
            "I can understand… that sounds really stressful 💙 You’ve been handling a lot.",
            "It’s okay to feel overwhelmed sometimes. You don’t have to do everything at once.",
            "Take a deep breath… you’re doing better than you think 💙",
            "Stress can be heavy… want to tell me what’s causing it?"
        ]

    elif any(word in text for word in ["sad", "depressed", "unhappy"]):
        mood = "Sad 😔"
        responses = [
            "I'm really sorry you're feeling this way 💙 I'm here with you.",
            "That sounds tough… you don’t have to go through it alone.",
            "It’s okay to feel sad sometimes. Want to share more?",
            "I’m listening… what’s been on your mind?"
        ]

    elif any(word in text for word in ["happy", "good", "great"]):
        mood = "Happy 😊"
        responses = [
            "That’s really nice to hear 😊 What made your day good?",
            "I love hearing that! Keep holding onto this feeling 🌟",
            "That’s awesome 😊 Tell me more about it!",
            "Sounds like something went right today 💫"
        ]

    elif "lonely" in text:
        mood = "Lonely 😞"
        responses = [
            "Feeling lonely can hurt a lot 💙 but you’re not alone right now.",
            "I’m here with you 🤝 Do you want to talk about it?",
            "Sometimes loneliness comes quietly… I’m listening.",
            "You deserve connection and support 💙"
        ]

    else:
        mood = "Neutral 😐"
        responses = [
            "I’m here to listen 💙 Tell me more.",
            "That sounds important… go on.",
            "I understand… what happened next?",
            "I’m with you — keep sharing."
        ]

    return random.choice(responses), mood

# -------------------------------
# Input
# -------------------------------
user_input = st.text_input("Type your message...")

if st.button("Send"):
    if user_input:
        bot_response, mood = get_response(user_input)  # ✅ FIXED

        st.session_state.history.append(("You", user_input))
        st.session_state.history.append(("Bot", bot_response))

        # ✅ FIXED DATABASE INSERT
        c.execute("INSERT INTO chat (user, bot, mood, time) VALUES (?, ?, ?, ?)",
                  (user_input, bot_response, mood, str(datetime.now())))
        conn.commit()

# -------------------------------
# Display Chat
# -------------------------------
st.subheader("💬 Chat")

for sender, message in st.session_state.history:
    if sender == "You":
        st.markdown(f"🧑 **{message}**")
    else:
        st.markdown(f"🤖 {message}")

# -------------------------------
# Sidebar - History
# -------------------------------
st.sidebar.title("📜 Recent Chats")

c.execute("SELECT user, bot FROM chat ORDER BY id DESC LIMIT 5")
rows = c.fetchall()

for row in rows:
    st.sidebar.write(f"🧑 {row[0]}")
    st.sidebar.write(f"🤖 {row[1]}")
    st.sidebar.write("---")

# -------------------------------
# Help Section
# -------------------------------
st.sidebar.title("🚨 Help")

st.sidebar.write("""
📞 India Mental Health Helpline: 9152987821  
💙 You are not alone
""")