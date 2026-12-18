"""Explainable resume-to-job-description matching."""

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills import extract_skills

def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()

def analyze_match(resume_text: str, job_description: str) -> dict:
    resume = _clean(resume_text)
    job = _clean(job_description)
    if not resume:
        raise ValueError("Resume text is empty.")
    if not job:
        raise ValueError("Job description is empty.")

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=8000)
    matrix = vectorizer.fit_transform([resume, job])
    similarity = float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])

    resume_skills = extract_skills(resume)
    required_skills = extract_skills(job)
    matched = sorted(set(resume_skills) & set(required_skills), key=str.lower)
    missing = sorted(set(required_skills) - set(resume_skills), key=str.lower)
    coverage = len(matched) / len(required_skills) if required_skills else 0.0

    score = round((similarity * 0.70 + coverage * 0.30) * 100)
    suggestions = []
    if missing:
        suggestions.append("If you genuinely have experience with them, add evidence for: " + ", ".join(missing[:8]) + ".")
    if similarity < 0.25:
        suggestions.append("Tailor the summary and project bullets to the responsibilities and terminology in this job description.")
    if not required_skills:
        suggestions.append("No skills from the built-in vocabulary were detected in the job description; review the text match manually.")
    if not suggestions:
        suggestions.append("Make sure each matched skill is supported by a concrete project, task, or achievement.")

    return {
        "score": score,
        "similarity": round(similarity * 100, 1),
        "skill_coverage": round(coverage * 100, 1),
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "suggestions": suggestions,
    }
