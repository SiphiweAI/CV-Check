import os
import streamlit as st
from cv_parser import parse_cv
from job_parser import parse_job_description
from match_engine import hybrid_match_score
from feedback_generator import generate_feedback
import tempfile
import spacy
import spacy.cli

# Ensure spaCy model is available
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

# ---- Streamlit Config ----
st.set_page_config(page_title="Resume Matcher", page_icon="📄")

st.title("📄 AI Resume Matcher")
st.write("Upload a resume and paste a job description to get a match score and recruiter-style feedback.")

# ---- Job Description Input ----
st.subheader("📋 Job Description")
job_description_text = st.text_area(
    "Paste the job description here:",
    height=250,
    placeholder="We are hiring a Machine Learning Engineer with strong experience in Python, SQL, AWS/GCP...")

# ---- Resume Upload ----
st.subheader("📄 Resume Upload")
uploaded_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])

# ---- Run Matching Pipeline ----
if uploaded_file and job_description_text.strip():
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(uploaded_file.read())
        temp_path = temp_file.name

    with st.spinner("🔍 Analyzing resume and matching to job description..."):
        resume_data = parse_cv(temp_path)
        job_data = parse_job_description(job_description_text)
        score_data = hybrid_match_score(resume_data, job_data)
        feedback = generate_feedback(resume_data["text"], job_data["text"], score_data["match_score"])

os.remove(temp_path)
    
    # ---- Results ----
    st.success("✅ Analysis complete!")
    st.metric("🧠 Match Score", f"{score_data['match_score']}%")
    st.progress(score_data["match_score"] / 100)

    st.subheader("✅ Matched Skills")
    st.write(", ".join(score_data["matched_skills"]) or "None")

    st.subheader("❌ Missing Skills")
    st.write(", ".join(score_data["missing_skills"]) or "None")

    st.subheader("📋 GPT Recruiter Feedback")
    st.markdown(feedback)

elif uploaded_file and not job_description_text.strip():
    st.warning("⚠️ Please paste a job description to proceed.")

elif job_description_text.strip() and not uploaded_file:
    st.warning("⚠️ Please upload a resume PDF to proceed.")