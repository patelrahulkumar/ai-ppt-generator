import streamlit as st
import os
import tempfile
import time

from parser import read_file
from llm import get_llm
from slide_generator import generate_slides
from ppt_builder import create_ppt


# PAGE CONFIG
st.set_page_config(page_title="AI PPT Generator", layout="wide")

# CUSTOM CSS (MAIN MAGIC)
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg, #1e3c72, #2a5298);
    color: white;
}

.stButton>button {
    background-color: #ff4b2b;
    color: white;
    border-radius: 10px;
    height: 50px;
    width: 200px;
    font-size: 18px;
    border: none;
}

.stButton>button:hover {
    background-color: #ff416c;
}

.card {
    background-color: rgba(255,255,255,0.1);
    padding: 20px;
    border-radius: 15px;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("<h1 style='text-align: center;'> AI PPT Generator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Upload → Generate → Download </p>", unsafe_allow_html=True)

st.markdown("---")


# CARD CONTAINER
st.markdown("<div class='card'>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload README.md / TXT", type=["md", "txt"])

st.markdown("</div>", unsafe_allow_html=True)


# PROCESS
if uploaded_file:

    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as tmp:
        tmp.write(uploaded_file.read())
        file_path = tmp.name

    st.success("File uploaded successfully!")

    text = read_file(file_path)

    # Preview
    with st.expander("Preview Content"):
        st.code(text[:1000])

    # GENERATE BUTTON
    if st.button("Generate PPT"):

        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)

        with st.spinner("Generating PPT..."):

            llm = get_llm()
            slides_data = generate_slides(llm, text)
            ppt_path = create_ppt(slides_data)

        st.success("PPT Generated Successfully!")

        # DOWNLOAD
        st.warning("Tip: Agar aap location choose karna chahte ho to browser settings me 'Ask where to save each file before downloading' ON karo.")
        with open(ppt_path, "rb") as f:
            st.download_button(
                label="Download PPT",
                data=f,
                file_name=os.path.basename(ppt_path),
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
            )