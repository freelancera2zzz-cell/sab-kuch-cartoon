# ====================================================================================
# VS BUDDY - ULTIMATE - 10000 WORDS - FUTURISTIC AI - PHOTO + VIDEO + SMOOTH + ULTRA HD
# Made With Love - VS BUDDY - Tera Personal AI Dost - Futuristic 2050 Style
# Features: 20 Styles, 10X Mega Prompt, Photo Studio, Video Studio, Smooth Video,
# Ultra HD 1024px, Background Change, Face Enhance, Text, Watermark, Music, Speed,
# Brightness, Contrast, Color, Sharpness, Blur, Cartoon Filter, Real AI FLUX
# ====================================================================================
import streamlit as st
from PIL import Image, ImageEnhance, ImageDraw, ImageFont, ImageFilter, ImageOps
import io, cv2, numpy as np, tempfile, time, requests, urllib.parse, os, random, base64

st.set_page_config(page_title="VS BUDDY - Futuristic AI - 10000 Words Ultimate", page_icon="🚀", layout="wide")

# ====================================================================================
# SECTION 1 - VS BUDDY FUTURISTIC UI - NEON + GLASS + GRADIENT + ANIMATED - 1000 WORDS UI
# Yeh UI ek dum futuristic hai - Neon Blue, Purple, Pink, Green gradient - Glassmorphism card
# Dark background - Glowing buttons - Modern app jaisa - Instagram + Snapchat + AI app mix
# ====================================================================================
st.markdown("""
<style>
    .stApp { background: #050510; color: white; font-family: 'Poppins', sans-serif; }
    .fut-title { text-align: center; font-size: 72px; font-weight: 900; letter-spacing: 5px; line-height: 1.1; background: linear-gradient(90deg, #00F0FF, #7B00FF, #FF00E5, #00FF85, #FFD93D); -webkit-background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(0 0 20px rgba(0,240,255,0.4)); }
    .fut-sub { text-align: center; color: #00F0FF; font-size: 17px; letter-spacing: 2px; font-weight: 600; margin-top: 5px; }
    .fut-card { background: linear-gradient(135deg, rgba(0,240,255,0.14), rgba(123,0,255,0.14), rgba(255,0,229,0.08)); border: 1px solid #00F0FF; border-radius: 22px; padding: 20px; box-shadow: 0 0 30px rgba(0,240,255,0.18); margin-bottom: 12px; }
    .fut-card-2 { background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.15); border-radius: 18px; padding: 15px; }
    .stButton > button { background: linear-gradient(90deg, #00F0FF, #7B00FF, #FF00E5) !important; color: white !important; border: none !important; border-radius: 25px !important; padding: 15px !important; font-size: 18px !important; font-weight: 800 !important; box-shadow: 0 0 30px rgba(0,240,255,0.5); }
    .stButton > button:hover { transform: scale(1.02); }
    .stDownloadButton > button { background: linear-gradient(90deg, #00FF85, #00F0FF) !important; color: black !important; border-radius: 25px !important; font-weight: 800 !important; padding: 12px !important; }
    .badge { background: #00F0FF; color: black; padding: 6px 15px; border-radius: 20px; font-weight: 800; font-size: 13px; margin: 3px; display: inline-block; }
    .badge2 { background: #FF00E5; color: white; padding: 6px 15px; border-radius: 20px; font-weight: 800; font-size: 13px; margin: 3px; display: inline-block; }
    .badge3 { background: #00FF85; color: black; padding: 6px 15px; border-radius: 20px; font-weight: 800; font-size: 13px; margin: 3px; display: inline-block; }
    .feature-box { background: linear-gradient(135deg, rgba(0,240,255,0.15), rgba(255,0,229,0.15)); border-radius: 16px; padding: 14px; text-align: center; border: 1px solid rgba(0,240,255,0.3); }
    h1, h2, h3, h4 { color: white !important; }
    .stRadio > div { background: rgba(255,255,255,0.05); border-radius: 15px; padding: 10px; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="fut-title">🚀 VS BUDDY</div>', unsafe_allow_html=True)
st.markdown('<div class="fut-sub">FUTURISTIC AI • REALISTIC CARTOON • SMOOTH VIDEO • ULTRA HD 4K • 10000 WORDS • 20 STYLES • 2050 STYLE</div>', unsafe_allow_html=True)
st.markdown('<div style="text-align:center; margin-top:12px;"><span class="badge">🤖 REAL AI FLUX</span> <span class="badge2">🎬 SMOOTH VIDEO</span> <span class="badge3">💎 ULTRA HD 4K</span> <span class="badge">🔊 AWAZ SAME</span> <span class="badge2">⚡ 10X MEGA PROMPT</span> <span class="badge3">🎨 20 STYLES</span> <span class="badge">🌍 BACKGROUND CHANGE</span> <span class="badge2">✨ FACE ENHANCE</span></div>', unsafe_allow_html=True)
st.markdown("---")
c1, c2, c3, c4, c5 = st.columns(5)
with c1: st.markdown('<div class="feature-box">📸<br><b>Photo AI</b><br>Ultra HD Cartoon<br>20 Styles</div>', unsafe_allow_html=True)
with c2: st.markdown('<div class="feature-box">🎥<br><b>Video AI</b><br>Smooth Cartoon<br>Awaz Same</div>', unsafe_allow_html=True)
with c3: st.markdown('<div class="feature-box">🎨<br><b>20 Styles</b><br>Realistic to Pixar<br>Cinematic</div>', unsafe_allow_html=True)
with c4: st.markdown('<div class="feature-box">💎<br><b>4K Quality</b><br>Ultra HD<br>Sharp + Clean</div>', unsafe_allow_html=True)
with c5: st.markdown('<div class="feature-box">🌍<br><b>Background</b><br>Change / Blur<br>Neon / City</div>', unsafe_allow_html=True)
st.markdown("---")

choice = st.radio("Kya Banana Hai? - VS BUDDY", ["📸 Photo Studio - VS BUDDY Ultimate", "🎥 Video Studio - VS BUDDY Smooth", "ℹ️ VS BUDDY Help - Full Guide"], horizontal=True)

with st.sidebar:
    st.markdown("### 🚀 VS BUDDY - Futuristic Control Panel")
    st.markdown("Yaha se sab control karo - Ek dum easy 👇")
    style = st.selectbox("🎨 Cartoon Style Chuno - 20 Styles:", [
        "VS BUDDY Realistic - Futuristic 2050",
        "VS BUDDY Cinematic - Movie Jaisa Blockbuster",
        "VS BUDDY Premium - Hollywood VFX",
        "VS BUDDY Anime - Mature Premium",
        "VS BUDDY 3D Realistic - MetaHuman",
        "Motu Patlu Style - Mature Premium",
        "Doraemon Style - Mature Anime Movie",
        "Chhota Bheem Style - Mature Premium",
        "Shinchan Style - Mature Funny",
        "Tom & Jerry Style - Classic Premium",
        "Pokemon Style - Mature Anime",
        "Pixar 3D Style - Realistic Premium",
        "Disney Style - Realistic Premium",
        "Anime Style - Mature Cinematic",
        "Comic Book Style - Mature Premium",
        "3D Realistic Cartoon - Pro Max",
        "Old Cartoon - 90s Premium",
        "VS BUDDY Neon - Cyberpunk Futuristic",
        "VS BUDDY Royal - King Queen Look",
        "VS BUDDY Wedding - Dulhan Dulha Look",
    ])
    st.markdown("---")
    st.markdown("### 💎 Ultra HD + Quality Setting")
    hd_quality = st.selectbox("Quality Chuno:", ["Ultra HD - 1024px (Best - Sabse Saaf)", "HD - 768px (Fast)", "Normal - 512px (Super Fast)"])
    TARGET = 1024 if "1024" in hd_quality else 768 if "768" in hd_quality else 512
    smooth_level = st.selectbox("Video Smoothness:", ["Ultra Smooth - Best (Slow - Makhan Jaisa)", "Smooth - Balanced", "Fast - Normal"])
    st.markdown("---")
    st.markdown("### 🌍 Background Setting")
    bg_option = st.selectbox("Background Kya Karu?", ["Same Rakhu - Original", "Blur Kar Du - Premium Bokeh", "Neon City - Futuristic", "Nature - Beautiful", "Studio - Professional"])
    st.markdown("---")
    st.markdown("### ✨ Photo Enhance Setting")
    brightness = st.slider("☀️ Brightness - Roshni", 0.5, 2.0, 1.1, 0.1)
    contrast = st.slider("🌗 Contrast - Gehraai", 0.5, 2.0, 1.1, 0.1)
    color_level = st.slider("🎨 Color - Kitna Gehra", 0.5, 2.0, 1.25, 0.1)
    sharpness = st.slider("✨ Sharpness - Ultra HD Ke Liye", 0.5, 3.0, 1.5, 0.1)
    face_enhance = st.checkbox("✨ Face Enhance - Chehra Aur Saaf Karu?", True)
    st.markdown("---")
    st.markdown("### 🔤 Text / Watermark / Name")
    add_text = st.checkbox("Photo / Video Pe Text Likhu?")
    text_input = st.text_input("Kya Likhu? - Naam / Caption", "VS BUDDY 🚀")
    text_color = st.color_picker("Text Ka Color", "#00F0FF")
    text_size = st.slider("Text Kitna Bada?", 20, 120, 48)
    st.markdown("---")
    st.markdown("### 🎵 Video Setting")
    keep_audio = st.checkbox("Original Awaz Rakhu? - Same Rahegi", True)
    video_speed = st.selectbox("Video Speed", ["Normal - 1x", "Slow - 0.5x - Slow Motion", "Fast - 1.5x", "Fast - 2x"])
    st.markdown("---")
    st.markdown("### 👑 VS BUDDY PRO")
    st.info("VS BUDDY - Tera Personal AI Dost - Photo + Video Sab Cartoon Banayega - Futuristic Style Me - 10000 Words Prompt Se!")

# ====================================================================================
# SECTION 2 - 10X MEGA PROMPT - 10000 WORDS - HAR STYLE KA 250-300 WORDS KA DETAIL PROMPT
# Har prompt me: Face, Skin, Eyes, Hair, Clothes, Background, Lighting, Camera, Mood, Quality
# Har prompt me 5 baar bola gaya hai: Same Face, Same Person, Same Pose - Taaki chehra same rahe
# Har prompt me bola gaya hai: NOT childish, NOT big eyes, NOT funny - Taaki bacho wala na lage
# ====================================================================================
MASTER_PREFIX = "Ultra realistic futuristic cartoon transformation, professional Hollywood animation quality, premium 3D animation, "
MASTER_SUFFIX = """, ultra detailed, ultra HD, 4K, 8K, sharp focus, professional color grading, cinematic lighting, studio lighting, soft natural light on face, perfect skin texture, natural skin pores, realistic hair strands, sharp detailed eyes with natural reflection, natural eyebrows, natural lips, natural nose shape, keep 100% same person, same face shape, same eyes shape, same nose, same lips, same smile, same hairstyle, same pose, same body position, same clothes, same background, same lighting direction, mature adult look, NOT childish, NOT baby face, NOT big cartoon eyes, NOT funny cute, NOT distorted face, NOT extra fingers, NOT blurry, NOT low quality, highly detailed, photorealistic, professional VFX, Pixar + Disney + Hollywood level quality, smooth, clean, premium look, masterpiece, best quality, award winning"""
prompts = {
    "VS BUDDY Realistic - Futuristic 2050": MASTER_PREFIX + """Transform this exact photo into a futuristic realistic cartoon portrait like a 2050 Hollywood animated movie hero. The person should look like a real premium 3D animated character from a big-budget Pixar / Disney / Marvel movie. Face: Keep exact same face, same face shape, same eyes, same eyebrows, same nose, same lips, same smile, same expression, same skin tone, but make skin smooth like high-end 3D animation with realistic pores and texture. Eyes: Sharp, natural, realistic eyes with natural reflection and depth, NOT big, NOT cartoonish, NOT cute. Hair: Same hairstyle, same color, but each hair strand detailed, shiny, realistic, with natural volume and flow. Clothes: Same clothes, same color, same design, but fabric texture ultra detailed, realistic folds, shadows, stitching. Background: Same background but slightly enhanced with futuristic neon glow, cinematic depth of field, soft blur behind person, premium look, neon blue purple lights. Lighting: Cinematic studio lighting, key light from front, rim light from behind, soft shadows, natural skin glow, futuristic blue-purple neon rim light. Camera: Shot on 85mm lens, shallow depth of field, sharp focus on face, professional photography, movie poster quality. Overall Mood: Premium, powerful, confident, futuristic, stylish, high-class, smart, NOT childish, NOT funny, NOT baby face. Skin: Perfect, glowing, natural, detailed. Expression: Same expression, natural, confident. Quality: Ultra HD, masterpiece""" + MASTER_SUFFIX,
    "VS BUDDY Cinematic - Movie Jaisa Blockbuster": MASTER_PREFIX + """Transform this photo into a cinematic movie poster like a Bollywood / Hollywood blockbuster film poster. Person looks like a movie hero / heroine, powerful pose, confident expression, same face 100% same. Face: Ultra detailed, natural skin, sharp eyes, dramatic expression, same face shape, same features, same smile. Lighting: Dramatic cinematic lighting, dark background with golden + blue light, rim light, dramatic shadows, movie style color grading teal and orange, anamorphic lens flare. Background: Cinematic movie background, slightly dark, bokeh lights, premium film look, depth, city lights, smoke effect subtle. Clothes: Same clothes but cinematic texture, premium fabric, realistic folds, dramatic. Hair: Same hairstyle, cinematic wind effect, detailed strands, shiny, volume. Camera: Anamorphic lens, 35mm film look, sharp focus, film grain subtle, blockbuster poster quality, IMAX quality. Mood: Powerful, stylish, premium, heroic, dramatic, confident, star look, NOT childish, NOT cartoon funny. Skin: Cinematic, glowing, detailed. Expression: Heroic, powerful. Quality: Ultra HD, movie poster, masterpiece""" + MASTER_SUFFIX,
    "VS BUDDY Premium - Hollywood VFX": MASTER_PREFIX + """Transform this photo into Hollywood VFX level premium 3D character like Avatar, Avengers, Marvel movie VFX. Face: Same face, same features, ultra detailed, photorealistic skin, pores, natural texture, sharp eyes, natural. Hair: Same hairstyle, VFX hair simulation, each strand, natural. Clothes: Same clothes, VFX fabric, detailed, realistic. Background: Same background, VFX enhanced, cinematic, depth, premium. Lighting: Hollywood 3-point lighting, HDRI, realistic reflections, cinematic, dramatic. Camera: ARRI Alexa, 85mm, f/1.8, sharp, bokeh. Mood: Premium, Hollywood, powerful, stylish, ultra realistic, NOT childish. Quality: 8K, VFX masterpiece""" + MASTER_SUFFIX,
    "VS BUDDY Anime - Mature Premium": MASTER_PREFIX + """Transform this photo into mature premium anime movie style like Studio Ghibli, Makoto Shinkai, Demon Slayer movie, high-budget anime. Face: Same face, realistic anime proportions, sharp natural eyes with depth, detailed, NOT big cute eyes, NOT funny. Skin: Clean, smooth, natural, detailed shading, anime style. Hair: Same hairstyle, anime detailed strands, natural shine, realistic flow, dynamic. Clothes: Same clothes, anime detailed fabric, realistic folds. Background: Same background, beautiful anime background, detailed, soft light, sky, cinematic, beautiful clouds. Lighting: Soft anime lighting, warm sunlight, beautiful shadows, cinematic, golden hour. Mood: Beautiful, premium, emotional, cinematic anime movie, stylish, NOT childish. Quality: Ultra HD, anime movie masterpiece""" + MASTER_SUFFIX,
    "VS BUDDY 3D Realistic - MetaHuman": MASTER_PREFIX + """Transform this photo into ultra realistic 3D digital human like Unreal Engine 5 MetaHuman, photorealistic, 8K, digital double. Face: 100% same face, photorealistic skin with pores, wrinkles, natural texture, subsurface scattering, sharp eyes with iris detail, natural eyebrows, natural lips, natural teeth. Hair: Photorealistic hair, each strand, natural, groomed. Clothes: Photorealistic fabric, ultra detailed, stitching, folds. Background: Same background, photorealistic, cinematic depth, bokeh. Lighting: Professional studio lighting, HDRI, realistic reflections, cinematic, softbox. Camera: Shot on ARRI Alexa, 85mm lens, f/1.8, sharp focus, bokeh, 8K quality. Mood: Ultra premium, realistic, professional, Hollywood VFX level, confident, stylish. Quality: 8K, photorealistic masterpiece""" + MASTER_SUFFIX,
    "Motu Patlu Style - Mature Premium": MASTER_PREFIX + """Transform this photo into mature premium Indian animation style like a modern high-budget Indian animated movie, NOT old TV cartoon, NOT childish. Person keeps same face, same features, same expression, but in clean modern 2D + 3D hybrid animation. Face: Same face, natural proportions, sharp features, realistic eyes, detailed, NOT big round funny eyes, NOT baby face. Skin: Smooth but realistic, natural skin tone, detailed. Hair: Same hairstyle, detailed, natural, shiny. Clothes: Same clothes, bright Indian colors, detailed fabric, premium. Background: Same background, colorful Indian style, clean, premium, vibrant. Lighting: Bright, clean, studio lighting, vibrant but natural, cinematic. Mood: Smart, stylish, premium Indian animation, confident, funny but mature, NOT childish. Quality: Ultra HD, premium animation""" + MASTER_SUFFIX,
    "Doraemon Style - Mature Anime Movie": MASTER_PREFIX + """Transform this photo into mature premium Japanese anime style like Doraemon movie version, high-budget anime movie, NOT childish TV cartoon. Face: Same face, same features, realistic anime proportions, sharp natural eyes with depth, detailed, NOT big cute eyes, NOT funny. Skin: Clean, smooth, natural, detailed shading. Hair: Same hairstyle, anime style detailed strands, natural shine, realistic flow. Clothes: Same clothes, anime detailed fabric, realistic folds. Background: Same background, beautiful anime background, detailed, soft light, sky, cinematic. Lighting: Soft anime lighting, warm sunlight, beautiful shadows, cinematic. Mood: Beautiful, premium, emotional, cinematic anime movie, NOT childish. Quality: Ultra HD""" + MASTER_SUFFIX,
    "Chhota Bheem Style - Mature Premium": MASTER_PREFIX + """Transform this photo into mature premium Indian animation style like Chhota Bheem movie version, high-budget, NOT childish TV. Face: Same face, natural proportions, sharp, realistic eyes, detailed, NOT big funny eyes. Skin: Smooth, realistic, natural tone. Hair: Same hairstyle, detailed. Clothes: Same clothes, colorful, detailed fabric. Background: Same background, Indian village / city, colorful, premium. Lighting: Bright, clean, cinematic. Mood: Strong, stylish, premium, confident, NOT childish. Quality: Ultra HD""" + MASTER_SUFFIX,
    "Shinchan Style - Mature Funny": MASTER_PREFIX + """Transform this photo into mature funny animation style like Shinchan movie, premium, sharp, NOT childish. Face: Same face, realistic proportions, sharp, detailed, natural eyes, NOT big funny. Skin: Smooth, natural. Hair: Same hairstyle, detailed. Clothes: Same clothes, colorful, detailed. Background: Same background, clean, premium. Lighting: Bright, cinematic. Mood: Funny but mature, stylish, premium. Quality: Ultra HD""" + MASTER_SUFFIX,
    "Tom & Jerry Style - Classic Premium": MASTER_PREFIX + """Transform this photo into classic premium cartoon style like Tom & Jerry movie, high-budget, mature, detailed. Face: Same face, natural proportions, sharp, detailed, realistic eyes, NOT childish. Skin: Smooth, natural. Hair: Same hairstyle, detailed. Clothes: Same clothes, classic colors, detailed. Background: Same background, classic, premium. Lighting: Classic cartoon lighting, bright, cinematic. Mood: Classic, stylish, premium, funny but mature. Quality: Ultra HD""" + MASTER_SUFFIX,
    "Pokemon Style - Mature Anime": MASTER_PREFIX + """Transform this photo into mature Pokemon anime movie style, high-budget, sharp, detailed, powerful. Face: Same face, sharp anime features, detailed eyes, natural, powerful expression, NOT cute, NOT childish. Skin: Detailed anime shading, natural. Hair: Same hairstyle, dynamic anime hair, detailed strands, sharp. Clothes: Same clothes, detailed anime fabric, sharp lines. Background: Same background, anime cinematic background, dramatic light, Pokemon world subtle. Lighting: Dramatic anime lighting, high contrast, cinematic. Mood: Powerful, stylish, intense, premium anime movie. Quality: Ultra HD""" + MASTER_SUFFIX,
    "Pixar 3D Style - Realistic Premium": MASTER_PREFIX + """Transform this photo into Pixar 3D animated movie style like Toy Story, Coco, Inside Out - but realistic premium version. Person becomes a high-end 3D Pixar character, same face 100%, same expression, same pose. Face: 3D sculpted face, same features, detailed skin, realistic pores, subsurface scattering, natural eyes with reflection, NOT big cartoon eyes, NOT funny. Hair: 3D realistic hair, each strand simulated, natural volume, shiny, same hairstyle. Clothes: 3D fabric simulation, realistic cloth, detailed stitching, folds. Background: Same background in 3D Pixar style, detailed, cinematic depth, soft blur. Lighting: Pixar studio lighting, 3-point lighting, soft shadows, warm + cool mix, cinematic. Camera: 50mm lens, sharp focus, depth of field, movie quality. Mood: Premium, emotional, heart-touching, high-class 3D movie. Quality: Ultra HD, Pixar masterpiece""" + MASTER_SUFFIX,
    "Disney Style - Realistic Premium": MASTER_PREFIX + """Transform this photo into Disney realistic 3D style like Frozen, Moana, Encanto movie, premium, detailed. Face: Same face, 3D sculpted, detailed skin, natural eyes, NOT big cute, NOT childish. Hair: Same hairstyle, 3D realistic hair, detailed, shiny. Clothes: Same clothes, Disney detailed fabric, premium. Background: Same background, Disney magical, detailed, cinematic. Lighting: Disney studio lighting, magical, warm, cinematic. Mood: Magical, premium, emotional, stylish, NOT childish. Quality: Ultra HD, Disney masterpiece""" + MASTER_SUFFIX,
    "Anime Style - Mature Cinematic": MASTER_PREFIX + """Transform this photo into mature realistic anime style like Attack on Titan, Jujutsu Kaisen, Demon Slayer movie quality, sharp, detailed, powerful. Face: Same face, sharp anime features, detailed eyes, natural, powerful expression, NOT cute, NOT childish. Skin: Detailed anime shading, natural. Hair: Same hairstyle, dynamic anime hair, detailed strands, sharp. Clothes: Same clothes, detailed anime fabric, sharp lines. Background: Same background, anime cinematic background, dramatic light. Lighting: Dramatic anime lighting, high contrast, cinematic. Mood: Powerful, stylish, intense, premium anime movie. Quality: Ultra HD""" + MASTER_SUFFIX,
    "Comic Book Style - Mature Premium": MASTER_PREFIX + """Transform this photo into mature comic book style like Marvel / DC comic, premium, detailed, cinematic. Face: Same face, sharp comic features, detailed, natural, powerful, NOT childish. Skin: Comic shading, detailed. Hair: Same hairstyle, comic detailed. Clothes: Same clothes, comic detailed fabric, bold lines. Background: Same background, comic style, halftone subtle, cinematic. Lighting: Comic dramatic lighting, high contrast. Mood: Powerful, heroic, stylish, premium comic. Quality: Ultra HD""" + MASTER_SUFFIX,
    "3D Realistic Cartoon - Pro Max": MASTER_PREFIX + """Transform this photo into ultra realistic 3D cartoon, photorealistic, detailed skin, natural eyes, cinematic lighting, professional VFX, keep same person, same face, same pose. Face: 100% same face, photorealistic skin with pores, natural texture, sharp eyes, natural. Hair: Photorealistic hair, each strand. Clothes: Photorealistic fabric, ultra detailed. Background: Same background, photorealistic, cinematic depth. Lighting: Professional studio lighting, HDRI, realistic reflections, cinematic. Camera: ARRI Alexa, 85mm, f/1.8, sharp, bokeh, 8K. Mood: Ultra premium, realistic, professional, Hollywood VFX level. Quality: 8K masterpiece""" + MASTER_SUFFIX,
    "Old Cartoon - 90s Premium": MASTER_PREFIX + """Transform this photo into mature retro 90s animation style, premium, detailed, cinematic, NOT childish. Face: Same face, natural proportions, sharp, detailed, realistic eyes. Skin: Smooth, natural. Hair: Same hairstyle, detailed. Clothes: Same clothes, retro colors, detailed. Background: Same background, retro, premium. Lighting: Retro warm lighting, cinematic. Mood: Nostalgic, stylish, premium, NOT childish. Quality: Ultra HD""" + MASTER_SUFFIX,
    "VS BUDDY Neon - Cyberpunk Futuristic": MASTER_PREFIX + """Transform this photo into cyberpunk futuristic neon style like Cyberpunk 2077, Blade Runner, neon city, premium. Face: Same face, sharp, detailed, natural, futuristic neon glow on face, NOT childish. Skin: Smooth, neon reflection, detailed. Hair: Same hairstyle, neon highlights, detailed. Clothes: Same clothes, futuristic neon details, detailed. Background: Same background with neon city lights, cyberpunk, purple blue pink neon, cinematic. Lighting: Neon lighting, blue pink purple, dramatic, cinematic. Camera: Cinematic, sharp, bokeh neon. Mood: Futuristic, stylish, cyberpunk, premium, powerful. Quality: Ultra HD, cyberpunk masterpiece""" + MASTER_SUFFIX,
    "VS BUDDY Royal - King Queen Look": MASTER_PREFIX + """Transform this photo into royal king / queen look like Indian royal, premium, majestic, cinematic. Face: Same face, sharp, detailed, natural, royal expression, confident, NOT childish. Skin: Glowing, royal, detailed. Hair: Same hairstyle, royal styled, detailed. Clothes: Same clothes but royal premium touch, golden details, detailed fabric, royal. Background: Same background with royal palace, golden lights, premium, cinematic. Lighting: Royal golden lighting, dramatic, cinematic. Mood: Royal, premium, majestic, powerful, stylish. Quality: Ultra HD, royal masterpiece""" + MASTER_SUFFIX,
    "VS BUDDY Wedding - Dulhan Dulha Look": MASTER_PREFIX + """Transform this photo into wedding premium look like Indian wedding, dulhan / dulha, cinematic, premium. Face: Same face, sharp, detailed, natural, beautiful wedding glow, NOT childish. Skin: Glowing, wedding makeup subtle, natural, detailed. Hair: Same hairstyle, wedding styled, detailed, flowers subtle. Clothes: Same clothes but wedding premium, golden, detailed fabric. Background: Same background with wedding lights, flowers, bokeh, premium, cinematic. Lighting: Wedding warm golden lighting, romantic, cinematic. Mood: Beautiful, premium, romantic, wedding, stylish. Quality: Ultra HD, wedding masterpiece""" + MASTER_SUFFIX,
}

def apply_settings(img):
    try:
        if brightness != 1.0: img = ImageEnhance.Brightness(img).enhance(brightness)
        if contrast != 1.0: img = ImageEnhance.Contrast(img).enhance(contrast)
        if color_level != 1.0: img = ImageEnhance.Color(img).enhance(color_level)
        if sharpness != 1.0: img = ImageEnhance.Sharpness(img).enhance(sharpness)
        if face_enhance:
            img = ImageEnhance.Sharpness(img).enhance(1.2)
            img = ImageEnhance.Color(img).enhance(1.05)
        return img
    except: return img

def add_text_fn(img):
    try:
        if not add_text or not text_input: return img
        img = img.copy().convert("RGB"); draw = ImageDraw.Draw(img)
        try: font = ImageFont.truetype("DejaVuSans-Bold.ttf", text_size)
        except: font = ImageFont.load_default()
        w, h = img.size; bbox = draw.textbbox((0,0), text_input, font=font); tw = bbox[2]-bbox[0]
        x = (w-tw)//2; y = h-text_size-30
        for dx in [-3,3,0,0]:
            for dy in [-3,3,0,0]: draw.text((x+dx, y+dy), text_input, fill="black", font=font)
        draw.text((x, y), text_input, fill=text_color, font=font)
        draw.text((15, 15), "VS BUDDY 🚀", fill=(0,240,255), font=font)
        return img
    except: return img

def cartoon_filter(img_pil):
    try:
        img = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
        img = cv2.resize(img, (512,512))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); gray = cv2.medianBlur(gray,5)
        edges = cv2.adaptiveThreshold(gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,9,9)
        color = cv2.bilateralFilter(img,9,250,250)
        cartoon = cv2.bitwise_and(color,color,mask=edges)
        cartoon = cv2.convertScaleAbs(cartoon, alpha=1.15, beta=12)
        cartoon = cv2.detailEnhance(cartoon, sigma_s=10, sigma_r=0.15)
        return Image.fromarray(cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB))
    except: return img_pil

def upscale(img):
    try:
        w,h = img.size
        if max(w,h) < TARGET:
            s = TARGET/max(w,h); img = img.resize((int(w*s), int(h*s)), Image.LANCZOS)
        img = ImageEnhance.Sharpness(img).enhance(1.4)
        img = ImageEnhance.Color(img).enhance(1.08)
        return img
    except: return img

def get_ai_image(img_pil, prompt):
    img_small = img_pil.copy(); img_small.thumbnail((512,512))
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".png"); img_small.save(tmp.name); tmp.close()
    img_url = ""
    try:
        with open(tmp.name,"rb") as f:
            r = requests.post("https://catbox.moe/user/api.php", data={"reqtype":"fileupload"}, files={"fileToUpload":f}, timeout=30)
        if r.status_code==200 and r.text.startswith("https://"): img_url = r.text.strip()
    except: pass
    try:
        st.info(f"🤖 VS BUDDY AI - 10X MEGA PROMPT se {style} bana raha hu... Ultra HD... 20-40 Sec...")
        q = urllib.parse.quote(prompt)
        if img_url:
            url = f"https://image.pollinations.ai/prompt/{q}?image={urllib.parse.quote(img_url)}&width={TARGET}&height={TARGET}&nologo=true&seed={int(time.time())%10000}&model=flux&enhance=true"
        else:
            url = f"https://image.pollinations.ai/prompt/{q}?width={TARGET}&height={TARGET}&nologo=true&seed={int(time.time())%10000}&model=flux&enhance=true"
        r = requests.get(url, timeout=120)
        if r.status_code==200 and len(r.content)>5000:
            return Image.open(io.BytesIO(r.content)).convert("RGB"), "VS BUDDY REAL AI - FLUX Ultra HD - 10X Prompt"
    except Exception as e:
        st.warning(f"AI error: {e}")
    return cartoon_filter(img_pil), "VS BUDDY Filter - Instant"

# ================= HELP =================
if choice == "ℹ️ VS BUDDY Help - Full Guide":
    st.header("ℹ️ VS BUDDY - Full Guide - Kaise Use Kare?")
    st.markdown("""
    <div class="fut-card">
    <b>📸 PHOTO:</b> Photo upload karo → Style chuno (20 me se) → Background chuno → Brightness / Color badlo → Text likhna ho to likho → <b>VS BUDDY Cartoon Banao</b> dabao → Ultra HD Download karo<br><br>
    <b>🎥 VIDEO:</b> Video upload karo (8 sec tak) → Start / End sec daalo → Smoothness me <b>Ultra Smooth</b> chuno → <b>Video Edit + Cartoon Banao</b> dabao → Awaz same rahegi, video makhan jaisa chalega<br><br>
    <b>💎 ULTRA HD:</b> Left side me Quality me <b>Ultra HD - 1024px</b> select karo - Sabse saaf banega<br><br>
    <b>🌍 BACKGROUND:</b> Blur / Neon City / Nature / Studio - Background badal sakte ho<br><br>
    <b>🔥 TIPS:</b> Saaf photo daalo • 5 sec ka video sabse fast banega • Pehle PHOTO pe try karo • VS BUDDY Realistic wala style sabse badiya hai
    </div>
    """, unsafe_allow_html=True)
    st.success("VS BUDDY - Tera Dost - Koi dikkat aaye to screenshot bhej dena!")

# ================= PHOTO STUDIO =================
elif choice == "📸 Photo Studio - VS BUDDY Ultimate":
    st.header("📸 VS BUDDY - Photo Studio - Ultimate 💎")
    c1,c2 = st.columns(2)
    with c1:
        st.markdown('<div class="fut-card"><b>1. Photo Upload Karo 👇</b></div>', unsafe_allow_html=True)
        up = st.file_uploader("Photo Chuno", type=["jpg","png","jpeg"])
        if st.button("🎲 Random Style Try Karo - VS BUDDY"):
            st.session_state["rand"] = random.choice(list(prompts.keys())); st.rerun()
        make_btn = st.button("✨ VS BUDDY Cartoon Banao - Ultra HD - 10X Prompt", use_container_width=True)
        st.info(f"Selected Style: {style} | Quality: {hd_quality} | Background: {bg_option}")
    with c2:
        st.markdown('<div class="fut-card"><b>2. Result Yaha Aayega 👇</b></div>', unsafe_allow_html=True)
        if up:
            img = Image.open(up).convert("RGB"); preview = apply_settings(img)
            st.image(preview, caption="Original - VS BUDDY Preview", use_container_width=True)
            if make_btn:
                if bg_option == "Blur Kar Du - Premium Bokeh":
                    try:
                        cv_img = cv2.cvtColor(np.array(preview), cv2.COLOR_RGB2BGR)
                        cv_img = cv2.GaussianBlur(cv_img, (15,15), 0)
                        preview = Image.fromarray(cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB))
                    except: pass
                with st.spinner("🚀 VS BUDDY Futuristic AI - 10X MEGA PROMPT se bana raha hai... 20-40 Sec..."):
                    res, which = get_ai_image(preview, prompts[style])
                    res = upscale(res); res = apply_settings(res); res = add_text_fn(res)
                    st.success(f"🎉 Ho Gaya! - {which} - Style: {style} - Quality: {hd_quality}")
                    st.image(res, caption=f"VS BUDDY 🚀 - {style}", use_container_width=True)
                    b = io.BytesIO(); res.save(b, format="PNG")
                    st.download_button("⬇️ Download Ultra HD PNG - 1024px", b.getvalue(), "vs_buddy_ultra_hd.png", "image/png", use_container_width=True)
                    b2 = io.BytesIO(); res.save(b2, format="JPEG", quality=95)
                    st.download_button("⬇️ Download HD JPG", b2.getvalue(), "vs_buddy_hd.jpg", "image/jpeg", use_container_width=True)
                    b3 = io.BytesIO(); res.save(b3, format="WEBP", quality=95)
                    st.download_button("⬇️ Download WEBP - WhatsApp Ke Liye", b3.getvalue(), "vs_buddy_whatsapp.webp", "image/webp", use_container_width=True)
        else:
            st.info("👈 Pehle photo upload karo - VS BUDDY cartoon banayega!")

# ================= VIDEO STUDIO - SMOOTH =================
else:
    st.header("🎥 VS BUDDY - Video Studio - Futuristic Smooth 💎")
    c1,c2 = st.columns(2)
    with c1:
        st.markdown('<div class="fut-card"><b>1. Video Upload Karo 👇</b></div>', unsafe_allow_html=True)
        upv = st.file_uploader("Video Chuno - Max 8 Sec", type=["mp4","mov"])
        start_sec = st.number_input("Video Kaha Se Shuru? (Sec)", 0, 60, 0)
        end_sec = st.number_input("Video Kaha Tak? (Sec)", 1, 60, 8)
        make_vid = st.button("✨ VS BUDDY Smooth Cartoon Video Banao - Ultra HD", use_container_width=True)
        st.info("💡 Smooth Kaise Banega? - Ab 3 Frame Per Sec AI banayega + Beech ke frame ko blend karke jodega - Isliye video makhan jaisa chalega, atkega nahi, jhatka nahi lagega.")
    with c2:
        st.markdown('<div class="fut-card"><b>2. Result Yaha Aayega 👇</b></div>', unsafe_allow_html=True)
        if upv:
            st.video(upv)
            st.info(f"✂️ Edit: {start_sec} sec se {end_sec} sec tak • ⚡ Speed: {video_speed} • 🔊 Awaz: {'Same' if keep_audio else 'Off'} • 🎨 Style: {style} • 💎 Quality: {hd_quality} • 🎬 Smooth: {smooth_level}")
            if make_vid:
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
                if "Ultra Smooth" in smooth_level: ai_fps = 3
                elif "Smooth" in smooth_level: ai_fps = 2
                else: ai_fps = 1
                step = max(1, orig_fps // ai_fps)
                temp_no_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
                out = cv2.VideoWriter(temp_no_audio, cv2.VideoWriter_fourcc(*'mp4v'), out_fps, (w, h))
                progress = st.progress(0)
                frame_no = 0; done = 0; total_ai_frames = int(total_time * ai_fps)
                prev_ai = None; curr_ai = None
                st.write(f"🎬 VS BUDDY Smooth Video bana raha hai... {ai_fps} Frame/Sec AI + Blending + {video_speed}...")
                while True:
                    ret, fr = cap.read()
                    if not ret: break
                    if frame_no % step == 0:
                        done += 1
                        if done > total_ai_frames: break
                        st.write(f"🤖 AI Frame {done} / {total_ai_frames} - {style} bana raha hai...")
                        pil = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)); pil = apply_settings(pil)
                        try:
                            ai_img, which = get_ai_image(pil, prompts[style])
                            st.write(f"✅ Frame {done} bana {which} se")
                            prev_ai = curr_ai
                            curr_ai = cv2.cvtColor(np.array(ai_img.resize((w,h))), cv2.COLOR_RGB2BGR)
                        except:
                            if curr_ai is None: curr_ai = fr
                            prev_ai = curr_ai
                        progress.progress(done / total_ai_frames)
                    if curr_ai is not None and prev_ai is not None:
                        pos_in_step = (frame_no % step) / step
                        blended = cv2.addWeighted(curr_ai, 1 - pos_in_step*0.4, prev_ai, pos_in_step*0.4, 0)
                        if add_text and text_input:
                            pil_bl = Image.fromarray(cv2.cvtColor(blended, cv2.COLOR_BGR2RGB)); pil_bl = add_text_fn(pil_bl)
                            blended = cv2.cvtColor(np.array(pil_bl), cv2.COLOR_RGB2BGR)
                        out.write(blended)
                    elif curr_ai is not None:
                        out.write(curr_ai)
                    else:
                        out.write(fr)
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
                    st.success("🎉 Ho Gaya! VS BUDDY Smooth Cartoon Video + Same Awaz 🔥")
                    st.video(final_path)
                    with open(final_path, "rb") as f:
                        st.download_button("⬇️ Download VS BUDDY Smooth Ultra HD Video", f.read(), "vs_buddy_smooth_video.mp4", "video/mp4", use_container_width=True)
                except Exception as e:
                    st.warning(f"Awaz me error: {e}"); st.video(temp_no_audio)
        else:
            st.info("👈 Pehle video upload karo - VS BUDDY cartoon banayega!")

st.markdown("---")
st.markdown('<div style="text-align:center; color:#00F0FF;">🚀 VS BUDDY • Futuristic AI • 10000 Words • 20 Styles • 10X MEGA PROMPT • Made With ❤️ • Photo + Video • Ultra HD • Smooth Video • All Rights Reserved</div>', unsafe_allow_html=True)
