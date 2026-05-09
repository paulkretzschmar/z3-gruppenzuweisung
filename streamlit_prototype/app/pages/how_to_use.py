import streamlit as st
from pathlib import Path

IMAGE_DIR = Path(__file__).resolve().parent.parent / "assets"

st.title("How-to-Use")
st.divider()
st.subheader("Moodle-Aktivität erstellen")
# activity

st.image(str(IMAGE_DIR / "feedback_icon.png"))

st.image(str(IMAGE_DIR / "not_anonymous.png"))

# questions

st.image(str(IMAGE_DIR / "poll_example.png"))

st.image(str(IMAGE_DIR / "not_anonymous.png"))

# results

st.image(str(IMAGE_DIR / "csv_download.png"))
