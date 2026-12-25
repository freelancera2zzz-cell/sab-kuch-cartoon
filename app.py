import streamlit as st
from PIL import Image, ImageEnhance, ImageDraw, ImageFont
import io, cv2, numpy as np, tempfile, time, requests, urllib.parse, os, random

# ================= VS BUDDY - MODERN STYLISH UI =================
st.set_page_config(page_title="VS BUDDY - AI Cartoon Studio", page_icon="✨", layout="wide")

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%); color: white; }
    h1, h2, h3 { color: white !important; font-family: 'Poppins', sans-serif; }
    .vs-title {
        text-align: center; padding: 20px; border-radius: 20px;
        background: linear-gradient(90deg, #FF6B6B, #FFD93D, #6BCB77, #4D96FF, #B983FF);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        font-size: 60px; font-weight: 900; letter-spacing: 2px; line-height: 1.1;
    }
    .vs-sub { text-align: center; color: #E0E0E0; font-size: 18px; margin-top: -10px; }
    .vs-card {
        background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15);
        border-radius: 20px; padding: 20px; backdrop-filter: blur(10px);
    }
    .stButton > button {
        background: linear-gradient(90deg, #FF6B6B, #B983FF) !important;
        color: white !important; border: none !important; border-radius: 15px !important;
        padding: 12px 20px !important; font-size: 18px !important; font-weight: 700 !important;
        box-shadow: 0 8px 25px rgba(255,107,107,0.4);
    }
    .stButton > button:hover { transform: scale(1.02); }
    .stDownloadButton > button {
        background: linear-gradient(90deg, #00C9A7, #00B4DB) !important;
        color: white !important; border-radius: 15px !important; font-weight: 700 !important;
    }
    .stSelectbox, .stSlider, .stTextInput { color: white; }
    .badge { display: inline-block; background: #FFD93D; color: black; padding: 4px 12px; border-radius: 20px; font-weight: 700; font-size: 13px; margin: 2px; }
    .feature-box { background: rgba(255,255,255,0.10); border-radius: 15px; padding: 12px; text-align: center; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="vs-title">✨ VS BUDDY ✨</div>', unsafe_allow_html=True)
st.markdown('<div class="vs-sub">🔥 AI Cartoon Studio • Photo • Video • Ultra HD • 4K Quality • Awaz Same 🔥</div>', unsafe_allow_html=True)
st.markdown('<div style="text-align:center; margin-top:10px;"><span class="badge">🚀 REAL AI</span> <span class="badge">🎨 12 STYLES</span> <span class="badge">🎥 VIDEO EDIT</span> <span class="badge">🔊 AWAZ SAME</span> <span class="badge">💎 ULTRA HD</span> <span class="badge">⚡ FAST</span></div>', unsafe_allow_html=True)
st.markdown("---")

# Top Features Row
c1, c2, c3, c4 = st.columns(4)
with c1: st.markdown('<div class="feature-box">📸<br><b>Photo AI</b><br>Ultra HD Cartoon</div>', unsafe_allow_html=True)
with c2: st.markdown('<div class="feature-box">🎥<br><b>Video AI</b><br>Edit + Cartoon</div>', unsafe_allow_html=True)
with c3: st.markdown('<div class="feature-box">🎨<br><b>12 Styles</b><br>Motu Patlu to Pixar</div>', unsafe_allow_html=True)
with c4: st.markdown('<div class="feature-box">💎<br><b>4K Quality</b><br>Ultra HD Download</div>', unsafe_allow_html=True)
st.markdown("---")

choice = st.radio("Kya Banana Hai?", ["📸 Photo Studio - VS BUDDY", "🎥 Video Studio - VS BUDDY", "ℹ️ VS BUDDY Help"], horizontal=True)

with st.sidebar:
    st.markdown("### ✨ VS BUDDY - Control Panel")
    st.markdown("Yaha se sab control karo 👇")
    style = st.selectbox("🎨 Cartoon Style Chuno:", [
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
    st.markdown("### 💎 Ultra HD Setting")
    hd_quality = st.selectbox("Quality Chuno:", ["Ultra HD - 1024px (Best)", "HD - 768px (Fast)", "Normal - 512px (Super Fast)"])
    if "1024" in hd_quality: TARGET_SIZE = 1024
    elif "768" in hd_quality: TARGET_SIZE = 768
    else: TARGET_SIZE = 512
    brightness = st.slider("☀️ Brightness", 0.5, 2.0, 1.1, 0.1)
    contrast = st.slider("🌗 Contrast", 0.5, 2.0, 1.1, 0.1)
    color_level = st.slider("🎨 Color - Kitna Gehra", 0.5, 2.0, 1.25, 0.1)
    sharpness = st.slider("✨ Sharpness - Ultra HD Ke Liye", 0.5, 3.0, 1.5, 0.1)
    st.markdown("---")
    st.markdown("### 🔤 Text / Watermark")
    add_text = st.checkbox("Photo / Video Pe Text Likhu?")
    text_input = st.text_input("Kya Likhu?", "VS BUDDY ✨")
    text_color = st.color_picker("Text Ka Color", "#FFFFFF")
    text_size = st.slider("Text Kitna Bada?", 20, 120, 48)
    st.markdown("---")
    st.markdown("### 🎵 Video Setting")
    keep_audio = st.checkbox("Original Awaz Rakhu?", True)
    video_speed = st.selectbox("Video Speed", ["Normal - 1x", "Slow - 0.5x", "Fast - 1.5x", "Fast - 2x"])
    st.markdown("---")
    st.markdown("### 👑 VS BUDDY PRO")
    st.info("VS BUDDY - Tera Personal AI Dost - Photo + Video Sab Cartoon Banayega!")

prompts = {
    "Motu Patlu Style - Indian Cartoon": "Transform this photo into Indian cartoon TV show style like Motu Patlu, 2D cartoon, big round eyes, thick outlines, bright colors, funny cartoon, keep same person, same face, same pose, same background, ultra HD, high quality, 4k",
    "Doraemon / Nobita Style - Japanese Anime": "Transform this photo into Japanese anime cartoon style like Doraemon Nobita, 2D anime, cute big eyes, simple clean lines, soft colors, keep same person, same face, same pose, same background, ultra HD, high quality, 4k",
    "Chhota Bheem Style": "Transform this photo into Indian kids cartoon style like Chhota Bheem, 2D cartoon, big eyes, colorful, funny, keep same person, same face, same pose, ultra HD, high quality",
    "Shinchan Style": "Transform this photo into Shinchan cartoon style, funny 2D cartoon, thick eyebrows, funny face, bright colors, keep same person, same face, same pose, ultra HD, high quality",
    "Tom & Jerry Style": "Transform this photo into Tom and Jerry classic cartoon style, old American cartoon, funny, expressive, bold outlines, keep same person, same face, same pose, ultra HD, high quality",
    "Pokemon Style": "Transform this photo into Pokemon anime style, Japanese anime, colorful, big eyes, dynamic, keep same person, same face, same pose, ultra HD, high quality",
    "Pixar 3D Style": "Transform this photo into Pixar 3D animated movie style, 3D cartoon character, cute, highly detailed, smooth skin, big eyes, keep same person, same face, same pose, ultra HD, 4k, high quality",
    "Disney Style": "Transform this photo into Disney animated movie style, 3D cartoon, magical, cute, detailed, keep same person, same face, same pose, ultra HD, 4k, high quality",
    "Anime Style": "Transform this photo into anime style, anime character, big eyes, clean lines, vibrant colors, keep same person, same face, same pose, ultra HD, high quality",
    "Comic Book Style": "Transform this photo into comic book style, bold outlines, halftone dots, vibrant comic colors, keep same person, same face, same pose, ultra HD, high quality",
    "3D Realistic Cartoon": "Transform this photo into 3D realistic cartoon style, semi-realistic, detailed skin, cartoon eyes, cinematic, keep same person, same face, same pose, ultra HD, 4k, high quality",
    "Old Cartoon - 90s Style": "Transform this photo into 90s old cartoon style, retro cartoon, grainy, vintage colors, classic TV cartoon, keep same person, same face, same pose, ultra HD, high quality",
}

def apply_photo_settings(img_pil):
    try:
        img = img_pil.copy()
        if brightness != 1.0: img = ImageEnhance.Brightness(img).enhance(brightness)
        if contrast != 1.0: img = ImageEnhance.Contrast(img).enhance(contrast)
        if color_level != 1.0: img = ImageEnhance.Color(img).enhance(color_level)
        if sharpness != 1.0: img = ImageEnhance.Sharpness(img).enhance(sharpness)
        return img
    except:
        return img_pil

def add_text_to_image(img_pil):
    try:
        if not add_text or not text_input: return img_pil
        img = img_pil.copy().convert("RGB")
        draw = ImageDraw.Draw(img)
        try: font = ImageFont.truetype("DejaVuSans-Bold.ttf", text_size)
        except: font = ImageFont.load_default()
        w, h = img.size
        bbox = draw.textbbox((0, 0), text_input, font=font)
        tw = bbox[2] - bbox[0]
        x = (w - tw) // 2; y = h - text_size - 30
        for dx in [-3, 3, 0, 0]:
            for dy in [-3, 3, 0, 0]:
                draw.text((x+dx, y+dy), text_input, fill="black", font=font)
        draw.text((x, y), text_input, fill=text_color, font=font)
        # VS BUDDY watermark upar
        draw.text((15, 15), "VS BUDDY ✨", fill=(255, 255, 255), font=font)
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
        cartoon = cv2.detailEnhance(cartoon, sigma_s=10, sigma_r=0.15)
        return Image.fromarray(cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB))
    except:
        return img_pil

def upscale_ultra_hd(img_pil):
    try:
        # Ultra HD - Bada karo + Sharp karo - 1024 tak
        w, h = img_pil.size
        if max(w, h) < TARGET_SIZE:
            scale = TARGET_SIZE / max(w, h)
            img_pil = img_pil.resize((int(w*scale), int(h*scale)), Image.LANCZOS)
        img_pil = ImageEnhance.Sharpness(img_pil).enhance(1.4)
        img_pil = ImageEnhance.Color(img_pil).enhance(1.1)
        return img_pil
    except:
        return img_pil

# ===== VS BUDDY AI - POLLINATIONS FLUX - IMAGE TO IMAGE =====
def get_ai_image(img_pil, token, prompt):
    img_small = img_pil.copy()
    img_small.thumbnail((512, 512))
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    img_small.save(tmp.name); tmp.close()
    img_url = ""
    try:
        with open(tmp.name, "rb") as f:
            r = requests.post("https://catbox.moe/user/api.php", data={"reqtype": "fileupload"}, files={"fileToUpload": f}, timeout=30)
        if r.status_code == 200 and r.text.startswith("https://"):
            img_url = r.text.strip()
    except:
        img_url = ""
    try:
        st.info(f"🤖 VS BUDDY AI - Teri photo dekh ke {style} bana raha hu... Ultra HD me... 20-30 sec...")
        q = urllib.parse.quote(prompt)
        if img_url:
            url = f"https://image.pollinations.ai/prompt/{q}?image={urllib.parse.quote(img_url)}&width={TARGET_SIZE}&height={TARGET_SIZE}&nologo=true&seed={int(time.time())%10000}&model=flux&enhance=true"
        else:
            url = f"https://image.pollinations.ai/prompt/{q}?width={TARGET_SIZE}&height={TARGET_SIZE}&nologo=true&seed={int(time.time())%10000}&model=flux&enhance=true"
        r = requests.get(url, timeout=120)
        if r.status_code == 200 and len(r.content) > 5000:
            return Image.open(io.BytesIO(r.content)).convert("RGB"), "VS BUDDY REAL AI - FLUX Ultra HD"
    except Exception as e:
        st.warning(f"AI error: {e}")
    try:
        from gradio_client import Client, handle_file
        for space in ["Qwen/Qwen-Image-Edit-2509", "Qwen/Qwen-Image-Edit"]:
            try:
                client = Client(space, hf_token=token if token else None)
                res = client.predict(image=handle_file(tmp.name), prompt=prompt, api_name="/infer")
                out_path = None
                if isinstance(res, str) and os.path.exists(res): out_path = res
                elif isinstance(res, (list, tuple)):
                    for x in res:
                        if isinstance(x, str) and os.path.exists(x): out_path = x; break
                        if isinstance(x, dict) and "path" in x: out_path = x["path"]; break
                if out_path:
                    return Image.open(out_path).convert("RGB"), f"VS BUDDY REAL AI - {space}"
            except:
                continue
    except:
        pass
    return cartoon_filter(img_pil, style), "VS BUDDY Filter - Instant"

# ================= HELP =================
if choice == "ℹ️ VS BUDDY Help":
    st.header("ℹ️ VS BUDDY - Kaise Use Kare?")
    st.markdown("""
    <div class="vs-card">
    <b>📸 PHOTO:</b> Photo upload karo → Style chuno → Brightness / Color badlo → Text likhna ho to likho → <b>VS BUDDY Cartoon Banao</b> dabao → Ultra HD Download karo<br><br>
    <b>🎥 VIDEO:</b> Video upload karo (8 sec tak) → Start / End sec daalo → Speed chuno → <b>Video Edit + Cartoon Banao</b> dabao → Awaz same rahegi<br><br>
    <b>💎 ULTRA HD:</b> Left side me Quality me <b>Ultra HD - 1024px</b> select karo - Sabse saaf banega<br><br>
    <b>🔥 TIPS:</b> Saaf photo daalo • 5 sec ka video sabse fast banega • Pehle PHOTO pe try karo
    </div>
    """, unsafe_allow_html=True)
    st.success("VS BUDDY - Tera Dost - Koi dikkat aaye to screenshot bhej dena!")

# ================= PHOTO STUDIO =================
elif choice == "📸 Photo Studio - VS BUDDY":
    st.header("📸 VS BUDDY - Photo Studio 💎")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="vs-card"><b>1. Photo Upload Karo 👇</b></div>', unsafe_allow_html=True)
        up = st.file_uploader("Photo Chuno", type=["jpg", "png", "jpeg"])
        bg_option = st.selectbox("Background?", ["Same Rakhu", "Blur Kar Du", "VS BUDDY Style Background"])
        if st.button("🎲 Random Style Try Karo"):
            st.session_state["rand"] = random.choice(list(prompts.keys()))
            st.rerun()
        make_btn = st.button("✨ VS BUDDY Cartoon Banao - Ultra HD", use_container_width=True)
    with col2:
        st.markdown('<div class="vs-card"><b>2. Result Yaha Aayega 👇</b></div>', unsafe_allow_html=True)
        if up:
            img = Image.open(up).convert("RGB")
            preview = apply_photo_settings(img)
            st.image(preview, caption="Original - VS BUDDY Preview", use_container_width=True)
            if make_btn:
                token = st.secrets.get("HF_TOKEN", "") if hasattr(st, "secrets") else ""
                if bg_option == "Blur Kar Du":
                    try:
                        cv_img = cv2.cvtColor(np.array(preview), cv2.COLOR_RGB2BGR)
                        cv_img = cv2.GaussianBlur(cv_img, (15, 15), 0)
                        preview = Image.fromarray(cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB))
                    except: pass
                with st.spinner("✨ VS BUDDY AI - Ultra HD Cartoon Bana Raha Hu... 20-40 Sec..."):
                    res, which = get_ai_image(preview, token, prompts[style])
                    res = upscale_ultra_hd(res)
                    res = apply_photo_settings(res)
                    res = add_text_to_image(res)
                    st.success(f"🎉 Ho Gaya! - Bana {which} se - Style: {style} - Quality: {hd_quality}")
                    st.image(res, caption=f"VS BUDDY ✨ - {style} - {which}", use_container_width=True)
                    b = io.BytesIO(); res.save(b, format="PNG")
                    st.download_button("⬇️ Download Ultra HD PNG", b.getvalue(), "vs_buddy_cartoon_ultra_hd.png", "image/png", use_container_width=True)
                    b2 = io.BytesIO(); res.save(b2, format="JPEG", quality=95)
                    st.download_button("⬇️ Download HD JPG", b2.getvalue(), "vs_buddy_cartoon_hd.jpg", "image/jpeg", use_container_width=True)
        else:
            st.info("👈 Pehle photo upload karo - VS BUDDY cartoon banayega!")

# ================= VIDEO STUDIO =================
else:
    st.header("🎥 VS BUDDY - Video Studio 💎")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="vs-card"><b>1. Video Upload Karo 👇</b></div>', unsafe_allow_html=True)
        upv = st.file_uploader("Video Chuno - Max 8 Sec", type=["mp4", "mov"])
        start_sec = st.number_input("Video Kaha Se Shuru? (Sec)", 0, 60, 0)
        end_sec = st.number_input("Video Kaha Tak? (Sec)", 1, 60, 8)
        make_vid = st.button("✨ VS BUDDY Video Edit + Cartoon Banao - Ultra HD", use_container_width=True)
    with col2:
        st.markdown('<div class="vs-card"><b>2. Result Yaha Aayega 👇</b></div>', unsafe_allow_html=True)
        if upv:
            st.video(upv)
            st.info(f"✂️ Edit: {start_sec} sec se {end_sec} sec tak • ⚡ Speed: {video_speed} • 🔊 Awaz: {'Same' if keep_audio else 'Off'} • 🎨 Style: {style} • 💎 Quality: {hd_quality}")
            if make_vid:
                token = st.secrets.get("HF_TOKEN", "") if hasattr(st, "secrets") else ""
                t = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4"); t.write(upv.read()); t.close()
                cap = cv2.VideoCapture(t.name)
                orig_fps = int(cap.get(cv2.CAP_PROP_FPS)) or 24
                w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                if "0.5x" in video_speed: out_fps = max(12, orig_fps // 2)
                elif "1.5x" in video_speed: out_fps = int(orig_fps * 1.5)
                elif "2x" in video_speed: out_fps = orig_fps * 2
                else: out_fps = orig_fps
                cap.set(cv2.CAP_PROP_POS_FRAMES, int(start_sec * orig_fps))
                total_time = max(1, end_sec - start_sec)
                if total_time > 8:
                    st.warning("8 sec se zyada hai, pehle 8 sec hi bana raha hu"); total_time = 8
                step = orig_fps
                temp_no_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
                out = cv2.VideoWriter(temp_no_audio, cv2.VideoWriter_fourcc(*'mp4v'), out_fps, (w, h))
                progress = st.progress(0)
                frame_no = 0; done = 0; total_frames = int(total_time); last_ai_frame = None
                st.write(f"🎬 VS BUDDY Video Edit ho raha hai... {start_sec} sec se {start_sec+total_time} sec tak - Style: {style}")
                while True:
                    ret, fr = cap.read()
                    if not ret: break
                    if frame_no % step == 0:
                        done += 1
                        if done > total_frames: break
                        st.write(f"🤖 AI Frame {done} / {total_frames} - {style} bana raha hai...")
                        pil = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
                        pil = apply_photo_settings(pil)
                        try:
                            ai_img, which = get_ai_image(pil, token, prompts[style])
                            st.write(f"✅ Frame {done} bana {which} se")
                            ai_pil = ai_img.resize((w, h))
                            if add_text and text_input: ai_pil = add_text_to_image(ai_pil)
                            last_ai_frame = cv2.cvtColor(np.array(ai_pil), cv2.COLOR_RGB2BGR)
                        except:
                            last_ai_frame = fr
                        progress.progress(done / total_frames)
                    if last_ai_frame is not None: out.write(last_ai_frame)
                    else: out.write(fr)
                    frame_no += 1
                    if frame_no > orig_fps * total_time: break
                cap.release(); out.release()
                st.write("🔊 Awaz jod raha hu... Original awaz same rahegi...")
                try:
                    from moviepy import VideoFileClip
                    orig = VideoFileClip(t.name)
                    cartoon = VideoFileClip(temp_no_audio)
                    if keep_audio and orig.audio is not None:
                        audio_part = orig.audio.subclipped(start_sec, start_sec + total_time)
                        final = cartoon.with_audio(audio_part)
                    else:
                        final = cartoon
                    final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
                    final.write_videofile(final_path, codec="libx264", audio_codec="aac", logger=None)
                    st.success("🎉 Ho Gaya! VS BUDDY Video Edit + REAL AI Cartoon + Same Awaz 🔥")
                    st.video(final_path)
                    with open(final_path, "rb") as f:
                        st.download_button("⬇️ Download VS BUDDY Ultra HD Video", f.read(), "vs_buddy_cartoon_video.mp4", "video/mp4", use_container_width=True)
                except Exception as e:
                    st.warning(f"Awaz me error: {e}"); st.video(temp_no_audio)
        else:
            st.info("👈 Pehle video upload karo - VS BUDDY cartoon banayega!")

st.markdown("---")
st.markdown('<div style="text-align:center; color:#AAA;">Made With ❤️ By <b>VS BUDDY</b> • Tera Personal AI Dost • Photo + Video • Ultra HD • All Rights Reserved</div>', unsafe_allow_html=True)
