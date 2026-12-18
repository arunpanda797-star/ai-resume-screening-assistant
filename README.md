# AI Resume Screening Assistant

A beginner-friendly Python + Streamlit application that compares resumes with a job description, extracts skills, estimates a match score, and highlights missing skills.

## Features
- Upload PDF or DOCX resumes (or paste resume text)
- Paste a job description
- Extract text from resumes
- Match resume content to a job description using TF-IDF cosine similarity
- Identify matched and missing skills
- Show an explainable match score and improvement suggestions
- Download a screening report as JSON

## Tech stack
- Python 3.10+
- Streamlit
- scikit-learn
- PyMuPDF
- python-docx
- pandas

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Project structure
```
ai-resume-screening-assistant/
├── app.py
├── resume_parser.py
├── matcher.py
├── skills.py
├── report.py
├── requirements.txt
├── .gitignore
└── tests/
    └── test_matcher.py
```

## How the score works
The score combines TF-IDF cosine similarity (70%) with skill coverage (30%). It is a screening aid, not a hiring decision or a measure of a person's ability. Review the resume manually and use the same job-related criteria for every candidate.

## Supported files
PDF and DOCX. Scanned/image-only PDFs may require OCR and are not currently supported.

## Privacy
Files are processed by the app at runtime. This starter project does not save uploaded resumes to a database. Do not upload sensitive candidate data to an untrusted deployment.

## License
MIT