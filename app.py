import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# 🛠️ Set Streamlit page config FIRST
st.set_page_config(page_title="🎬 AI Movie Recommender", layout="centered")

# Load environment variables
load_dotenv()

# Initialize Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.7,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# 🌟 Enhanced Custom CSS
st.markdown("""
    <style>
        body {
            background: linear-gradient(to right, #f9f9f9, #ffe9e3);
        }
        .main {
            background-color: #fff;
            border-radius: 16px;
            padding: 40px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
            font-family: 'Segoe UI', sans-serif;
        }
        .stTextInput input, .stSelectbox div, .stRadio div {
            background-color: #fffdf9 !important;
            border-radius: 8px;
        }
        .stButton > button {
            background: linear-gradient(to right, #ff5c5c, #ff944d);
            color: white;
            font-weight: 600;
            font-size: 1.1em;
            border-radius: 10px;
            height: 3em;
            transition: all 0.3s ease-in-out;
        }
        .stButton > button:hover {
            background: linear-gradient(to right, #e14b4b, #e27a3f);
            transform: scale(1.03);
        }
        .recommendation-box {
            background: #fff7f0;
            padding: 25px;
            border-left: 6px solid #ff7043;
            border-radius: 10px;
            margin-top: 20px;
            font-size: 1.02em;
            line-height: 1.6;
        }
        hr {
            border: none;
            height: 1px;
            background-color: #ccc;
            margin: 40px 0;
        }
    </style>
""", unsafe_allow_html=True)

# Prompt Template
movie_prompt_template = """
You are a movie expert AI.

Based on:
- Genres: {genres}
- Mood: {mood}
- Language: {language}
- Age Group: {age_group}
- Duration: {duration}
- Likes Recent Releases: {likes_recent}

Recommend 5-7 movies. Include movie name, short reason, and suggest a popular OTT platform (like Netflix, Prime Video, Hotstar, etc.) where the movie might be found. Be creative but reasonable.
"""

def get_movie_recommendations(data):
    prompt = movie_prompt_template.format(**data)
    response = model.invoke(prompt)
    return response.content if hasattr(response, 'content') else str(response)

# App Title and Description
st.markdown("<h1 style='text-align: center; color: #FF5733;'>🎬 Movie Genie</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #4b4b4b;'>✨ Get magical movie picks based on your mood & taste ✨</h4><br>", unsafe_allow_html=True)

with st.container():
    st.markdown("#### 🌈 Fill out your preferences:")

    genres = st.text_input("🎞️ Favorite Genres (e.g., Action, Comedy, Sci-fi):")
    mood = st.text_input("😊 Your Current Mood (e.g., Happy, Curious, Relaxed):")
    language = st.selectbox("🗣️ Preferred Language", ["English", "Hindi", "Korean", "Tamil", "Telugu", "Others"])
    age_group = st.selectbox("🎂 Age Group", ["13-17", "18-25", "26-35", "35+"])
    duration = st.selectbox("⏱️ Preferred Movie Duration", ["<90 mins", "90-120 mins", "2-3 hours", "Any"])
    likes_recent = st.radio("🆕 Want Recent Releases?", ["Yes", "No"])

    if st.button("🍿 Get Movie Recommendations"):
        with st.spinner("Grabbing popcorn and thinking... 🎬"):
            data = {
                "genres": genres,
                "mood": mood,
                "language": language,
                "age_group": age_group,
                "duration": duration,
                "likes_recent": likes_recent
            }
            result = get_movie_recommendations(data)
            st.success("✨ Here's what I found for you!")
            st.markdown(f"<div class='recommendation-box'>{result}</div>", unsafe_allow_html=True)

# Footer
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<div style='text-align: center; font-size: 0.9em; color: #888;'>Made with ❤️ using Gemini & Streamlit</div>", unsafe_allow_html=True)
