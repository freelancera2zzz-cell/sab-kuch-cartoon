import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io

st.set_page_config(page_title="Sab Kuch Cartoon - FULL AI", page_icon="🎨")
st.title("🎨 SAB KUCH CARTOON - FULL AI")
st.write("Photo Daalo - AI Cartoon Pao")

style = st.selectbox("Style Chuno:", ["Anime", "Pixar 3D", "Cartoon", "Sketch"])

uploaded = st.file_uploader("Photo Upload Karo", type=["jpg","png","jpeg"])

def cartoonize(img, style):
    img = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    if style == "Sketch":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = cv2.medianBlur(gray, 5)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)
    # AI jaisa smooth + bright
    img = cv2.bilateralFilter(img, 9, 75, 75)
    img = cv2.detailEnhance(img, sigma_s=10, sigma_r=0.15)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 7)
    edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 2)
    color = cv2.bilateralFilter(img, 9, 250, 250)
    cartoon = cv2.bitwise_and(color, color, mask=edges)
    if style == "Anime":
        cartoon = cv2.convertScaleAbs(cartoon, alpha=1.3, beta=20)
    if style == "Pixar 3D":
        cartoon = cv2.convertScaleAbs(cartoon, alpha=1.1, beta=30)
    return cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB)

if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Original Photo", use_container_width=True)
    if st.button("✨ AI Cartoon Banao"):
        with st.spinner("AI Cartoon Bana Raha Hai..."):
            result = cartoonize(image, style)
            st.image(result, caption=f"{style} Cartoon", use_container_width=True)
            buf = io.BytesIO()
            Image.fromarray(result).save(buf, format="PNG")
            st.download_button("⬇️ Download Cartoon Photo", buf.getvalue(), "cartoon.png", "image/png")
