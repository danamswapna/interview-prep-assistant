import streamlit as st

from src.analyzer import AnalysisError, analyze_resume
from src.pdf_reader import PDFError, extract_text
from src.privacy import redact

st.title("AI Interview Preparation Assistant")

uploaded = st.file_uploader("Upload your resume (PDF)", type="pdf")

if uploaded is not None:
    try:
        text = extract_text(uploaded)
    except PDFError as error:
        st.error(str(error))
    else:
        st.success("Resume read successfully.")
        st.caption("Your resume text goes to Google's AI. Emails, phone numbers and links are hidden first; your name may not be.")

        with st.expander("View or edit the text that will be sent"):
            text = st.text_area("Resume text", redact(text), height=300)

        if st.button("Analyze resume"):
            st.session_state.pop("analysis", None)
            try:
                with st.spinner("Asking Gemini..."):
                    st.session_state.analysis = (text, analyze_resume(text))
            except AnalysisError as error:
                st.error(str(error))

        saved = st.session_state.get("analysis")
        if saved and saved[0] == text:
            resume = saved[1]
            skills = ", ".join(skill.name for skill in resume.skills)
            projects = ", ".join(project.name for project in resume.projects)

            st.write("**Skills found:**", skills or "None listed")
            st.write("**Projects found:**", projects or "None listed")