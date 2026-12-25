import streamlit as st

from src.analyzer import AnalysisError, analyze_resume
from src.pdf_reader import PDFError, extract_text
from src.privacy import redact
from src.questions import QuestionError, generate_questions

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

        role = st.text_input("Role you are applying for", "Python Developer")
        difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"])
        job = st.text_area("Job description (optional)")
        inputs = (text, role, difficulty, job)

        if st.button("Generate questions"):
            st.session_state.pop("result", None)
            asked = st.session_state.setdefault("asked", [])
            try:
                with st.spinner("Preparing your questions..."):
                    resume = analyze_resume(text)
                    questions = generate_questions(
                        resume, role, difficulty, redact(job), avoid=asked[-20:]
                    )
                    asked.extend(item.question for item in questions)
                    st.session_state.result = (inputs, questions)
            except (AnalysisError, QuestionError) as error:
                st.error(str(error))
                

        saved = st.session_state.get("result")
        if saved and saved[0] == inputs:
            st.subheader("Your interview questions")
            for number, item in enumerate(saved[1], start=1):
                st.write(f"**{number}. {item.category}:** {item.question}")