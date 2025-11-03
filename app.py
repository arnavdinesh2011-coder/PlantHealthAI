import streamlit as st
from PIL import Image
import tensorflow as tf
import numpy as np

st.title("🌿 Plant Health Detector")
st.write("Upload a plant image to check if it’s healthy or unhealthy!")

uploaded = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

if uploaded is not None:
    img = Image.open(uploaded)
    st.image(img, caption="Uploaded Image", use_column_width=True)
    st.write("Analyzing...")

    # For now, we’ll use a fake AI model (we’ll replace it later)
    # Randomly predicts Healthy or Unhealthy for testing
    import random
    prediction = random.choice(["🌱 Healthy Plant", "🍂 Unhealthy Plant"])

    st.subheader(f"Prediction: {prediction}")
