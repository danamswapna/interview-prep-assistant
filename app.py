import streamlit as st

from src.pdf_reader import PDFError, extract_text

st.title("AI Interview Preparation Assistant")

uploaded = st.file_uploader("Upload your resume (PDF)", type="pdf")

if uploaded is not None:
    try:
        text = extract_text(uploaded)
    except PDFError as error:
        st.error(str(error))
    else:
        st.success("Resume read successfully.")
        st.text_area("Check the extracted text", text, height=400)