import streamlit as st
import pandas as pd
from matcher import analyze_match
from resume_parser import extract_resume_text
from report import report_json

st.set_page_config(page_title="AI Resume Screening Assistant", page_icon="📄", layout="wide")

st.title("📄 AI Resume Screening Assistant")
st.caption("Compare a resume with a job description and get an explainable skills-gap report.")

with st.sidebar:
    st.header("About this tool")
    st.write("A lightweight demo using TF-IDF text similarity and a transparent skill checklist.")
    st.info("The score is an estimate for review assistance. It must not be used as the sole basis for hiring or rejection.")
    st.write("Supported formats: PDF and DOCX")

left, right = st.columns([1, 1])
with left:
    st.subheader("1. Add a resume")
    uploaded = st.file_uploader("Upload resume", type=["pdf", "docx"])
    resume_text_input = st.text_area("Or paste resume text", height=220, placeholder="Paste resume content here...")
with right:
    st.subheader("2. Add the job description")
    job_text = st.text_area("Job description", height=300, placeholder="Paste the complete job description here...")

if st.button("Analyze resume", type="primary", use_container_width=True):
    resume_text = resume_text_input.strip()
    resume_name = "Pasted resume"
    if uploaded is not None:
        try:
            resume_text = extract_resume_text(uploaded.name, uploaded.getvalue())
            resume_name = uploaded.name
        except Exception as exc:
            st.error(f"Could not read the uploaded file: {exc}")
            st.stop()
    if not resume_text:
        st.warning("Upload a PDF/DOCX resume or paste resume text.")
        st.stop()
    if not job_text.strip():
        st.warning("Please paste a job description.")
        st.stop()
    try:
        result = analyze_match(resume_text, job_text)
    except ValueError as exc:
        st.error(str(exc))
        st.stop()

    st.session_state["screening_result"] = result
    st.session_state["resume_name"] = resume_name

if "screening_result" in st.session_state:
    result = st.session_state["screening_result"]
    st.divider()
    st.subheader("3. Screening results")
    a, b, c = st.columns(3)
    a.metric("Overall match estimate", f'{result["score"]}%')
    b.metric("Text similarity", f'{result["similarity"]}%')
    c.metric("Required skill coverage", f'{result["skill_coverage"]}%')
    st.progress(result["score"] / 100)

    matched_col, missing_col = st.columns(2)
    with matched_col:
        st.markdown("#### ✅ Matched skills")
        if result["matched_skills"]:
            st.write(", ".join(result["matched_skills"]))
        else:
            st.write("No matching skills detected from the built-in vocabulary.")
    with missing_col:
        st.markdown("#### 🔎 Skills not detected")
        if result["missing_skills"]:
            st.write(", ".join(result["missing_skills"]))
        else:
            st.write("No missing skills detected from the built-in vocabulary.")

    with st.expander("All skills detected in resume"):
        st.write(", ".join(result["resume_skills"]) if result["resume_skills"] else "None detected.")
    st.markdown("#### Improvement suggestions")
    for item in result["suggestions"]:
        st.write(f"- {item}")

    st.download_button(
        "Download screening report (JSON)",
        data=report_json(st.session_state["resume_name"], result),
        file_name="resume_screening_report.json",
        mime="application/json",
        use_container_width=True,
    )
    st.caption("Important: keyword detection is vocabulary-based, and text similarity can miss context. Always review the original resume and apply consistent, job-related criteria.")
