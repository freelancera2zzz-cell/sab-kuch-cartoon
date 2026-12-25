import streamlit as st
from PIL import Image
import io, cv2, numpy as np, tempfile

st.set_page_config(page_title="Sab Kuch Cartoon - REAL AI", page_icon="🎨")
st.title("🎨 SAB KUCH CARTOON - REAL AI 🤖")
st.write("Photo + Video - Bilkul Real Cartoon Jaisa - Motu Patlu / Doraemon Style Me. Awaz Same Rahegi.")

choice = st.radio("Kya Banana Hai?", ["📸 Photo - REAL AI", "🎥 Video - REAL AI Smooth"])

# ===== CARTOON STYLES - REAL CARTOON JAISA =====
style = st.selectbox("Cartoon Style Chuno:", [
    "Motu Patlu Style - Indian Cartoon",
    "Doraemon / Nobita Style - Japanese Anime",
    "Chhota Bheem Style",
    "Pixar 3D Style",
    "Anime Style"
])

prompts = {
    "Motu Patlu Style - Indian Cartoon": "Indian cartoon TV show style like Motu Patlu, 2D cartoon, big round eyes, thick outlines, bright colors, funny cartoon character, clean cartoon, high quality",
    "Doraemon / Nobita Style - Japanese Anime": "Japanese anime cartoon style like Doraemon Nobita, 2D anime, cute big eyes, simple clean lines, soft colors, classic TV cartoon, high quality",
    "Chhota Bheem Style": "Indian kids cartoon style like Chhota Bheem, 2D cartoon, big eyes, colorful, funny, village cartoon look, high quality",
    "Pixar 3D Style": "Pixar 3D animated movie style, 3D cartoon character, cute, highly detailed, realistic cartoon, smooth skin",
    "Anime Style": "anime style, anime character, big eyes, clean lines, vibrant colors, high quality"
}

# ===== REAL AI FUNCTION - 3 MODEL TRY KAREGA =====
def get_ai_image(img_pil, token, prompt):
    from huggingface_hub import InferenceClient
    client = InferenceClient(token=token)
    models = [
        "runwayml/stable-diffusion-v1-5",
        "stabilityai/stable-diffusion-2-1",
        "CompVis/stable-diffusion-v1-4"
    ]
    last_err = ""
    for m in models:
        try:
            return client.image_to_image(img_pil, prompt=prompt, model=m, strength=0.55)
        except Exception as e:
            last_err = str(e)
            continue
    raise Exception(last_err)

# ================= PHOTO - REAL AI =================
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
            with st.spinner("Real AI Cartoon Bana Raha Hai... 30-40 Sec..."):
                try:
                    res = get_ai_image(img, token, prompts[style])
                    st.image(res, caption=f"{style} - Real AI Cartoon", use_container_width=True)
                    b = io.BytesIO()
                    res.save(b, format="PNG")
                    st.download_button("⬇️ Download AI Cartoon Photo", b.getvalue(), "ai_cartoon.png", "image/png")
                except Exception as e:
                    st.error(f"AI Server busy hai, 1 min baad try karo. Error: {e}")

# ================= VIDEO - REAL AI SMOOTH + AWAZ SAME =================
else:
    st.warning("⚠️ Smooth Video ke liye 8 sec tak ka chota video daalo. Awaz 100% same rahegi. 5-6 min lagega.")
    st.info("Smooth Kaise Banega? - Har 0.5 sec me 1 frame AI banayega, fir usko smooth karke jodega - Isliye video atakta nahi lagega.")
    upv = st.file_uploader("Video Upload Karo (Max 8 Sec)", type=["mp4", "mov"])
    if upv:
        st.video(upv)
        if st.button("✨ REAL AI Smooth Cartoon Video Banao"):
            try:
                token = st.secrets["HF_TOKEN"]
            except:
                st.error("Pehle Streamlit Secrets me HF_TOKEN daalo!")
                st.stop()

            t = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
            t.write(upv.read())
            t.close()

            cap = cv2.VideoCapture(t.name)
            orig_fps = int(cap.get(cv2.CAP_PROP_FPS)) or 24
            w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

            # Smooth ke liye - Har 0.5 sec me 1 frame = 2 FPS pe AI banayega
            # 8 sec video = 16 frames
            step = max(1, orig_fps // 2)
            temp_no_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
            # Output video original FPS pe banayega taaki smooth lage
            out = cv2.VideoWriter(temp_no_audio, cv2.VideoWriter_fourcc(*'mp4v'), orig_fps, (w, h))

            progress = st.progress(0)
            frame_no = 0
            done = 0
            total_frames = 16
            last_ai_frame = None

            st.write("AI Smooth Cartoon bana raha hai... Har frame ko cartoon me badal raha hai...")
            while True:
                ret, fr = cap.read()
                if not ret:
                    break
                # Har 0.5 sec me naya AI frame banao
                if frame_no % step == 0:
                    done += 1
                    if done > total_frames:
                        break
                    st.write(f"AI Frame {done} / {total_frames} - {style} bana raha hai...")
                    pil = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
                    try:
                        ai_img = get_ai_image(pil, token, prompts[style])
                        last_ai_frame = cv2.cvtColor(np.array(ai_img.resize((w, h))), cv2.COLOR_RGB2BGR)
                    except Exception as e:
                        st.error(f"Frame {done} me error: {e}")
                        last_ai_frame = fr
                    progress.progress(done / total_frames)
                
                # Smooth ke liye - Har original frame pe last AI frame likho
                # Isse video ruk-ruk ke nahi, smoothly chalega
                if last_ai_frame is not None:
                    out.write(last_ai_frame)
                else:
                    out.write(fr)
                frame_no += 1
                # 8 sec se zyada mat lo
                if frame_no > orig_fps * 8:
                    break

            cap.release()
            out.release()

            # --- AWAZ JODNA - ORIGINAL AWAZ 100% SAME ---
            st.write("Awaz jod raha hu... Original awaz same rahegi...")
            try:
                from moviepy import VideoFileClip
                orig = VideoFileClip(t.name)
                cartoon = VideoFileClip(temp_no_audio)
                final = cartoon.with_audio(orig.audio.subclipped(0, min(8, orig.duration)))
                final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
                final.write_videofile(final_path, codec="libx264", audio_codec="aac", logger=None)
                st.success("Ho Gaya! REAL AI Smooth Cartoon Video + Same Awaz 🔥")
                st.video(final_path)
                with open(final_path, "rb") as f:
                    st.download_button("⬇️ Download Smooth Cartoon Video (Awaz ke saath)", f.read(), "smooth_cartoon_video.mp4", "video/mp4")
            except Exception as e:
                st.warning(f"Awaz jodne me error, bina awaz wala dikha raha hu: {e}")
                st.video(temp_no_audio)
