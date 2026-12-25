import streamlit as st
from PIL import Image
import io, cv2, numpy as np, tempfile

st.set_page_config(page_title="Sab Kuch Cartoon - REAL AI", page_icon="🎨")
st.title("🎨 SAB KUCH CARTOON - REAL AI 🤖")
st.write("Photo + Video Dono REAL AI Se Realistic Cartoon Me Badlega. Awaz Same Rahegi.")

choice = st.radio("Kya Banana Hai?", ["📸 Photo - REAL AI", "🎥 Video - REAL AI"])
style = st.selectbox("Style Chuno:", ["Anime Style", "Pixar 3D Style", "Cartoon Style"])

prompts = {
    "Anime Style": "anime style, anime character, big eyes, clean lines, vibrant colors, high quality",
    "Pixar 3D Style": "Pixar 3D style, 3D animated movie character, cute, highly detailed, realistic cartoon",
    "Cartoon Style": "funny cartoon style, cartoon character, bold outlines, realistic cartoon"
}

def get_ai_image(img_pil, token, prompt):
    from huggingface_hub import InferenceClient
    client = InferenceClient(token=token)
    return client.image_to_image(img_pil, prompt=prompt, model="timbrooks/instruct-pix2pix")

# ========== PHOTO - REAL AI ==========
if choice == "📸 Photo - REAL AI":
    up = st.file_uploader("Photo Upload Karo", type=["jpg", "png", "jpeg"])
    if up:
        img = Image.open(up).convert("RGB")
        st.image(img, caption="Original Photo", use_container_width=True)
        if st.button("✨ REAL AI Cartoon Banao"):
            try:
                token = st.secrets["HF_TOKEN"]
            except:
                st.error("Pehle Streamlit Secrets me HF_TOKEN daalo!")
                st.stop()
            with st.spinner("Real AI Cartoon Bana Raha Hai... 30 Sec Lagega..."):
                try:
                    res = get_ai_image(img, token, prompts[style])
                    st.image(res, caption=f"{style} - Real AI Cartoon", use_container_width=True)
                    b = io.BytesIO()
                    res.save(b, format="PNG")
                    st.download_button("⬇️ Download AI Cartoon Photo", b.getvalue(), "ai_cartoon.png", "image/png")
                except Exception as e:
                    st.error(f"AI Server busy hai, 1 min baad try karo. Error: {e}")

# ========== VIDEO - REAL AI + AWAZ SAME ==========
else:
    st.warning("⚠️ Video REAL AI ke liye 10 sec tak ka chota video daalo. Awaz 100% same rahegi. 4-5 min lagega.")
    upv = st.file_uploader("Video Upload Karo (Max 10 Sec)", type=["mp4", "mov"])
    if upv:
        st.video(upv)
        if st.button("✨ REAL AI Cartoon Video Banao"):
            try:
                token = st.secrets["HF_TOKEN"]
            except:
                st.error("Pehle Streamlit Secrets me HF_TOKEN daalo!")
                st.stop()

            t = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
            t.write(upv.read())
            t.close()

            cap = cv2.VideoCapture(t.name)
            fps = int(cap.get(cv2.CAP_PROP_FPS)) or 24
            w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

            temp_no_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
            out = cv2.VideoWriter(temp_no_audio, cv2.VideoWriter_fourcc(*'mp4v'), 1, (w, h))

            progress = st.progress(0)
            frame_no = 0
            done = 0

            st.write("AI har 1 sec ka frame bana raha hai...")
            while True:
                ret, fr = cap.read()
                if not ret:
                    break
                if frame_no % fps == 0:
                    done += 1
                    if done > 10:
                        st.warning("10 sec se zyada hai, pehle 10 sec hi bana raha hu")
                        break
                    st.write(f"Frame {done} / 10 - AI bana raha hai...")
                    pil = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
                    try:
                        ai_img = get_ai_image(pil, token, prompts[style])
                        ai_cv = cv2.cvtColor(np.array(ai_img.resize((w, h))), cv2.COLOR_RGB2BGR)
                        out.write(ai_cv)
                    except Exception as e:
                        st.error(f"Frame {done} me error: {e}")
                        out.write(fr)
                    progress.progress(done / 10)
                frame_no += 1

            cap.release()
            out.release()

            # --- AWAZ JODNA - ORIGINAL AWAZ SAME ---
            st.write("Awaz jod raha hu... Original awaz same rahegi...")
            try:
                from moviepy import VideoFileClip
                orig = VideoFileClip(t.name)
                cartoon = VideoFileClip(temp_no_audio)
                final = cartoon.with_audio(orig.audio.subclipped(0, min(10, orig.duration)))
                final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
                final.write_videofile(final_path, codec="libx264", audio_codec="aac", logger=None)
                st.success("Ho Gaya! REAL AI Video + Same Awaz 🔥")
                st.video(final_path)
                with open(final_path, "rb") as f:
                    st.download_button("⬇️ Download REAL AI Video (Awaz ke saath)", f.read(), "real_ai_video_audio.mp4", "video/mp4")
            except Exception as e:
                st.warning(f"Awaz jodne me error, bina awaz wala dikha raha hu: {e}")
                st.video(temp_no_audio)
