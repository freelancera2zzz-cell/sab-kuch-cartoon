import streamlit as st
from PIL import Image
import io, cv2, numpy as np, tempfile, time

st.set_page_config(page_title="Sab Kuch Cartoon - REAL AI", page_icon="🎨")
st.title("🎨 SAB KUCH CARTOON - REAL AI 🤖")
st.write("Photo + Video - REAL AI Cartoon - Motu Patlu / Doraemon Style - Awaz Same")

choice = st.radio("Kya Banana Hai?", ["📸 Photo - REAL AI", "🎥 Video Edit + REAL AI Cartoon"])

style = st.selectbox("Cartoon Style Chuno:", [
    "Motu Patlu Style - Indian Cartoon",
    "Doraemon / Nobita Style - Japanese Anime",
    "Chhota Bheem Style",
    "Pixar 3D Style",
    "Anime Style"
])

prompts = {
    "Motu Patlu Style - Indian Cartoon": "Transform this photo into Indian cartoon TV show style like Motu Patlu, 2D cartoon, big round eyes, thick outlines, bright colors, funny cartoon, keep same person, same pose, same background",
    "Doraemon / Nobita Style - Japanese Anime": "Transform this photo into Japanese anime cartoon style like Doraemon Nobita, 2D anime, cute big eyes, simple clean lines, soft colors, keep same person, same pose, same background",
    "Chhota Bheem Style": "Transform this photo into Indian kids cartoon style like Chhota Bheem, 2D cartoon, big eyes, colorful, funny, keep same person, same pose",
    "Pixar 3D Style": "Transform this photo into Pixar 3D animated movie style, 3D cartoon character, cute, highly detailed, keep same person, same pose",
    "Anime Style": "Transform this photo into anime style, anime character, big eyes, clean lines, vibrant colors, keep same person, same pose"
}

def get_ai_image(img_pil, token, prompt):
    from huggingface_hub import InferenceClient
    buf = io.BytesIO()
    img_pil.save(buf, format="PNG")
    img_bytes = buf.getvalue()
    client = InferenceClient(token=token, provider="hf-inference", timeout=120)
    models = ["Qwen/Qwen-Image-Edit-2509", "Qwen/Qwen-Image-Edit"]
    last_err = ""
    for m in models:
        for attempt in range(2):
            try:
                res = client.image_to_image(img_bytes, prompt=prompt, model=m)
                if isinstance(res, bytes):
                    return Image.open(io.BytesIO(res)).convert("RGB")
                if isinstance(res, Image.Image):
                    return res.convert("RGB")
                return res
            except Exception as e:
                last_err = str(e)
                time.sleep(3)
                continue
    raise Exception(last_err)

if choice == "📸 Photo - REAL AI":
    up = st.file_uploader("Photo Upload Karo", type=["jpg", "png", "jpeg"])
    if up:
        img = Image.open(up).convert("RGB")
        st.image(img, caption="Original", use_container_width=True)
        if st.button("✨ REAL AI Cartoon Banao"):
            token = st.secrets.get("HF_TOKEN", "")
            if not token:
                st.error("Secrets me HF_TOKEN daalo!"); st.stop()
            with st.spinner("Real AI Cartoon Bana Raha Hai... 40 Sec Ruko..."):
                try:
                    res = get_ai_image(img, token, prompts[style])
                    st.success("Ho Gaya! 🔥")
                    st.image(res, caption=f"{style} - Real AI Cartoon", use_container_width=True)
                    b = io.BytesIO(); res.save(b, format="PNG")
                    st.download_button("⬇️ Download Cartoon Photo", b.getvalue(), "ai_cartoon.png", "image/png")
                except Exception as e:
                    st.error(f"AI thoda busy hai, 1 min ruk ke dobara dabao.\nError: {e}")

else:
    st.warning("⚠️ Video 8 sec tak ka daalo. Awaz same rahegi.")
    upv = st.file_uploader("Video Upload Karo", type=["mp4", "mov"])
    if upv:
        st.video(upv)
        c1, c2 = st.columns(2)
        with c1: start_sec = st.number_input("Kaha Se Shuru? (Sec)", 0, 60, 0)
        with c2: end_sec = st.number_input("Kaha Tak? (Sec)", 1, 60, 8)
        if st.button("✨ Video Edit + REAL AI Cartoon Banao"):
            token = st.secrets.get("HF_TOKEN", "")
            if not token:
                st.error("Secrets me HF_TOKEN daalo!"); st.stop()
            t = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4"); t.write(upv.read()); t.close()
            cap = cv2.VideoCapture(t.name)
            orig_fps = int(cap.get(cv2.CAP_PROP_FPS)) or 24
            w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(start_sec * orig_fps))
            total_time = max(1, end_sec - start_sec)
            if total_time > 8:
                st.warning("8 sec se zyada hai, pehle 8 sec hi bana raha hu"); total_time = 8
            step = orig_fps
            temp_no_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
            out = cv2.VideoWriter(temp_no_audio, cv2.VideoWriter_fourcc(*'mp4v'), orig_fps, (w, h))
            progress = st.progress(0)
            frame_no = 0; done = 0; total_frames = int(total_time); last_ai_frame = None
            st.write(f"Video Edit ho raha hai... {start_sec} sec se {start_sec+total_time} sec tak...")
            while True:
                ret, fr = cap.read()
                if not ret: break
                if frame_no % step == 0:
                    done += 1
                    if done > total_frames: break
                    st.write(f"AI Frame {done} / {total_frames} - {style} bana raha hai...")
                    pil = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
                    try:
                        ai_img = get_ai_image(pil, token, prompts[style])
                        last_ai_frame = cv2.cvtColor(np.array(ai_img.resize((w, h))), cv2.COLOR_RGB2BGR)
                    except Exception as e:
                        st.error(f"Frame {done} fail: {e}"); last_ai_frame = fr
                    progress.progress(done / total_frames)
                if last_ai_frame is not None: out.write(last_ai_frame)
                else: out.write(fr)
                frame_no += 1
                if frame_no > orig_fps * total_time: break
            cap.release(); out.release()
            st.write("Awaz jod raha hu... Original awaz same rahegi...")
            try:
                from moviepy import VideoFileClip
                orig = VideoFileClip(t.name)
                cartoon = VideoFileClip(temp_no_audio)
                audio_part = orig.audio.subclipped(start_sec, start_sec + total_time)
                final = cartoon.with_audio(audio_part)
                final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
                final.write_videofile(final_path, codec="libx264", audio_codec="aac", logger=None)
                st.success("Ho Gaya! Video Edit + REAL AI Cartoon + Same Awaz 🔥")
                st.video(final_path)
                with open(final_path, "rb") as f:
                    st.download_button("⬇️ Download Edited Cartoon Video", f.read(), "edited_cartoon_video.mp4", "video/mp4")
            except Exception as e:
                st.warning(f"Awaz me error: {e}"); st.video(temp_no_audio)
