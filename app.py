import streamlit as st
import PyPDF2
import re
from fuzzywuzzy import fuzz
import matplotlib.pyplot as plt

# --- Helper Functions ---
def extract_text_from_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + " "
    return text

def extract_skills(text):
    skills_db = ["Python", "SQL", "Machine Learning", "NLP", "C#", "ASP.NET", "React", "JavaScript", "HTML", "CSS", "TensorFlow", "PyTorch"]
    found = []
    for skill in skills_db:
        if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
            found.append(skill)
    return list(set(found))

def calculate_match(resume_skills, job_skills):
    score = 0
    for js in job_skills:
        best = max([fuzz.ratio(js.lower(), rs.lower()) for rs in resume_skills] or [0])
        score += best
    return round(score / (len(job_skills) * 100) * 100, 2) if job_skills else 0

# --- Streamlit UI ---
st.title("📄 AI-Powered Resume Analyzer")
st.write("Upload your resume and paste a job description to see skill match %")

uploaded_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])
job_description = st.text_area("Paste Job Description here:")

# 🔘 Apply Button
if st.button("Apply", type="primary"):  
    if uploaded_file and job_description:
        resume_text = extract_text_from_pdf(uploaded_file)
        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)

        st.subheader("🛠 Skills Extracted")
        st.write("**From Resume:**", resume_skills)
        st.write("**From Job Description:**", job_skills)

        match_score = calculate_match(resume_skills, job_skills)
        st.subheader("📊 Match Score")
        st.metric(label="Resume vs Job Match", value=f"{match_score}%")

        # Chart
        fig, ax = plt.subplots()
        ax.bar(["Match %"], [match_score], color="skyblue")
        ax.set_ylim([0, 100])
        st.pyplot(fig)
    else:
        st.warning("⚠️ Please upload a resume and paste a job description before applying.")
