import streamlit as st
import cv2
from PIL import Image
import io
import numpy as np
from utils.image_tools import error_level_analysis
from utils.report_tools import generate_report

# ========================
# Page Config
# ========================
st.set_page_config(page_title="Image Forgery Detector", layout="centered")

st.title("🖼️ Image Forgery Detection")
st.write("Upload an image to detect tampering using **Error Level Analysis (ELA)**.")

# ========================
# Processing Logic
# ========================
uploaded_image = st.file_uploader("Choose a JPG, JPEG, or PNG file", type=["jpg", "jpeg", "png"])

if uploaded_image:
    try:
        # Convert uploaded file to bytes for ELA
        image_bytes = uploaded_image.read()
        
        # Perform ELA via your utility tool
        # ELA highlights differences in compression levels across the image
        original, ela_result = error_level_analysis(image_bytes)

        # 1. Image Pre-processing for Detection
        # 
        gray = cv2.cvtColor(ela_result, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY)

        # 2. Extracting Tampered Regions (Contours)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        # 3. Drawing Highlights
        # We use a copy of the original image to draw the findings
        marked_image = cv2.cvtColor(np.array(Image.open(io.BytesIO(image_bytes))), cv2.COLOR_RGB2BGR)
        
        detection_count = 0
        for cnt in contours:
            if cv2.contourArea(cnt) > 100:  # Noise filter
                (x, y), radius = cv2.minEnclosingCircle(cnt)
                cv2.circle(marked_image, (int(x), int(y)), int(radius), (255, 0, 0), 2)
                detection_count += 1

        # ========================
        # Display Results
        # ========================
        col1, col2 = st.columns(2)

        with col1:
            st.image(Image.open(io.BytesIO(image_bytes)), caption="Original Upload", use_container_width=True)

        with col2:
            st.image(cv2.cvtColor(marked_image, cv2.COLOR_BGR2RGB),
                     caption="Detected Anomalies (Blue Circles)",
                     use_container_width=True)

        # Analysis Feedback
        if detection_count > 0:
            st.warning(f"⚠️ Potential tampering detected in {detection_count} area(s).")
        else:
            st.success("✅ No significant compression anomalies detected.")

        # ========================
        # Reporting
        # ========================
        if st.button("📄 Generate Forensic Report"):
            report_path = generate_report(
                filename=uploaded_image.name,
                result_text=f"ELA analysis found {detection_count} suspicious regions.",
                analysis_type="Image Forensic"
            )
            with open(report_path, "rb") as pdf:
                st.download_button("⬇️ Download Report", pdf, file_name=f"Forensic_Report_{uploaded_image.name}.pdf")

    except Exception as e:
        st.error(f"❌ Processing Error: {e}")

else:
    st.info("Please upload an image to begin the analysis.")