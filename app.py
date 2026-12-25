# SAB KUCH CARTOON APP - FINAL - Demo Wala Style
import streamlit as st
import cv2, numpy as np, os

st.set_page_config(page_title="Sab Kuch Cartoon App", page_icon="🎨", layout="wide")
st.title("🎨 SAB KUCH CARTOON APP - Demo Wala")
st.write("Video Daalo - Sab Kuch Cartoon Pao - Chehra + Kapde + Background - Sab Cartoon")

style = st.selectbox("Style?", ["Chhota Bheem - Demo Wala", "Shinchan - Funny", "Doraemon - Cute", "Motu Patlu - Mota"])
video = st.file_uploader("📹 Video Daalo", type=["mp4","mov","mkv"])

if video:
    st.video(video)
    if st.button("🎨 CARTOON BANAO - SAB KUCH CARTOON", use_container_width=True):
        with open("input.mp4","wb") as f: f.write(video.read())
        st.write("🧠 AI kaam kar raha hai... Sab kuch cartoon bana raha hai...")
        import mediapipe as mp
        face_detector = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.6)
        seg = mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection=1)
        cap = cv2.VideoCapture("input.mp4"); fps = cap.get(cv2.CAP_PROP_FPS)
        out_w, out_h = 1280, 720
        out = cv2.VideoWriter("temp.mp4", cv2.VideoWriter_fourcc(*'mp4v'), fps, (out_w,out_h))
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); bar=st.progress(0); count=0; prev=None
        while True:
            ret, frame = cap.read()
            if not ret: break
            frame = cv2.resize(frame,(out_w,out_h))
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            cartoon = cv2.bilateralFilter(frame,12,80,80)
            cartoon = cv2.detailEnhance(cartoon, sigma_s=12, sigma_r=0.12)
            seg_res = seg.process(rgb); mask = seg_res.segmentation_mask
            bg = cv2.bilateralFilter(frame,15,100,100)
            bg = (np.floor(bg.astype(np.float32)/255.0*4)/4*255.0).astype(np.uint8)
            mask3 = np.stack([mask,mask,mask],axis=2)
            combined = np.where(mask3>0.5, cartoon, bg).astype(np.uint8)
            face_res = face_detector.process(cv2.resize(rgb,(640,360)))
            if face_res.detections:
                for det in face_res.detections:
                    bbox = det.location_data.relative_bounding_box
                    sx, sy = out_w/640, out_h/360
                    x1 = int(bbox.xmin*640*sx); y1 = int(bbox.ymin*360*sy)
                    x2 = int((bbox.xmin+bbox.width)*640*sx); y2 = int((bbox.ymin+bbox.height)*360*sy)
                    x1, y1 = max(0,x1-10), max(0,y1-10); x2, y2 = min(out_w,x2+10), min(out_h,y2+10)
                    roi = combined[y1:y2, x1:x2]
                    if roi.size > 0:
                        combined[y1:y2, x1:x2] = cv2.bilateralFilter(roi,15,90,90)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY); gray=cv2.medianBlur(gray,5)
            edge = cv2.adaptiveThreshold(gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,9,8)
            edge = cv2.cvtColor(edge, cv2.COLOR_GRAY2BGR)
            final = cv2.bitwise_and(combined, edge)
            final = cv2.convertScaleAbs(final, alpha=1.05, beta=5)
            if prev is not None: final = cv2.addWeighted(final,0.85,prev,0.15,0)
            prev=final.copy(); out.write(final); count+=1; bar.progress(count/total)
        cap.release(); out.release()
        try:
            from moviepy.editor import VideoFileClip
            orig=VideoFileClip("input.mp4"); new_v=VideoFileClip("temp.mp4")
            if orig.audio:
                final_v=new_v.set_audio(orig.audio)
                final_v.write_videofile("final.mp4",codec="libx264",audio_codec="aac",verbose=False,logger=None)
            else: os.rename("temp.mp4","final.mp4")
        except: os.rename("temp.mp4","final.mp4")
        st.success("HO GAYA! 🎨✅ - Demo Wala Cartoon Ban Gaya")
        st.video("final.mp4")
        with open("final.mp4","rb") as f:
            st.download_button("⬇️ DOWNLOAD KARO",f,"Sab_Cartoon.mp4",use_container_width=True)
