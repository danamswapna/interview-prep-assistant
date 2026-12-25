import streamlit as st
import streamlit as st


from src.analyzer import AnalysisError, analyze_resume

from src.analyzer import AnalysisError, analyze_resume
from src.feedback import FeedbackError, evaluate_answer
from src.matcher import MatchError, match_job
from src.pdf_reader import PDFError, extract_text
from src.privacy import redact
from src.questions import QuestionError, generate_questions
from src.report import build_report
from src.retriever import best_match, build_index


@st.cache_resource
@st.cache_data(show_spinner="Checking your document...")
def check_resume(text):
    return analyze_resume(text)
def get_index():
    return build_index()


def find_reference(question):
    try:
        return best_match(get_index(), question)
    except Exception:
        st.caption("Reference search is unavailable. Feedback will have no source.")
        return None


def show_job_match(text, job):
    if st.button("Check job match"):
        st.session_state.pop("match", None)
        try:
            with st.spinner("Comparing..."):
                st.session_state.match = ((text, job), match_job(text, redact(job)))
        except MatchError as error:
            st.error(str(error))

    saved = st.session_state.get("match")
    if saved and saved[0] == (text, job):
        matched, not_mentioned = saved[1]
        st.subheader("Job match")
        st.write("**Shown in your resume**")
        for item in matched:
            st.write(f"- {item.skill}: {item.resume_quote}")
        if not matched:
            st.write("None found.")
        st.write("**Not mentioned in your resume**")
        for item in not_mentioned:
            st.write(f"- {item.skill}")
        if not not_mentioned:
            st.write("None found.")


def show_question(saved, number, item):
    st.write(f"**{item.category}:** {item.question}")
    key = f"{saved['id']}_{number}"
    answer = st.text_area("Your answer", key=f"answer_{key}")

    if st.button("Get feedback", key=f"button_{key}"):
        saved["feedback"].pop(number, None)
        try:
            with st.spinner("Checking your answer..."):
                reference = find_reference(item.question)
                result = evaluate_answer(
                    item.question,
                    redact(answer),
                    saved["resume"],
                    reference=reference["explanation"] if reference else None,
                )
            saved["sources"][number] = reference
            saved["feedback"][number] = (answer, result)
        except FeedbackError as error:
            st.error(str(error))

    if number not in saved["feedback"] or saved["feedback"][number][0] != answer:
        return

    result = saved["feedback"][number][1]
    st.write(f"**Result:** {result.verdict}")
    st.write("**What you got right**")
    for point in result.correct:
        st.write(f"- {point.point}")
    if not result.correct:
        st.write("No clear correct points found.")
    st.write("**What was missing**")
    for point in result.missing:
        st.write(f"- {point}")
    if not result.missing:
        st.write("Nothing important.")
    st.write("**A better answer**")
    st.write(result.improved_answer)

    source = saved["sources"].get(number)
    if source:
        st.write(f"**Reference used:** {source['explanation']}")
        st.write(f"[Read more]({source['source']})")
    else:
        st.caption("No matching reference. This feedback uses only the AI's own knowledge.")


def show_report(total, feedback):
    st.divider()
    st.subheader("Practice report")
    report = build_report(total, feedback)
    if report["score"] is None:
        st.write("Get feedback on at least one answer to see your report.")
        return

    st.write(f"**Answers checked:** {report['answered']} of {report['total']}")
    st.write(f"**Practice score:** {report['score']}%")
    st.caption("This is practice feedback, not a prediction of hiring.")
    for title, items in [
        ("Strengths", report["strengths"]),
        ("Areas to improve", report["improve"]),
        ("Topics to revise", report["revise"]),
    ]:
        st.write(f"**{title}**")
        for line in items:
            st.write(f"- {line}")
        if not items:
            st.write("Nothing to show yet.")


st.title("AI Interview Preparation Assistant")
st.info(
    "Demo project: please use a sample or anonymized resume. "
    "Resume text is sent to Google's AI. Emails, links and phone numbers "
    "are hidden first, but names are not."
)

uploaded = st.file_uploader("Upload your resume (PDF)", type="pdf")

if uploaded is not None:
    try:
        text = extract_text(uploaded)
    except PDFError as error:
        st.error(str(error))
    try:
        resume = check_resume(redact(text))
    except AnalysisError as error:
        st.error(str(error))
        st.stop()

    if not resume.is_resume or (not resume.skills and not resume.projects):
        st.error("Please upload a resume. This PDF doesn't look like one.")
        st.stop()
    else:
        st.success("Resume read successfully.")
        st.caption("Your resume text and answers go to Google's AI. Emails, phone numbers and links are hidden first; your name may not be.")

        with st.expander("View or edit the text that will be sent"):
            text = st.text_area("Resume text", redact(text), height=300)

        role = st.text_input("Role you are applying for", "Python Developer")
        difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"])
        job = st.text_area("Job description (optional)")
        inputs = (text, role, difficulty, job)
        show_job_match(text, job)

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
                    st.session_state.result = {
                        "id": len(asked),
                        "inputs": inputs,
                        "resume": resume,
                        "questions": questions,
                        "feedback": {},
                        "sources": {},
                    }
            except (AnalysisError, QuestionError) as error:
                st.error(str(error))

        saved = st.session_state.get("result")
        if saved and saved["inputs"] == inputs:
            st.subheader("Mock interview")
            questions = saved["questions"]
            tabs = st.tabs([f"Question {n}" for n in range(1, len(questions) + 1)])

            for number, (tab, item) in enumerate(zip(tabs, questions)):
                with tab:
                    show_question(saved, number, item)

            show_report(len(questions), saved["feedback"])