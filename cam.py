import streamlit as st

st.title("📷 Camera Test")

img = st.camera_input("Take a photo")

if img is not None:
    st.image(img)
    st.success("✅ Image captured!")
