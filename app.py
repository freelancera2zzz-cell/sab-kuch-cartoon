import streamlit as st
from PIL import Image
import io

st.set_page_config(page_title="Sab Kuch Cartoon - REAL AI", page_icon="🎨")
st.title("🎨 SAB KUCH CARTOON - REAL AI 🤖")
st.write("Photo Daalo - Real AI Cartoon Banayega")

style = st.selectbox("Style Chuno:", ["Anime Style", "Pixar 3D Style", "Cartoon Style"])
uploaded = st.file_uploader("Photo Upload Karo", type=["jpg","png","jpeg"])

prompts = {
    "Anime Style": "anime style, anime character, big eyes, clean lines, vibrant colors",
    "Pixar 3D Style": "Pixar 3D style, 3D animated movie character, cute, highly detailed",
    "Cartoon Style": "funny cartoon style, cartoon character, bold outlines"
}

if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Original Photo", use_container_width=True)
    if st.button("✨ REAL AI Cartoon Banao"):
        try:
            token = st.secrets["HF_TOKEN"]
        except:
            st.error("Pehle Secrets me HF_TOKEN daalo!")
            st.stop()
        with st.spinner("Real AI Cartoon Bana Raha Hai... 30 Sec Lagega..."):
            try:
                from huggingface_hub import InferenceClient
                client = InferenceClient(token=token)
                result = client.image_to_image(
                    image,
                    prompt=prompts[style],
                    model="timbrooks/instruct-pix2pix"
                )
                st.image(result, caption=f"{style} - Real AI", use_container_width=True)
                buf = io.BytesIO()
                result.save(buf, format="PNG")
                st.download_button("⬇️ Download AI Cartoon", buf.getvalue(), "ai_cartoon.png", "image/png")
            except Exception as e:
                st.error(f"AI Server busy hai, 1 min baad try karo. Error: {e}")
