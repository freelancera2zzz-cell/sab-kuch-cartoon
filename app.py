# ============================================================
# SAB KUCH CARTOON - REAL AI - ULTIMATE EDITION
# Photo + Video + Edit + Music + Text + Background + 15 AI
# Motu Patlu / Doraemon / Chhota Bheem / Shinchan / Pixar
# ============================================================
import streamlit as st
from PIL import Image, ImageEnhance, ImageOps, ImageDraw, ImageFont
import io, cv2, numpy as np, tempfile, time, requests, urllib.parse, os, random

st.set_page_config(page_title="Sab Kuch Cartoon - REAL AI ULTIMATE", page_icon="🎨", layout="wide")
st.title("🎨 SAB KUCH CARTOON - REAL AI ULTIMATE 🤖🔥")
st.markdown("**Photo + Video + Edit + Music + Text + Background - Sab Ek Hi App Me - TOP 15 AI - Awaz Same**")
st.markdown("---")

# ================= SIDEBAR - SETTINGS =================
with st.sidebar:
    st.header("⚙️ Settings")
    st.write("Yaha se sab control karo")
    app_mode = st.radio("Kya Karna Hai?", ["📸 Photo Studio", "🎥 Video Studio", "ℹ️ Help"])
    st.markdown("---")
    st.subheader("🎨 Cartoon Style")
    style = st.selectbox("Style Chuno:", [
        "Motu Patlu Style - Indian Cartoon",
        "Doraemon / Nobita Style - Japanese Anime",
        "Chhota Bheem Style",
        "Shinchan Style",
        "Tom & Jerry Style",
        "Pokemon Style",
        "Pixar 3D Style",
        "Disney Style",
        "Anime Style",
        "Comic Book Style",
        "3D Realistic Cartoon",
        "Old Cartoon - 90s Style"
    ])
    st.markdown("---")
    st.subheader("✨ Photo Setting")
    brightness = st.slider("Brightness", 0.5, 2.0, 1.0, 0.1)
    contrast = st.slider("Contrast", 0.5, 2.0, 1.0, 0.1)
    color_level = st.slider("Color - Kitna Gehra", 0.5, 2.0, 1.2, 0.1)
    sharpness = st.slider("Sharpness", 0.5, 2.5, 1.2, 0.1)
    st.markdown("---")
    st.subheader("🔤 Text Likna Ho To")
    add_text = st.checkbox("Photo / Video Pe Text Likhu?")
    text_input = st.text_input("Kya Likhu?", "Motu Patlu Fan")
    text_color = st.color_picker("Text Ka Color", "#FFFFFF")
    text_size = st.slider("Text Kitna Bada?", 20, 100, 40)
    st.markdown("---")
    st.subheader("🎵 Video Music")
    keep_audio = st.checkbox("Original Awaz Rakhu?", True)
    video_speed = st.selectbox("Video Speed", ["Normal - 1x", "Slow - 0.5x", "Fast - 1.5x", "Fast - 2x"])
    st.markdown("---")
    st.caption("Made With ❤️ - REAL AI - TOP 15 AI")

prompts = {
    "Motu Patlu Style - Indian Cartoon": "Transform this photo into Indian cartoon TV show style like Motu Patlu, 2D cartoon, big round eyes, thick outlines, bright colors, funny cartoon, keep same person, same pose, same background, high quality",
    "Doraemon / Nobita Style - Japanese Anime": "Transform this photo into Japanese anime cartoon style like Doraemon Nobita, 2D anime, cute big eyes, simple clean lines, soft colors, classic TV cartoon, keep same person, same pose, same background, high quality",
    "Chhota Bheem Style": "Transform this photo into Indian kids cartoon style like Chhota Bheem, 2D cartoon, big eyes, colorful, funny, village look, keep same person, same pose, high quality",
    "Shinchan Style": "Transform this photo into Shinchan cartoon style, funny 2D cartoon, thick eyebrows, funny face, bright colors, keep same person, same pose, high quality",
    "Tom & Jerry Style": "Transform this photo into Tom and Jerry classic cartoon style, old American cartoon, funny, expressive, bold outlines, keep same person, same pose, high quality",
    "Pokemon Style": "Transform this photo into Pokemon anime style, Japanese anime, colorful, big eyes, dynamic, keep same person, same pose, high quality",
    "Pixar 3D Style": "Transform this photo into Pixar 3D animated movie style, 3D cartoon character, cute, highly detailed, smooth skin, big eyes, keep same person, same pose, high quality",
    "Disney Style": "Transform this photo into Disney animated movie style, 3D cartoon, magical, cute, detailed, keep same person, same pose, high quality",
    "Anime Style": "Transform this photo into anime style, anime character, big eyes, clean lines, vibrant colors, keep same person, same pose, high quality",
    "Comic Book Style": "Transform this photo into comic book style, bold outlines, halftone dots, vibrant comic colors, keep same person, same pose, high quality",
    "3D Realistic Cartoon": "Transform this photo into 3D realistic cartoon style, semi-realistic, detailed skin, cartoon eyes, cinematic, keep same person, same pose, high quality",
    "Old Cartoon - 90s Style": "Transform this photo into 90s old cartoon style, retro cartoon, grainy, vintage colors, classic TV cartoon, keep same person, same pose, high quality",
}

# ================= HELPER FUNCTIONS =================
def apply_photo_settings(img_pil):
    try:
        img = img_pil.copy()
        if brightness != 1.0:
            img = ImageEnhance.Brightness(img).enhance(brightness)
        if contrast != 1.0:
            img = ImageEnhance.Contrast(img).enhance(contrast)
        if color_level != 1.0:
            img = ImageEnhance.Color(img).enhance(color_level)
        if sharpness != 1.0:
            img = ImageEnhance.Sharpness(img).enhance(sharpness)
        return img
    except:
        return img_pil

def add_text_to_image(img_pil):
    try:
        if not add_text or not text_input:
            return img_pil
        img = img_pil.copy().convert("RGB")
        draw = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", text_size)
        except:
            font = ImageFont.load_default()
        # Text ko neeche lagao + black outline taaki saaf dikhe
        w, h = img.size
        bbox = draw.textbbox((0, 0), text_input, font=font)
        tw = bbox[2] - bbox[0]
        x = (w - tw) // 2
        y = h - text_size - 30
        # Outline
        for dx in [-2, 2, 0, 0]:
            for dy in [-2, 2, 0, 0]:
                draw.text((x+dx, y+dy), text_input, fill="black", font=font)
        draw.text((x, y), text_input, fill=text_color, font=font)
        return img
    except:
        return img_pil

def cartoon_filter(img_pil, style_name=""):
    try:
        img = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
        img = cv2.resize(img, (512, 512))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = cv2.medianBlur(gray, 5)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
        color = cv2.bilateralFilter(img, 9, 250, 250)
        cartoon = cv2.bitwise_and(color, color, mask=edges)
        cartoon = cv2.convertScaleAbs(cartoon, alpha=1.15, beta=12)
        # Style ke hisab se thoda color badlo
        if "Anime" in style_name or "Doraemon" in style_name or "Pokemon" in style_name:
            cartoon = cv2.convertScaleAbs(cartoon, alpha=1.1, beta=15)
        if "Pixar" in style_name or "Disney" in style_name:
            cartoon = cv2.detailEnhance(cartoon, sigma_s=10, sigma_r=0.15)
        return Image.fromarray(cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB))
    except:
        return img_pil

def get_ai_image(img_pil, token, prompt):
    img_small = img_pil.copy()
    img_small.thumbnail((512, 512))
    tmp_in = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    img_small.save(tmp_in.name); tmp_in.close()
    buf = io.BytesIO(); img_small.save(buf, format="PNG"); img_bytes = buf.getvalue()

    # LAYER 1 - SPACES - 8 AI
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
                st.info(f"🤖 AI try kar raha hu: {space} ...")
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

    # LAYER 2 - HF INFERENCE - 4 AI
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

    # LAYER 3 - FREE AI - 2 AI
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

    return cartoon_filter(img_pil, style), "Cartoon Filter - Instant"

# ================= HELP =================
if app_mode == "ℹ️ Help":
    st.header("ℹ️ Kaise Use Kare? - Full Guide")
    st.markdown("""
    **PHOTO STUDIO:**
    1. Photo upload karo
    2. Left side se Style chuno - Motu Patlu / Doraemon / Shinchan
    3. Brightness / Color badalna ho to sidebar se badlo
    4. Text likhna ho to sidebar me Text on karo
    5. `REAL AI Cartoon Banao` dabao - 40-60 sec ruko - Download karo

    **VIDEO STUDIO:**
    1. Video upload karo - 8 sec tak ka
    2. Start / End sec daalo - Video kaatne ke liye
    3. Speed chuno - Slow / Fast
    4. Text likhna ho to sidebar me on karo
    5. `Video Edit + REAL AI Cartoon Banao` dabao - 5-6 min ruko - Awaz same rahegi

    **AGAR AI BUSY BOLE TO:**
    - 1 min ruk ke dobara dabao - 15 AI hai, ek na ek chalega
    - Token Secrets me daala hua hona chahiye - `HF_TOKEN = "hf_..."`

    **TIPS:**
    - Chota video daalo - 5 sec wala sabse fast banega
    - Saaf photo daalo - Andhere wali photo me cartoon kharab banega
    - Pehle PHOTO pe try karo - Photo ban gaya to video bhi ban jayega
    """)
    st.success("Koi dikkat aaye to screenshot bhej dena!")

# ================= PHOTO STUDIO =================
elif app_mode == "📸 Photo Studio":
    st.header("📸 Photo Studio - REAL AI Cartoon")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("1. Photo Upload Karo")
        up = st.file_uploader("Photo Chuno", type=["jpg", "png", "jpeg"])
        bg_option = st.selectbox("Background Kya Karu?", ["Same Rakhu", "Blur Kar Du", "Cartoon Background"])
        make_btn = st.button("✨ REAL AI Cartoon Banao", use_container_width=True)
        if st.button("🔄 Random Style Try Karo", use_container_width=True):
            st.session_state["random_style"] = random.choice(list(prompts.keys()))
            st.rerun()
    with col2:
        st.subheader("2. Result Yaha Aayega")
        if up:
            img = Image.open(up).convert("RGB")
            # Preview - Settings lagake dikhao
            preview = apply_photo_settings(img)
            st.image(preview, caption="Original - Settings Ke Saath Preview", use_container_width=True)
            if make_btn:
                token = st.secrets.get("HF_TOKEN", "") if hasattr(st, "secrets") else ""
                # Background blur option
                if bg_option == "Blur Kar Du":
                    try:
                        cv_img = cv2.cvtColor(np.array(preview), cv2.COLOR_RGB2BGR)
                        cv_img = cv2.GaussianBlur(cv_img, (15, 15), 0)
                        preview = Image.fromarray(cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB))
                    except:
                        pass
                with st.spinner("TOP 15 AI se Cartoon Bana Raha Hu... 40-60 Sec Ruko..."):
                    res, which = get_ai_image(preview, token, prompts[style])
                    res = apply_photo_settings(res)
                    res = add_text_to_image(res)
                    st.success(f"Ho Gaya! 🔥 - Bana {which} se - Style: {style}")
                    st.image(res, caption=f"{style} - {which}", use_container_width=True)
                    b = io.BytesIO(); res.save(b, format="PNG")
                    st.download_button("⬇️ Download Cartoon Photo", b.getvalue(), "ai_cartoon.png", "image/png", use_container_width=True)
                    st.download_button("⬇️ Download HD - JPG", b.getvalue(), "ai_cartoon.jpg", "image/jpeg", use_container_width=True)
        else:
            st.info("👈 Pehle photo upload karo - Fir cartoon banega")

# ================= VIDEO STUDIO =================
else:
    st.header("🎥 Video Studio - Edit + REAL AI Cartoon + Awaz Same")
    col1, col2 = st.columns([1, 1])
    with col1:
        st.subheader("1. Video Upload Karo")
        upv = st.file_uploader("Video Chuno - Max 8 Sec", type=["mp4", "mov"])
        start_sec = st.number_input("Video Kaha Se Shuru? (Sec)", 0, 60, 0)
        end_sec = st.number_input("Video Kaha Tak Rakhe? (Sec)", 1, 60, 8)
        quality = st.selectbox("Video Quality", ["Normal - Fast", "HD - Slow"])
        make_vid = st.button("✨ Video Edit + REAL AI Cartoon Banao", use_container_width=True)
    with col2:
        st.subheader("2. Result Yaha Aayega")
        if upv:
            st.video(upv)
            st.info(f"Edit: {start_sec} sec se {end_sec} sec tak - Speed: {video_speed} - Awaz: {'Same Rahegi' if keep_audio else 'Nahi Rahegi'} - Text: {text_input if add_text else 'Nahi'}")
            if make_vid:
                token = st.secrets.get("HF_TOKEN", "") if hasattr(st, "secrets") else ""
                t = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4"); t.write(upv.read()); t.close()
                cap = cv2.VideoCapture(t.name)
                orig_fps = int(cap.get(cv2.CAP_PROP_FPS)) or 24
                w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                # Speed ke hisab se FPS badlo
                if "0.5x" in video_speed:
                    out_fps = max(12, orig_fps // 2)
                elif "1.5x" in video_speed:
                    out_fps = int(orig_fps * 1.5)
                elif "2x" in video_speed:
                    out_fps = orig_fps * 2
                else:
                    out_fps = orig_fps
                cap.set(cv2.CAP_PROP_POS_FRAMES, int(start_sec * orig_fps))
                total_time = max(1, end_sec - start_sec)
                if total_time > 8:
                    st.warning("8 sec se zyada hai, pehle 8 sec hi bana raha hu"); total_time = 8
                step = orig_fps
                temp_no_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
                out = cv2.VideoWriter(temp_no_audio, cv2.VideoWriter_fourcc(*'mp4v'), out_fps, (w, h))
                progress = st.progress(0)
                frame_no = 0; done = 0; total_frames = int(total_time); last_ai_frame = None
                st.write(f"Video Edit ho raha hai... {start_sec} sec se {start_sec+total_time} sec tak - Style: {style}")
                while True:
                    ret, fr = cap.read()
                    if not ret: break
                    if frame_no % step == 0:
                        done += 1
                        if done > total_frames: break
                        st.write(f"AI Frame {done} / {total_frames} - {style} bana raha hai...")
                        pil = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
                        pil = apply_photo_settings(pil)
                        try:
                            ai_img, which = get_ai_image(pil, token, prompts[style])
                            st.write(f"Frame {done} bana {which} se")
                            ai_pil = Image.fromarray(cv2.cvtColor(np.array(ai_img.resize((w, h))), cv2.COLOR_RGB2BGR)) if False else ai_img.resize((w, h))
                            # Text add karo video frame pe
                            if add_text and text_input:
                                ai_pil = add_text_to_image(ai_pil)
                            last_ai_frame = cv2.cvtColor(np.array(ai_pil), cv2.COLOR_RGB2BGR)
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
                    if keep_audio and orig.audio is not None:
                        audio_part = orig.audio.subclipped(start_sec, start_sec + total_time)
                        # Speed ke hisab se audio bhi fast/slow - Simple me same rakha
                        final = cartoon.with_audio(audio_part)
                    else:
                        final = cartoon
                    final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
                    final.write_videofile(final_path, codec="libx264", audio_codec="aac", logger=None)
                    st.success("Ho Gaya! Video Edit + REAL AI Cartoon + Same Awaz 🔥")
                    st.video(final_path)
                    with open(final_path, "rb") as f:
                        st.download_button("⬇️ Download Edited Cartoon Video", f.read(), "edited_cartoon_video.mp4", "video/mp4", use_container_width=True)
                except Exception as e:
                    st.warning(f"Awaz me error: {e}"); st.video(temp_no_audio)
        else:
            st.info("👈 Pehle video upload karo - Fir cartoon banega")
