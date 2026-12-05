
import streamlit as st
import cv2
import tempfile
from ultralytics import YOLO

st.set_page_config(
    page_title="Amin VAR AI",
    page_icon="⚽",
    layout="wide"
)

st.title("Amin VAR AI")
st.subheader("AI Football Offside Analysis System")

st.divider()

st.header("Player Detection")

@st.cache_resource
def load_model():
    return YOLO("yolov8n.pt")

video = st.file_uploader(
    "Upload Football Video",
    type=["mp4", "mov", "avi"]
)

if video:
    st.video(video)

    if st.button("Detect Players"):
        with st.spinner("Loading AI model..."):
            model = load_model()

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp4"
        ) as temp:
            temp.write(video.read())
            video_path = temp.name

        cap = cv2.VideoCapture(video_path)
        ret, frame = cap.read()
        cap.release()

        if ret:
            results = model(frame)
            annotated = results[0].plot()

            st.image(
                cv2.cvtColor(
                    annotated,
                    cv2.COLOR_BGR2RGB
                ),
                caption="Player Detection Results"
            )

            st.success("Detection completed!")
        else:
            st.error("Could not read video.")

st.caption("Developed by Amin Karami")
