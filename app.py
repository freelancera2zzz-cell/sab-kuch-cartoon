import streamlit as st
from PIL import Image
import io, cv2, numpy as np, tempfile, time, requests, urllib.parse

st.set_page_config(page_title="Sab Kuch Cartoon - REAL AI", page_icon="🎨")
st.title("🎨 SAB KUCH CARTOON - REAL AI 🤖")
st.write("Photo + Video - REAL AI Cartoon - Motu Patlu / Doraemon Style - Awaz Same - Kabhi Fail Nahi Hoga")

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

# ===== LAYER 3 - CARTOON FILTER - KABHI FAIL NAHI HOGA =====
def cartoon_filter(img_pil):
    try:
        img = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
        img = cv2.resize(img, (512, 512))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = cv2.medianBlur(gray, 5)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
        color = cv2.bilateralFilter(img, 9, 250, 250)
        cartoon = cv2.bitwise_and(color, color, mask=edges)
        # Thoda bright + cartoon jaisa color
        cartoon = cv2.convertScaleAbs(cartoon, alpha=1.1, beta=10)
        return Image.fromarray(cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB))
    except:
        return img_pil

# ===== LAYER 1 + 2 + 3 - SAB KUCH =====
def get_ai_image(img_pil, token, prompt):
    import io, tempfile, time, requests, urllib.parse, os
    img_small = img_pil.copy()
    img_small.thumbnail((512, 512))
    tmp_in = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    img_small.save(tmp_in.name); tmp_in.close()
    buf = io.BytesIO(); img_small.save(buf, format="PNG"); img_bytes = buf.getvalue()

    # ===== TOP 15 AI - SABSE BADHIYA WALE =====
    # 1. SPACES WALE - 8 AI - Sabse zyada chalte hai
    try:
        from gradio_client import Client, handle_file
        spaces = [
            "Qwen/Qwen-Image-Edit-2509",
            "Qwen/Qwen-Image-Edit",
            "multimodalart/Qwen-Image-Edit",
            "black-forest-labs/FLUX.1-schnell",
            "tonyassi/cartoonizer",
            "akhaliq/AnimeGANv2",
            "peteromallet/adversarial",
            "multimodalart/FLUX.1-dev",
        ]
        for space in spaces:
            try:
                st.info(f"AI try kar raha hu: {space} ...")
                client = Client(space, hf_token=token if token else None)
                try:
                    res = client.predict(image=handle_file(tmp_in.name), prompt=prompt, api_name="/infer")
                except:
                    try:
                        res = client.predict(handle_file(tmp_in.name), prompt, api_name="/infer")
                    except:
                        res = client.predict(handle_file(tmp_in.name), api_name="/predict")
                out_path = None
                if isinstance(res, str) and os.path.exists(res): out_path = res
                elif isinstance(res, (list, tuple)):
                    for x in res:
                        if isinstance(x, str) and os.path.exists(x): out_path = x; break
                        if isinstance(x, dict) and "path" in x: out_path = x["path"]; break
                elif isinstance(res, dict) and "path" in res: out_path = res["path"]
                if out_path:
                    return Image.open(out_path).convert("RGB"), f"REAL AI - {space}"
            except:
                continue
    except:
        pass

    # 2. HF INFERENCE WALE - 4 AI
    if token:
        try:
            from huggingface_hub import InferenceClient
            combos = [
                ("Qwen/Qwen-Image-Edit-2509", "nebius"),
                ("Qwen/Qwen-Image-Edit-2509", "together"),
                ("Qwen/Qwen-Image-Edit", "nebius"),
                ("stabilityai/stable-diffusion-xl-base-1.0", "hf-inference"),
            ]
            for model, provider in combos:
                try:
                    client = InferenceClient(token=token, provider=provider, timeout=90)
                    res = client.image_to_image(img_bytes, prompt=prompt, model=model)
                    if isinstance(res, bytes):
                        return Image.open(io.BytesIO(res)).convert("RGB"), f"REAL AI - {model}"
                    if isinstance(res, Image.Image):
                        return res.convert("RGB"), f"REAL AI - {model}"
                except:
                    continue
        except:
            pass

    # 3. FREE AI - 2 AI
    try:
        q = urllib.parse.quote(prompt + ", cartoon, colorful")
        for base in ["https://image.pollinations.ai/prompt/", "https://gen.pollinations.ai/image/"]:
def get_ai_image(img_pil, token, prompt):
    import io, tempfile, time, requests, urllib.parse, os
    img_small = img_pil.copy()
    img_small.thumbnail((512, 512))
    tmp_in = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    img_small.save(tmp_in.name); tmp_in.close()
    buf = io.BytesIO(); img_small.save(buf, format="PNG"); img_bytes = buf.getvalue()

    # ===== TOP 15 AI - SABSE BADHIYA WALE =====
    # 1. SPACES WALE - 8 AI - Sabse zyada chalte hai
    try:
        from gradio_client import Client, handle_file
        spaces = [
            "Qwen/Qwen-Image-Edit-2509",
            "Qwen/Qwen-Image-Edit",
            "multimodalart/Qwen-Image-Edit",
            "black-forest-labs/FLUX.1-schnell",
            "tonyassi/cartoonizer",
            "akhaliq/AnimeGANv2",
            "peteromallet/adversarial",
            "multimodalart/FLUX.1-dev",
        ]
        for space in spaces:
            try:
                st.info(f"AI try kar raha hu: {space} ...")
                client = Client(space, hf_token=token if token else None)
                try:
                    res = client.predict(image=handle_file(tmp_in.name), prompt=prompt, api_name="/infer")
                except:
                    try:
                        res = client.predict(handle_file(tmp_in.name), prompt, api_name="/infer")
                    except:
                        res = client.predict(handle_file(tmp_in.name), api_name="/predict")
                out_path = None
                if isinstance(res, str) and os.path.exists(res): out_path = res
                elif isinstance(res, (list, tuple)):
                    for x in res:
                        if isinstance(x, str) and os.path.exists(x): out_path = x; break
                        if isinstance(x, dict) and "path" in x: out_path = x["path"]; break
                elif isinstance(res, dict) and "path" in res: out_path = res["path"]
                if out_path:
                    return Image.open(out_path).convert("RGB"), f"REAL AI - {space}"
            except:
                continue
    except:
        pass

    # 2. HF INFERENCE WALE - 4 AI
    if token:
        try:
            from huggingface_hub import InferenceClient
            combos = [
                ("Qwen/Qwen-Image-Edit-2509", "nebius"),
                ("Qwen/Qwen-Image-Edit-2509", "together"),
                ("Qwen/Qwen-Image-Edit", "nebius"),
                ("stabilityai/stable-diffusion-xl-base-1.0", "hf-inference"),
            ]
            for model, provider in combos:
                try:
                    client = InferenceClient(token=token, provider=provider, timeout=90)
                    res = client.image_to_image(img_bytes, prompt=prompt, model=model)
                    if isinstance(res, bytes):
                        return Image.open(io.BytesIO(res)).convert("RGB"), f"REAL AI - {model}"
                    if isinstance(res, Image.Image):
                        return res.convert("RGB"), f"REAL AI - {model}"
                except:
                    continue
        except:
            pass

    # 3. FREE AI - 2 AI
    try:
        q = urllib.parse.quote(prompt + ", cartoon, colorful")
        for base in ["https://image.pollinations.ai/prompt/", "https://gen.pollinations.ai/image/"]:
            try:
                url = f"{base}{q}?width=512&height=512&nologo=true&seed={int(time.time())%10000}"
                r = requests.get(url, timeout=60)
                if r.status_code == 200 and len(r.content) > 5000:
                    return Image.open(io.BytesIO(r.content)).convert("RGB"), "FREE AI - Pollinations"
            except:
                continue
    except:
        pass

    # 4. LAST - FILTER - Kabhi khaali nahi
    return cartoon_filter(img_pil), "Cartoon Filter - Instant""

# ================= PHOTO =================
if choice == "📸 Photo - REAL AI":
    up = st.file_uploader("Photo Upload Karo", type=["jpg", "png", "jpeg"])
    if up:
        try:
            img = Image.open(up).convert("RGB")
        except:
            st.error("Photo kharab hai, dusri photo daalo"); st.stop()
        st.image(img, caption="Original", use_container_width=True)
        if st.button("✨ REAL AI Cartoon Banao"):
            token = st.secrets.get("HF_TOKEN", "") if hasattr(st, "secrets") else ""
            with st.spinner("Cartoon Bana Raha Hu... 10-40 Sec Ruko..."):
                try:
                    res, which = get_ai_image(img, token, prompts[style])
                    st.success(f"Ho Gaya! 🔥 - Bana {which} se")
                    st.image(res, caption=f"{style} - {which}", use_container_width=True)
                    b = io.BytesIO(); res.save(b, format="PNG")
                    st.download_button("⬇️ Download Cartoon Photo", b.getvalue(), "ai_cartoon.png", "image/png")
                except Exception as e:
                    st.error(f"Kuch gadbad hui: {e}")
                    st.image(cartoon_filter(img), caption="Cartoon Filter se ban gaya")

# ================= VIDEO =================
else:
    st.warning("⚠️ Video 8 sec tak ka daalo. Awaz same rahegi.")
    upv = st.file_uploader("Video Upload Karo", type=["mp4", "mov"])
    if upv:
        st.video(upv)
        c1, c2 = st.columns(2)
        with c1: start_sec = st.number_input("Kaha Se Shuru? (Sec)", 0, 60, 0)
        with c2: end_sec = st.number_input("Kaha Tak? (Sec)", 1, 60, 8)
        if st.button("✨ Video Edit + REAL AI Cartoon Banao"):
            token = st.secrets.get("HF_TOKEN", "") if hasattr(st, "secrets") else ""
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
                        ai_img, which = get_ai_image(pil, token, prompts[style])
                        st.write(f"Frame {done} bana {which} se")
                        last_ai_frame = cv2.cvtColor(np.array(ai_img.resize((w, h))), cv2.COLOR_RGB2BGR)
                    except Exception as e:
                        last_ai_frame = fr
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
                if orig.audio is not None:
                    audio_part = orig.audio.subclipped(start_sec, start_sec + total_time)
                    final = cartoon.with_audio(audio_part)
                else:
                    final = cartoon
                final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
                final.write_videofile(final_path, codec="libx264", audio_codec="aac", logger=None)
                st.success("Ho Gaya! Video Edit + REAL AI Cartoon + Same Awaz 🔥")
                st.video(final_path)
                with open(final_path, "rb") as f:
                    st.download_button("⬇️ Download Edited Cartoon Video", f.read(), "edited_cartoon_video.mp4", "video/mp4")
            except Exception as e:
                st.warning(f"Awaz me error, bina awaz wala dikha raha hu: {e}"); st.video(temp_no_audio)
