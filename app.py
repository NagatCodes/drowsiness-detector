import streamlit as st
from detector import detect_drowsiness
from alarm import alarm_thread

st.set_page_config(page_title="Drowsiness Detection System", page_icon="😴", layout="centered")
st.title("😴 Drowsiness Detection System")
st.markdown("### Real-time Driver Monitoring")
st.write("---")

start = st.button("▶️ Start Detection")

status_placeholder = st.empty()

if start:
    status = detect_drowsiness()
    if status == "Awake":
        status_placeholder.success(f"Status: {status} ✅")
    else:
        status_placeholder.error(f"Status: {status} ⚠️")
        alarm_thread()  # alarm
else:
    status_placeholder.warning("Status: Waiting to start ⏳")

st.write("---")
st.markdown("<center>Computer Vision Project</center>", unsafe_allow_html=True)