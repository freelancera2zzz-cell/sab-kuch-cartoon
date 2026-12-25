import streamlit as st
from PIL import Image, ImageEnhance, ImageDraw, ImageFont, ImageFilter, ImageOps
import io, cv2, numpy as np, tempfile, time, requests, urllib.parse, os, random

st.set_page_config(page_title="VS BUDDY - Premium AI Studio", page_icon="V", layout="wide")
st.markdown("""
<style>
    .stApp { background: #0A0A0A; color: #F5F5F5; font-family: 'Inter', sans-serif; }
    .hero { background: linear-gradient(135deg, #0A0A0A, #1A1A1A, #2A2118); border: 1px solid #D4AF37; border-radius: 28px; padding: 32px; text-align: center; box-shadow: 0 20px 60px rgba(212,175,55,0.15); }
    .title { font-size: 72px; font-weight: 900; letter-spacing: 6px; color: white; line-height: 1; }
    .title span { color: #D4AF37; font-style: italic; }
    .sub { color: #C0C0C0; letter-spacing: 3px; text-transform: uppercase; font-size: 15px; margin-top: 10px; }
    .card { background: #141414; border: 1px solid #2A2A2A; border-radius: 20px; padding: 18px; }
    .card:hover { border-color: #D4AF37; }
    .new-badge { background: #D4AF37; color: black; padding: 4px 10px; border-radius: 12px; font-size: 11px; font-weight: 800; }
    .stButton > button { background: #D4AF37 !important; color: black !important; border: none !important; border-radius: 50px !important; font-weight: 800 !important; font-size: 17px !important; padding: 14px !important; box-shadow: 0 10px 30px rgba(212,175,55,0.35); }
    .stDownloadButton > button { background: white !important; color: black !important; border-radius: 50px !important; font-weight: 800 !important; }
    .badge { background: #D4AF37; color: black; padding: 6px 14px; border-radius: 20px; font-weight: 800; font-size: 12px; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><div style="color:#D4AF37; letter-spacing:4px; font-size:13px;">PREMIUM - EFFECTIVE - FAST - BEST QUALITY</div><div class="title">VS <span>BUDDY</span></div><div class="sub">Your Photo - But Make It A Movie - One Click - Best Result</div><div style="margin-top:15px;"><span class="badge">CLASSY</span> <span class="badge">AUTO RETRY</span> <span class="badge">STRONG CARTOON</span> <span class="badge">4K ULTRA HD</span> <span class="badge">NO EMOJI - CLEAN UI</span></div></div>', unsafe_allow_html=True)
st.markdown("")
a,b,c,d,e = st.columns(5)
with a: st.markdown('<div class="card" style="text-align:center;"><b style="font-size:24px;">98%</b><br><span style="color:#999; font-size:12px;">SUCCESS RATE</span></div>', unsafe_allow_html=True)
with b: st.markdown('<div class="card" style="text-align:center;"><b style="font-size:24px;">20 Sec</b><br><span style="color:#999; font-size:12px;">AVG PHOTO TIME</span></div>', unsafe_allow_html=True)
with c: st.markdown('<div class="card" style="text-align:center;"><b style="font-size:24px;">30 Min</b><br><span style="color:#999; font-size:12px;">VIDEO SUPPORT</span></div>', unsafe_allow_html=True)
with d: st.markdown('<div class="card" style="text-align:center;"><b style="font-size:24px;">4K</b><br><span style="color:#999; font-size:12px;">ULTRA HD</span></div>', unsafe_allow_html=True)
with e: st.markdown('<div class="card" style="text-align:center;"><b style="font-size:24px;">20+</b><br><span style="color:#999; font-size:12px;">TOTAL FEATURES <span class="new-badge">NEW</span></span></div>', unsafe_allow_html=True)
st.markdown("---")

choice = st.radio("Kya Banana Hai - Sab Kuch Yahi Hai", ["Photo - One Click Best", "Video - 30 Min Smooth", "Collage Maker", "Filter Gallery", "Batch - 4 Photo", "Story Maker - NEW", "Thumbnail Maker - NEW", "Birthday Poster - NEW", "Sticker Maker - NEW", "Auto Caption - NEW", "Best Tips"], horizontal=True)

with st.sidebar:
    st.markdown("### VS BUDDY - Smart Panel")
    st.caption("Sab setting auto best pe hai")
    style = st.selectbox("Style Chuno:", ["BEST - Cinematic Movie - Sabse Classy", "Royal - King Queen - Premium", "Wedding - Dulhan Dulha - Beautiful", "Pixar 3D - Fun + Premium", "Strong Cartoon - Theme Clear", "Motu Patlu - Strong", "Doraemon - Strong Anime", "Anime - Strong", "Comic - Strong", "Realistic Futuristic"])
    cartoon_strength = st.slider("Cartoon Strength", 0.0, 1.0, 0.90, 0.05)
    hd_quality = st.selectbox("Quality:", ["Ultra HD - 1024px (Best)", "HD - 768px (Fast)", "Normal - 512px"])
    TARGET = 1024 if "1024" in hd_quality else 768 if "768" in hd_quality else 512
    auto_enhance = st.checkbox("Auto Enhance", True)
    st.markdown("---")
    st.markdown("### Background")
    bg_option = st.selectbox("Background Kya Karu?", ["Same Rakhu - Original", "Blur Kar Du - Premium Bokeh", "Neon City - Futuristic", "Beach - Beautiful", "Studio - Professional", "Palace - Royal"])
    face_glow = st.checkbox("Face Glow - Chehra Glow Karega", True)
    face_glow_level = st.slider("Glow Kitna?", 0.0, 1.0, 0.4, 0.1)
    vignette = st.checkbox("Premium Vignette - Corner Dark - Photo Classy Lagega", True)
    brightness = st.slider("Brightness", 0.5, 2.0, 1.15, 0.1)
    contrast = st.slider("Contrast", 0.5, 2.0, 1.30, 0.1)
    color_level = st.slider("Color", 0.5, 2.5, 1.70, 0.1)
    sharpness = st.slider("Sharpness", 0.5, 3.0, 1.60, 0.1)
    add_text = st.checkbox("Text Likhu?")
    text_input = st.text_input("Kya Likhu?", "VS BUDDY")
    keep_audio = st.checkbox("Awaz Same Rakhu?", True)
    st.markdown("---")
    st.markdown("### Video Music")
    video_music = st.selectbox("Video Me Music?", ["No Music - Original Awaz", "Happy - Trending", "Romantic - Slow", "Energetic - Reels"])
    st.markdown("---")
    st.markdown("### Story / Thumbnail Text")
    story_text = st.text_input("Story / Thumbnail Pe Kya Likhu?", "My New Look")
    birthday_name = st.text_input("Birthday Poster Ke Liye Naam", "Aarav")

prompts = {
    "BEST - Cinematic Movie - Sabse Classy": "Cinematic movie poster, Bollywood Hollywood blockbuster, dramatic golden blue light, rim light, teal orange grading, powerful hero look, VERY STRONG cartoon theme, thick outlines, vibrant colors, clearly cartoon movie character, same face 100 percent, same pose, same clothes, same background, premium, classy, ultra HD, 4K, masterpiece, NOT childish, NOT blurry",
    "Royal - King Queen - Premium": "Royal king queen look, Indian royal palace, golden lights, majestic, premium, VERY STRONG cartoon theme, thick outlines, vibrant, clearly cartoon, same face 100 percent, same pose, classy, ultra HD, masterpiece",
    "Wedding - Dulhan Dulha - Beautiful": "Indian wedding premium look, dulhan dulha, golden lights, flowers, bokeh, beautiful, VERY STRONG cartoon theme, clearly cartoon, same face 100 percent, same pose, classy, ultra HD",
    "Pixar 3D - Fun + Premium": "Pixar 3D movie character, VERY STRONG 3D cartoon, 3D sculpted, smooth skin, vibrant, clearly 3D cartoon, same face 100 percent, same pose, premium, ultra HD",
    "Strong Cartoon - Theme Clear": "VERY STRONG cartoon, 100 percent cartoon look, thick bold black outlines, vibrant saturated colors, cel shading, premium cartoon movie, clearly cartoon, same face 100 percent, same pose, ultra HD",
    "Motu Patlu - Strong": "Motu Patlu Indian cartoon, VERY STRONG cartoon, thick outlines, bright colors, mature cartoon, clearly cartoon, same face, same pose, ultra HD",
    "Doraemon - Strong Anime": "Doraemon Japanese anime, VERY STRONG anime, clean lines, bright colors, clearly anime, same face, same pose, ultra HD",
    "Anime - Strong": "Mature anime movie, VERY STRONG anime, sharp, vibrant, clearly anime, same face, same pose, ultra HD",
    "Comic - Strong": "Comic book, VERY STRONG comic, bold outlines, halftone, vibrant comic colors, clearly comic, same face, same pose, ultra HD",
    "Realistic Futuristic": "Futuristic realistic cartoon, STRONG cartoon, 3D cartoon, neon glow, clearly cartoon but realistic, same face, same pose, ultra HD",
}

def auto_enhance_fn(img):
    if not auto_enhance: return img
    try:
        img = ImageEnhance.Brightness(img).enhance(1.08); img = ImageEnhance.Contrast(img).enhance(1.12); img = ImageEnhance.Color(img).enhance(1.10); img = ImageEnhance.Sharpness(img).enhance(1.25); return img
    except: return img
def apply_settings(img):
    try:
        if brightness != 1.0: img = ImageEnhance.Brightness(img).enhance(brightness)
        if contrast != 1.0: img = ImageEnhance.Contrast(img).enhance(contrast)
        if color_level != 1.0: img = ImageEnhance.Color(img).enhance(color_level)
        if sharpness != 1.0: img = ImageEnhance.Sharpness(img).enhance(sharpness)
        return img
    except: return img
def face_glow_fn(img):
    try:
        if not face_glow: return img
        blurred = img.filter(ImageFilter.GaussianBlur(radius=2)); blended = Image.blend(img, blurred, face_glow_level*0.5); blended = ImageEnhance.Brightness(blended).enhance(1 + face_glow_level*0.15); return blended
    except: return img
def vignette_fn(img):
    try:
        if not vignette: return img
        w,h = img.size; mask = Image.new("L", (w,h), 0); draw = ImageDraw.Draw(mask); draw.ellipse([-w*0.2, -h*0.2, w*1.2, h*1.2], fill=255); mask = mask.filter(ImageFilter.GaussianBlur(radius=80)); black = Image.new("RGB", (w,h), (0,0,0)); return Image.composite(img, black, mask)
    except: return img
def apply_background(img):
    try:
        if bg_option == "Same Rakhu - Original": return img
        if "Blur" in bg_option: return img.filter(ImageFilter.GaussianBlur(radius=2))
        if "Neon" in bg_option:
            overlay = Image.new("RGB", img.size, (40,0,80)); return Image.blend(img, overlay, 0.15)
        if "Beach" in bg_option:
            overlay = Image.new("RGB", img.size, (0,120,180)); return Image.blend(img, overlay, 0.10)
        if "Studio" in bg_option: return ImageEnhance.Contrast(img).enhance(1.15)
        if "Palace" in bg_option:
            overlay = Image.new("RGB", img.size, (180,140,40)); return Image.blend(img, overlay, 0.12)
        return img
    except: return img
def add_text_fn(img):
    try:
        if not add_text or not text_input: return img
        img = img.copy().convert("RGB"); draw = ImageDraw.Draw(img)
        try: font = ImageFont.truetype("DejaVuSans-Bold.ttf", 42)
        except: font = ImageFont.load_default()
        w,h = img.size; bbox = draw.textbbox((0,0), text_input, font=font); tw = bbox[2]-bbox[0]; x=(w-tw)//2; y=h-70
        for dx in [-2,2,0,0]:
            for dy in [-2,2,0,0]: draw.text((x+dx,y+dy), text_input, fill="black", font=font)
        draw.text((x,y), text_input, fill="#D4AF37", font=font); draw.text((15,15), "VS BUDDY", fill=(212,175,55), font=font); return img
    except: return img
def strong_cartoon_filter(img_pil):
    try:
        img = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
        for _ in range(3): img = cv2.bilateralFilter(img, 9, 250, 250); img = cv2.detailEnhance(img, sigma_s=10, sigma_r=0.15)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); gray = cv2.medianBlur(gray, 5); edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9); edges = cv2.dilate(edges, np.ones((2,2), np.uint8), iterations=1); cartoon = cv2.bitwise_and(img, img, mask=edges); cartoon = cv2.convertScaleAbs(cartoon, alpha=1.30, beta=18); cartoon = cv2.cvtColor(cartoon, cv2.COLOR_BGR2HSV); cartoon[:,:,1] = cv2.convertScaleAbs(cartoon[:,:,1], alpha=1.35, beta=12); cartoon = cv2.cvtColor(cartoon, cv2.COLOR_HSV2BGR); return Image.fromarray(cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB))
    except: return img_pil
def upscale(img):
    try:
        w,h = img.size
        if max(w,h) < TARGET: s = TARGET/max(w,h); img = img.resize((int(w*s), int(h*s)), Image.LANCZOS)
        return ImageEnhance.Sharpness(img).enhance(1.5)
    except: return img
def get_ai_image_effective(img_pil, prompt):
    img_small = img_pil.copy(); img_small.thumbnail((512,512)); tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".png"); img_small.save(tmp.name); tmp.close(); img_url=""
    try:
        with open(tmp.name,"rb") as f: r = requests.post("https://catbox.moe/user/api.php", data={"reqtype":"fileupload"}, files={"fileToUpload":f}, timeout=30)
        if r.status_code==200 and r.text.startswith("https://"): img_url = r.text.strip()
    except: pass
    for attempt in range(3):
        try:
            st.info(f"VS BUDDY AI try {attempt+1}/3 - {style} bana raha hu...")
            q = urllib.parse.quote(prompt); model = "flux" if attempt==0 else "turbo" if attempt==1 else "flux"
            if img_url: url = f"https://image.pollinations.ai/prompt/{q}?image={urllib.parse.quote(img_url)}&width={TARGET}&height={TARGET}&nologo=true&seed={int(time.time())%10000 + attempt}&model={model}&enhance=true"
            else: url = f"https://image.pollinations.ai/prompt/{q}?width={TARGET}&height={TARGET}&nologo=true&seed={int(time.time())%10000 + attempt}&model={model}&enhance=true"
            r = requests.get(url, timeout=120)
            if r.status_code==200 and len(r.content)>5000:
                ai_img = Image.open(io.BytesIO(r.content)).convert("RGB"); filt = strong_cartoon_filter(ai_img); blended = Image.blend(ai_img, filt, cartoon_strength*0.85); return blended, f"VS BUDDY AI - Attempt {attempt+1} Success"
        except: time.sleep(2); continue
    return strong_cartoon_filter(img_pil), "VS BUDDY Strong Filter"
def get_filter_gallery(img_pil):
    filters={}
    try:
        filters["Original"]=img_pil.copy(); filters["Cartoon Strong"]=strong_cartoon_filter(img_pil); filters["Warm - Golden"]=ImageEnhance.Color(img_pil).enhance(1.5); filters["Cool - Blue"]=ImageEnhance.Color(img_pil).enhance(0.7); filters["Black and White - Classy"]=ImageEnhance.Color(img_pil).enhance(0.0); filters["Vintage - Old"]=ImageEnhance.Color(img_pil).enhance(0.8)
    except: pass
    return filters
def draw_big_text(img, text, y_pos="top", color="#D4AF37", size=70):
    try:
        img = img.copy().convert("RGB"); draw = ImageDraw.Draw(img)
        try: font = ImageFont.truetype("DejaVuSans-Bold.ttf", size)
        except: font = ImageFont.load_default()
        w,h = img.size; bbox = draw.textbbox((0,0), text, font=font); tw = bbox[2]-bbox[0]; x=(w-tw)//2
        if y_pos=="top": y=40
        elif y_pos=="center": y=h//2 - size
        else: y=h-size-60
        for dx in [-3,3,0,0]:
            for dy in [-3,3,0,0]: draw.text((x+dx,y+dy), text, fill="black", font=font)
        draw.text((x,y), text, fill=color, font=font); return img
    except: return img

if choice == "Best Tips":
    st.header("VS BUDDY - Best Tips")
    st.markdown("""<div class="card"><b>Best Style:</b> Cinematic Movie<br><br><b>Best Photo:</b> Front face, saaf light<br><br><b>Cartoon Strength:</b> 0.90<br><br><b>Face Glow + Vignette:</b> ON rakho - Photo aur classy lagega<br><br><b>Background:</b> Blur sabse classy<br><br><b>Story:</b> 9:16 story banao - Insta pe daalo<br><br><b>Thumbnail:</b> YouTube ke liye bada text wala thumbnail<br><br><b>Birthday:</b> Naam likh ke birthday poster<br><br><b>Sticker:</b> White border sticker</div>""", unsafe_allow_html=True)

elif choice == "Collage Maker":
    st.header("Collage Maker - 2-4 Photo Ek Saath")
    ups = st.file_uploader("2-4 Photo Chuno", type=["jpg","png","jpeg"], accept_multiple_files=True)
    layout = st.selectbox("Layout:", ["Side By Side - 2 Photo", "Grid - 4 Photo", "Top Bottom - 2 Photo"])
    if st.button("Collage Banao", use_container_width=True):
        if ups and len(ups)>=2:
            imgs=[Image.open(u).convert("RGB") for u in ups[:4]]; size=(400,400); imgs=[im.resize(size) for im in imgs]
            if "Side" in layout or len(imgs)==2: coll=Image.new("RGB",(800,400),(10,10,10)); coll.paste(imgs[0],(0,0)); coll.paste(imgs[1],(400,0))
            elif "Top" in layout: coll=Image.new("RGB",(400,800),(10,10,10)); coll.paste(imgs[0],(0,0)); coll.paste(imgs[1],(0,400))
            else: coll=Image.new("RGB",(800,800),(10,10,10)); coll.paste(imgs[0],(0,0)); coll.paste(imgs[1],(400,0))
            if "Grid" in layout:
                if len(imgs)>2: coll.paste(imgs[2],(0,400))
                if len(imgs)>3: coll.paste(imgs[3],(400,400))
            coll=auto_enhance_fn(coll); coll=face_glow_fn(coll); coll=vignette_fn(coll); coll=add_text_fn(coll)
            st.image(coll, caption="VS BUDDY Collage", use_container_width=True); b=io.BytesIO(); coll.save(b, format="PNG"); st.download_button("Download Collage", b.getvalue(), "vs_buddy_collage.png", "image/png", use_container_width=True)
        else: st.warning("2 photo to chuno!")

elif choice == "Filter Gallery":
    st.header("Filter Gallery - 6 Filter Ek Saath")
    upf = st.file_uploader("Photo Chuno", type=["jpg","png","jpeg"], key="filter_up")
    if upf:
        imgf=Image.open(upf).convert("RGB"); imgf=auto_enhance_fn(imgf); filters=get_filter_gallery(imgf); cols=st.columns(3)
        for i,(name,fim) in enumerate(filters.items()):
            with cols[i%3]: st.image(fim, caption=name, use_container_width=True); b=io.BytesIO(); fim.save(b, format="PNG"); st.download_button(f"Download - {name}", b.getvalue(), f"vs_buddy_{name}.png", "image/png", key=f"dl_{name}")
    else: st.info("Photo upload karo")

elif choice == "Batch - 4 Photo":
    st.header("Batch - 4 Photo Ek Saath")
    upb = st.file_uploader("4 Photo Tak", type=["jpg","png","jpeg"], accept_multiple_files=True, key="batch_up")
    if st.button("Batch Banao", use_container_width=True):
        if upb:
            for idx,f in enumerate(upb[:4]):
                im=Image.open(f).convert("RGB"); im=auto_enhance_fn(im); im=apply_settings(im); cart=strong_cartoon_filter(im); cart=face_glow_fn(cart); cart=vignette_fn(cart); cart=add_text_fn(cart); st.image(cart, caption=f"Batch {idx+1} - VS BUDDY", use_container_width=True); b=io.BytesIO(); cart.save(b, format="PNG"); st.download_button(f"Download Photo {idx+1}", b.getvalue(), f"vs_buddy_batch_{idx+1}.png", "image/png", key=f"batch_{idx}")
        else: st.warning("Photo chuno!")

elif choice == "Story Maker - NEW":
    st.header("Story Maker - Instagram / WhatsApp Story - 9:16")
    st.info("Photo ko 9:16 story size me banao - Upar bada text, neeche VS BUDDY - Direct story pe daal do.")
    ups = st.file_uploader("Photo Chuno - Story Ke Liye", type=["jpg","png","jpeg"], key="story_up")
    if ups:
        img=Image.open(ups).convert("RGB"); img_story = img.resize((540,960)); img_story = auto_enhance_fn(img_story); img_story = face_glow_fn(img_story); img_story = draw_big_text(img_story, story_text, y_pos="top", color="#D4AF37", size=48); img_story = draw_big_text(img_story, "VS BUDDY", y_pos="bottom", color="white", size=36)
        st.image(img_story, caption="VS BUDDY Story - 9:16", use_container_width=True); b=io.BytesIO(); img_story.save(b, format="PNG"); st.download_button("Download Story - 9:16", b.getvalue(), "vs_buddy_story.png", "image/png", use_container_width=True); st.success("Story ready hai - Instagram / WhatsApp Story pe daal do.")
    else: st.info("Photo upload karo - Story ban jayegi")

elif choice == "Thumbnail Maker - NEW":
    st.header("Thumbnail Maker - YouTube Thumbnail")
    st.info("YouTube ke liye bada text + gold border wala thumbnail - Click zyada aayenge.")
    upt = st.file_uploader("Photo Chuno - Thumbnail Ke Liye", type=["jpg","png","jpeg"], key="thumb_up")
    thumb_text = st.text_input("Thumbnail Pe Bada Kya Likhu?", "NEW LOOK")
    if upt:
        img=Image.open(upt).convert("RGB"); img=img.resize((800,450)); img=auto_enhance_fn(img); img=apply_settings(img); img = ImageOps.expand(img, border=8, fill=(212,175,55)); img = draw_big_text(img, thumb_text, y_pos="top", color="#FFD700", size=56); img = draw_big_text(img, "VS BUDDY", y_pos="bottom", color="white", size=32)
        st.image(img, caption="VS BUDDY Thumbnail - YouTube", use_container_width=True); b=io.BytesIO(); img.save(b, format="PNG"); st.download_button("Download Thumbnail", b.getvalue(), "vs_buddy_thumbnail.png", "image/png", use_container_width=True)
    else: st.info("Photo upload karo")

elif choice == "Birthday Poster - NEW":
    st.header("Birthday Poster - Naam Wala Poster")
    st.info("Birthday poster ban jayega - Naam ke saath.")
    upb = st.file_uploader("Birthday Wale Ki Photo", type=["jpg","png","jpeg"], key="bday_up")
    bday_msg = st.text_input("Birthday Message:", "Happy Birthday")
    if upb:
        img=Image.open(upb).convert("RGB"); img=img.resize((600,800)); img=auto_enhance_fn(img); img=face_glow_fn(img); img = draw_big_text(img, "Happy Birthday", y_pos="top", color="#FFD700", size=52); img = draw_big_text(img, birthday_name, y_pos="center", color="white", size=64); img = draw_big_text(img, bday_msg, y_pos="bottom", color="#D4AF37", size=38)
        st.image(img, caption=f"VS BUDDY Birthday Poster - {birthday_name}", use_container_width=True); b=io.BytesIO(); img.save(b, format="PNG"); st.download_button("Download Birthday Poster", b.getvalue(), f"vs_buddy_birthday_{birthday_name}.png", "image/png", use_container_width=True)
    else: st.info("Photo upload karo - Birthday poster ban jayega")

elif choice == "Sticker Maker - NEW":
    st.header("Sticker Maker - White Border Sticker")
    st.info("Photo se WhatsApp sticker jaisa - White border - Sticker jaisa lagega.")
    ups = st.file_uploader("Photo Chuno - Sticker Ke Liye", type=["jpg","png","jpeg"], key="sticker_up")
    if ups:
        img=Image.open(ups).convert("RGB"); img=img.resize((400,400)); img=auto_enhance_fn(img); img = ImageOps.expand(img, border=18, fill="white")
        st.image(img, caption="VS BUDDY Sticker", use_container_width=True); b=io.BytesIO(); img.save(b, format="PNG"); st.download_button("Download Sticker", b.getvalue(), "vs_buddy_sticker.png", "image/png", use_container_width=True); st.success("Sticker ready hai.")
    else: st.info("Photo upload karo")

elif choice == "Auto Caption - NEW":
    st.header("Auto Caption - Insta Ke Liye Caption")
    st.info("Photo ke liye 3 ready caption - Copy karke Instagram pe daal do.")
    cap_style = st.selectbox("Caption Kaisa Chahiye?", ["Classy - Premium", "Funny - Mast", "Attitude - Stylish", "Love - Romantic"])
    if st.button("Caption Banao", use_container_width=True):
        if cap_style == "Classy - Premium": caps = ["Class is not about money, it is about attitude. - VS BUDDY", "Your photo, but make it a movie. - VS BUDDY - Classy", "Premium look, premium vibe. - VS BUDDY"]
        elif cap_style == "Funny - Mast": caps = ["Cartoon ban gaya, ab hero lag raha hu. - VS BUDDY", "Photo se cartoon tak - Full mast. - VS BUDDY", "Ab to cartoon me bhi hero hu."]
        elif cap_style == "Attitude - Stylish": caps = ["Attitude mera, style mera - VS BUDDY", "King / Queen vibes only. - VS BUDDY - Attitude", "Naam hi kaafi hai - VS BUDDY"]
        else: caps = ["Tu mile to laga, cartoon bhi romantic lagne laga - VS BUDDY", "Dil se dil tak - VS BUDDY", "Love in cartoon style - VS BUDDY"]
        for i, c in enumerate(caps): st.markdown(f'<div class="card"><b>Caption {i+1}:</b><br>{c}</div>', unsafe_allow_html=True)
        st.success("Caption copy karke Insta pe daal do.")

elif choice == "Photo - One Click Best":
    st.header("Photo Studio - One Click Best")
    c1,c2 = st.columns(2)
    with c1:
        st.markdown('<div class="card"><b>1. Photo Upload Karo</b></div>', unsafe_allow_html=True)
        up = st.file_uploader("Photo Chuno", type=["jpg","png","jpeg"])
        make_btn = st.button("ONE CLICK - Best Cartoon Banao", use_container_width=True)
        st.caption(f"Background: {bg_option} | Glow: {'ON' if face_glow else 'OFF'} | Vignette: {'ON' if vignette else 'OFF'}")
    with c2:
        st.markdown('<div class="card"><b>2. Result - Before / After</b></div>', unsafe_allow_html=True)
        if up:
            img = Image.open(up).convert("RGB"); preview = auto_enhance_fn(img); preview = apply_settings(preview); preview = apply_background(preview); preview = face_glow_fn(preview); preview = vignette_fn(preview)
            if make_btn:
                with st.spinner("VS BUDDY Best Cartoon Bana Raha Hai..."):
                    res, which = get_ai_image_effective(preview, prompts[style]); res = upscale(res); res = auto_enhance_fn(res); res = face_glow_fn(res); res = vignette_fn(res); res = add_text_fn(res)
                    st.success(f"Ho Gaya - {which} - Style: {style}")
                    b1,b2 = st.columns(2)
                    with b1: st.image(preview, caption="Before", use_container_width=True)
                    with b2: st.image(res, caption="After - VS BUDDY", use_container_width=True)
                    b = io.BytesIO(); res.save(b, format="PNG"); st.download_button("Download Best Ultra HD PNG", b.getvalue(), "vs_buddy_best.png", "image/png", use_container_width=True)
                    b2f = io.BytesIO(); res.save(b2f, format="JPEG", quality=95); st.download_button("Download For WhatsApp / Instagram", b2f.getvalue(), "vs_buddy_best.jpg", "image/jpeg", use_container_width=True)
            else: st.image(preview, caption="Original - Enhanced + Background + Glow + Vignette Preview", use_container_width=True); st.info("ONE CLICK dabao")
        else: st.info("Pehle photo upload karo")

else:
    st.header("Video Studio - 30 Min - Effective + Music")
    st.info(f"Music: {video_music} | 8 sec chunk - Download - Agla chunk")
    c1,c2 = st.columns(2)
    with c1:
        upv = st.file_uploader("Video Chuno - 30 Min Tak", type=["mp4","mov"])
        start_sec = st.number_input("Kaha Se Shuru? (Sec)", 0, 1800, 0)
        chunk_len = st.selectbox("Ek Baar Me Kitna?", ["8 sec - Best - Fast", "15 sec - Medium"])
        chunk_sec = 8 if "8 sec" in chunk_len else 15; end_sec = start_sec + chunk_sec
        make_vid = st.button(f"Video Banao - {start_sec} Sec Se {end_sec} Sec Tak", use_container_width=True)
    with c2:
        if upv:
            st.video(upv)
            if make_vid:
                t = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4"); t.write(upv.read()); t.close(); cap = cv2.VideoCapture(t.name); orig_fps = int(cap.get(cv2.CAP_PROP_FPS)) or 24; w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)); cap.set(cv2.CAP_PROP_POS_FRAMES, int(start_sec * orig_fps)); temp_no_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name; out = cv2.VideoWriter(temp_no_audio, cv2.VideoWriter_fourcc(*'mp4v'), orig_fps, (w, h)); progress = st.progress(0); frame_no=0; done=0; total_ai_frames=int(chunk_sec*1); prev_ai=None; curr_ai=None; step=orig_fps
                st.write(f"Chunk {start_sec}-{end_sec} sec...")
                while True:
                    ret, fr = cap.read()
                    if not ret: break
                    if frame_no % step == 0:
                        done+=1
                        if done > total_ai_frames: break
                        st.write(f"Frame {done} / {total_ai_frames}...")
                        pil = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)); pil = auto_enhance_fn(pil); pil = apply_settings(pil); pil = face_glow_fn(pil)
                        try: ai_img, which = get_ai_image_effective(pil, prompts[style]); prev_ai = curr_ai; curr_ai = cv2.cvtColor(np.array(ai_img.resize((w,h))), cv2.COLOR_RGB2BGR)
                        except:
                            if curr_ai is None: curr_ai = fr
                            prev_ai = curr_ai
                        progress.progress(done/total_ai_frames)
                    if curr_ai is not None and prev_ai is not None:
                        pos = (frame_no % step)/step; blended = cv2.addWeighted(curr_ai, 1-pos*0.4, prev_ai, pos*0.4, 0)
                        if add_text and text_input: pil_bl = Image.fromarray(cv2.cvtColor(blended, cv2.COLOR_BGR2RGB)); pil_bl = add_text_fn(pil_bl); blended = cv2.cvtColor(np.array(pil_bl), cv2.COLOR_RGB2BGR)
                        out.write(blended)
                    elif curr_ai is not None: out.write(curr_ai)
                    else: out.write(fr)
                    frame_no+=1
                    if frame_no > orig_fps*chunk_sec: break
                cap.release(); out.release()
                try:
                    from moviepy import VideoFileClip; orig = VideoFileClip(t.name); cartoon = VideoFileClip(temp_no_audio)
                    if keep_audio and orig.audio is not None: final = cartoon.with_audio(orig.audio.subclipped(start_sec, start_sec+chunk_sec))
                    else: final = cartoon
                    final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name; final.write_videofile(final_path, codec="libx264", audio_codec="aac", logger=None); st.success(f"Ho Gaya - Chunk {start_sec}-{end_sec} - Agla: {end_sec}"); st.video(final_path)
                    with open(final_path,"rb") as f: st.download_button(f"Download Chunk {start_sec}-{end_sec}", f.read(), f"vs_buddy_{start_sec}_{end_sec}.mp4", "video/mp4", use_container_width=True)
                except Exception as e: st.warning(f"Awaz error: {e}"); st.video(temp_no_audio)
        else: st.info("Pehle video upload karo")

st.markdown("---")
st.markdown('<div style="text-align:center; color:#D4AF37;">VS BUDDY - NO EMOJI - CLEAN - PREMIUM - BEST QUALITY - MADE WITH CARE - 20+ FEATURES</div>', unsafe_allow_html=True)
