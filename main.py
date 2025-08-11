import os
import tempfile
import streamlit as st
from dotenv import load_dotenv
from PIL import Image
from deepface import DeepFace
from langchain_google_genai import ChatGoogleGenerativeAI

# Set Streamlit config
st.set_page_config(page_title="🎬 AI Movie Recommender", layout="centered")

# Load environment variables
load_dotenv()

# Initialize Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.7,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# Dark mode styling
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600&display=swap');

        html, body, [class*="css"] {
            font-family: 'Montserrat', sans-serif;
            background-color: #000 !important;
            color: #f1f1f1 !important;
        }

        .stTextInput input, .stSelectbox div div, .stRadio div, textarea {
            background-color: #111 !important;
            color: #f1f1f1 !important;
            border: 1px solid #ff6f61 !important;
            border-radius: 10px !important;
            padding: 10px;
        }

        .stButton > button {
            background: linear-gradient(to right, #ff416c, #ff4b2b);
            color: white;
            font-weight: bold;
            border: none;
            border-radius: 10px;
            font-size: 1.1em;
            padding: 0.75em 1.5em;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(255, 75, 43, 0.3);
        }

        .stButton > button:hover {
            transform: scale(1.05);
            background: linear-gradient(to right, #ff4b2b, #ff416c);
            box-shadow: 0 6px 20px rgba(255, 75, 43, 0.4);
        }

        .recommendation-box {
            background: #1a1a1a;
            padding: 24px;
            border-left: 6px solid #ff6f61;
            border-radius: 12px;
            margin-top: 20px;
            box-shadow: 0 4px 12px rgba(255, 111, 97, 0.2);
            font-size: 1.05em;
        }

        .stCameraInput > div {
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 0 10px rgba(255, 255, 255, 0.1);
        }

        ::placeholder {
            color: #aaa !important;
        }
    </style>
""", unsafe_allow_html=True)

# Prompt template
movie_prompt_template = """
You are a movie expert AI.

Based on:
- Genres: {genres}
- Mood: {mood}
- Language: {language}
- Age Group: {age_group}
- Duration: {duration}
- Recent Preference: {likes_recent}

Recommend 5-7 movies. Include:
- Movie name
- Short reason
- A streaming platform like Netflix, Prime Video, etc.
"""

def get_movie_recommendations(data):
    prompt = movie_prompt_template.format(**data)
    response = model.invoke(prompt)
    return response.content if hasattr(response, 'content') else str(response)

# App title
st.title("🎬 Movie Genie")
st.subheader("✨ Get magical movie picks based on your mood & taste")

# Preferences
st.markdown("#### 🎯 Tell us your preferences:")
genres = st.text_input("🎞️ Favorite Genres", placeholder="e.g., Action, Comedy, Sci-fi")

# 📸 Detect mood via webcam
st.markdown("#### 😄 Or let me guess your mood:")
img = st.camera_input("📷 Take a photo")

detected_mood = None
if img is not None:
    with st.spinner("Analyzing your expression..."):
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
                img_pil = Image.open(img)
                img_pil.save(tmp_file.name)
                tmp_path = tmp_file.name

            result = DeepFace.analyze(img_path=tmp_path, actions=['emotion'], enforce_detection=False)
            detected_mood = result[0]['dominant_emotion']
            st.success(f"🎯 Detected Mood: **{detected_mood.capitalize()}**")
        except Exception:
            st.error("Face not detected or analysis failed. Please enter mood manually.")

# Mood input fallback
if not detected_mood:
    mood = st.text_input("😊 Your Current Mood", placeholder="e.g., Happy, Curious, Relaxed")
else:
    mood = detected_mood

language = st.selectbox("🗣️ Preferred Language", ["English", "Hindi", "Korean", "Tamil", "Telugu", "Others"])
age_group = st.selectbox("🎂 Age Group", ["13-17", "18-25", "26-35", "35+"])
duration = st.selectbox("⏱️ Preferred Movie Duration", ["<90 mins", "90-120 mins", "2-3 hours", "Any"])
likes_recent_choice = st.radio("🆕 Want Recent Releases?", ["Yes", "No"], horizontal=True)
likes_recent = "Yes, I prefer recent movies from the last 2-3 years." if likes_recent_choice == "Yes" else "No, I am fine with older classics too."

# Get recommendations
if st.button("🍿 Get Movie Recommendations"):
    with st.spinner("Fetching recommendations..."):
        data = {
            "genres": genres,
            "mood": mood,
            "language": language,
            "age_group": age_group,
            "duration": duration,
            "likes_recent": likes_recent
        }
        result = get_movie_recommendations(data)
        st.success("✨ Here are your movie picks!")
        st.markdown(f"<div class='recommendation-box'>{result}</div>", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("<div style='text-align: center; font-size: 0.9em; color: #888;'>Made with ❤️ using Gemini, DeepFace & Streamlit</div>", unsafe_allow_html=True)
