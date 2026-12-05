import streamlit as st

st.set_page_config(
    page_title="Amin VAR AI",
    page_icon="⚽",
    layout="wide"
)

st.title("Amin VAR AI")
st.subheader("AI Football Offside Analysis System")

st.divider()

st.info("Welcome to Amin VAR AI")

st.header("Video Analysis")

video = st.file_uploader(
    "Upload Football Video",
    type=["mp4", "mov", "avi"]
)

if video:
    st.video(video)
    st.success("Video uploaded successfully")

st.warning("AI Offside Detection Engine - Under Development")

st.caption("Developed by Amin Karami")
