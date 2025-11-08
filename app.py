import streamlit as st
import pandas as pd
import random
import datetime
import json
from mood_predictor import predict_mood

# Load motivational quotes
with open("quotes.json", "r") as f:
    quotes = json.load(f)

# File to log moods
MOOD_LOG_FILE = "mood_log.csv"

# Page title
st.title("🌤️ Mood Tracker Chatbot")
st.write("Track your daily mood and get motivational quotes 💬")

# User input
user_input = st.text_input("How are you feeling today?")

if st.button("Analyze Mood"):
    if user_input.strip() == "":
        st.warning("Please type how you're feeling.")
    else:
        mood = predict_mood(user_input)
        st.success(f"Detected Mood: **{mood}**")

        # Suggest a random quote
        if mood.lower() in quotes:
            quote = random.choice(quotes[mood.lower()])
            st.info(f"💡 {quote}")
        else:
            st.info("Keep moving forward. You’re doing great!")

        # Log the mood
        date = datetime.date.today()
        log_entry = pd.DataFrame([[date, user_input, mood]], columns=["Date", "Input", "Mood"])

        try:
            existing = pd.read_csv(MOOD_LOG_FILE)
            updated = pd.concat([existing, log_entry], ignore_index=True)
            updated.to_csv(MOOD_LOG_FILE, index=False)
        except FileNotFoundError:
            log_entry.to_csv(MOOD_LOG_FILE, index=False)

        st.write("✅ Mood logged successfully!")

# View mood history
if st.button("Show My Mood History"):
    try:
        df = pd.read_csv(MOOD_LOG_FILE)
        st.dataframe(df)
    except FileNotFoundError:
        st.warning("No mood history found yet.")
